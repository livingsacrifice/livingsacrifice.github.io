from PIL import Image
import colorsys

def is_greenish_hsv(h, s, v):
    """
    Detects green hues:
    - h is between ~80° and 160° (normalized to 0-1)
    - s > 0.2 to avoid nearly gray pixels
    """
    return 80/360 <= h <= 160/360 and s > 0.2

def shift_hue_for_output(h, target_hue_deg):
    """
    Shift hue to target_hue_deg (0-360), keeping saturation/value the same.
    """
    return target_hue_deg / 360.0

def recolor_green_to_target(input_path, output_path, target_hue_deg):
    img = Image.open(input_path).convert("RGBA")
    pixels = img.load()

    for y in range(img.height):
        for x in range(img.width):
            r, g, b, a = pixels[x, y]
            if a == 0:
                continue  # keep transparency

            # Convert RGB → HSV
            h, s, v = colorsys.rgb_to_hsv(r/255.0, g/255.0, b/255.0)

            if is_greenish_hsv(h, s, v):
                # Change only hue
                new_h = shift_hue_for_output(h, target_hue_deg)
                nr, ng, nb = colorsys.hsv_to_rgb(new_h, s, v)
                pixels[x, y] = (int(nr*255), int(ng*255), int(nb*255), a)

    img.save(output_path)

# Example usage
input_file = "green-sprite.png"

# Green → Purple (~280° hue)
recolor_green_to_target(input_file, "output_purple.png", 280)

# Green → Red (~0° hue)
recolor_green_to_target(input_file, "output_red.png", 0)

