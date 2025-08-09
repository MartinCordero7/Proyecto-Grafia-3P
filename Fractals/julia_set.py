from PIL import Image

def julia_set(c, xmin, xmax, ymin, ymax, width, height, max_iter):
    """
    Genera una imagen del conjunto de Julia como objeto PIL.Image.
    """
    image = Image.new("RGB", (width, height))
    pixels = image.load()

    for y in range(height):
        zy = ymin + (y / height) * (ymax - ymin)
        for x in range(width):
            zx = xmin + (x / width) * (xmax - xmin)
            z = complex(zx, zy)
            n = 0
            while abs(z) <= 2 and n < max_iter:
                z = z*z + c
                n += 1
            color_val = 255 - int(n * 255 / max_iter)
            if n == max_iter:
                color = (color_val, color_val, color_val)
            else:
                color = (30, 30, 30)

            pixels[x, y] = color

    return image


