#!/usr/bin/env python3
"""Replace code on a running clock over Wi-Fi, then restart it.

Talks to the /update and /reset endpoints in deploy/clock_server.py. They only work on a clock that
has an ota_cfg.py (KEY = "...") on its flash; this script reads the same key from deploy/ota_cfg.py
next to this checkout, or takes --key.

    python3 development/ota_deploy.py deploy/clock_server.py deploy/web/index.html
    python3 development/ota_deploy.py --host http://192.168.1.31 --no-reset deploy/timesync.py

Files under deploy/ keep their path relative to it on the clock (deploy/web/index.html goes to
web/index.html). Each file is written beside the old one and renamed over it, so a failed transfer
leaves the old file in place. After the reset the script waits for the clock's web page to answer
again. Desktop Python 3, standard library only.
"""
import argparse
import pathlib
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

HERE = pathlib.Path(__file__).resolve().parent
DEPLOY_DIR = HERE.parent / "deploy"
DEFAULT_HOST = "http://clock.home.swallowarbor.com"


def read_key():
    cfg = DEPLOY_DIR / "ota_cfg.py"
    if not cfg.exists():
        sys.exit(f"{cfg} not found; pass --key or create it with KEY = \"...\" (same file as on the clock)")
    namespace = {}
    exec(cfg.read_text(), namespace)
    return namespace["KEY"]


def remote_name(path):
    path = pathlib.Path(path).resolve()
    try:
        return path.relative_to(DEPLOY_DIR).as_posix()
    except ValueError:
        return path.name


def post(url, data=None, timeout=30):
    req = urllib.request.Request(url, data=data if data is not None else b"", method="POST")
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.status, resp.read().decode(errors="replace").strip()


def wait_for_clock(host, seconds=60):
    deadline = time.time() + seconds
    while time.time() < deadline:
        try:
            with urllib.request.urlopen(host + "/", timeout=5) as resp:
                if resp.status == 200:
                    return True
        except (urllib.error.URLError, OSError):
            pass
        time.sleep(2)
    return False


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("files", nargs="+", help="local files to send (paths under deploy/ keep their relative path)")
    ap.add_argument("--host", default=DEFAULT_HOST, help=f"clock's base URL (default {DEFAULT_HOST})")
    ap.add_argument("--key", help="OTA key (default: KEY from deploy/ota_cfg.py)")
    ap.add_argument("--no-reset", action="store_true", help="send the files but do not restart the clock")
    args = ap.parse_args()

    key = args.key or read_key()
    host = args.host.rstrip("/")

    for f in args.files:
        data = pathlib.Path(f).read_bytes()
        name = remote_name(f)
        query = urllib.parse.urlencode({"name": name, "key": key}, safe="/")  # the clock takes the path literally
        try:
            status, text = post(f"{host}/update?{query}", data)
        except urllib.error.HTTPError as e:
            try:
                reason = e.read().decode(errors="replace").strip()
            except OSError as read_error:
                reason = f"(could not read the reply: {read_error})"
            sys.exit(f"{name}: HTTP {e.code}: {reason}")
        print(f"{name}: {text}")

    if args.no_reset:
        print("Not resetting; the clock still runs the old code.")
        return 0

    query = urllib.parse.urlencode({"key": key})
    try:
        status, text = post(f"{host}/reset?{query}", timeout=10)
        print(f"reset: {text}")
    except (urllib.error.URLError, OSError) as e:
        print(f"reset: no clean answer ({e}); the clock may have reset before replying")

    print("waiting for the clock to come back...", end="", flush=True)
    if wait_for_clock(host):
        print(" up.")
        return 0
    print(" no answer after 60 s.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
