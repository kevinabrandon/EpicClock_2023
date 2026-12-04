SHORT_SECOND_LINE = 0
LONG_SECOND_LINE = 1
NUMBERED_SECONDS = 2
BORING_MODE = 3
RAINBOW_MODE = 4

NAMES = ["Short Second Line", "Long Second Line", "Seconds", "Boring Mode", "Rainbow"]

# Colon styles: what the colon does within each second (driven by the sub-second phase main.update_display keeps).
COLON_SOLID = 0   # always on
COLON_BLINK = 1   # on for the first half of the second, off for the second half
COLON_PULSE = 2   # fades to a third of its brightness and back, once a second
COLON_BLEND = 3   # fades from the colon color to the digit color and back, once a second
COLON_NAMES = ["Solid", "Blink", "Pulse", "Blend"]
