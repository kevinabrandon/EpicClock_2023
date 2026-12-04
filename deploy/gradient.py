# gradient.py -- rainbow color gradients for the Rainbow render style
# kab, Dec 2023 / Dec 2026
#
# Colors are full scale (0-255); the caller dims them with neo.dim_color.

def generate_color_gradient(length):
    '''
        Generates a color gradient of the given length.
        The color gradient should be an entire rainbow:
        Red->Orange->Yellow->Green->Blue->Purple
    '''
    colors = []

    # Define transition points
    segments = 4  # Red to Yellow, Yellow to Green, Green to Blue, Blue to Purple
    segment_length = (length - 1) / segments

    for i in range(length):
        # The last entry lands exactly on the end of the last segment (i / segment_length == 4),
        # which must read as "all the way through segment 3", not "start of a fifth segment".
        segment = min(int(i / segment_length), segments - 1)
        progress = (i - segment * segment_length) / segment_length

        if segment == 0:  # Red to Yellow
            red, green, blue = 255, int(255 * progress), 0
        elif segment == 1:  # Yellow to Green
            red, green, blue = int(255 * (1 - progress)), 255, 0
        elif segment == 2:  # Green to Blue
            red, green, blue = 0, int(255 * (1 - progress)), int(255 * progress)
        else:  # Blue to Purple
            red, green, blue = int(128 * progress), 0, 255

        colors.append((red, green, blue))

    return colors

MINUTE_COLORS = generate_color_gradient(60)    # one color per minute of the hour
SECONDS_COLORS = generate_color_gradient(32)   # one color per column of the seconds bar

def minute_color(minute):
    ''' Color for a minute of the hour. Wraps, so minute_color(m + 30) is the
    color half an hour out of phase. '''
    return MINUTE_COLORS[minute % 60]
