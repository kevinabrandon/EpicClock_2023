import neo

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
        segment = int(i / segment_length)
        progress = (i % segment_length) / segment_length

        if segment == 0:  # Red to Yellow
            red, green, blue = 255, int(255 * progress), 0
        elif segment == 1:  # Yellow to Green
            red, green, blue = int(255 * (1 - progress)), 255, 0
        elif segment == 2:  # Green to Blue
            red, green, blue = 0, int(255 * (1 - progress)), int(255 * progress)
        elif segment == 3:  # Blue to Purple
            red, green, blue = int(128 * progress), 0, 255

        # Append the color tuple to the list
        colors.append((int(neo.b*red), int(neo.b*green), int(neo.b*blue)))

    return colors

def display_progress(percentage, y):
    '''
        Displays a progress bar across the entire display at the given y
        level. Percentage is a floating point number between 0 and 1
    '''
    colors = generate_color_gradient(32)
    breakat = int(percentage * 32)
    for i in range(32):
        if i == breakat:
            break
        neo.set_color(i,y,colors[i])
    
    