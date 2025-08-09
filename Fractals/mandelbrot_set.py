from PIL import Image

def mandelbrot_set(xmin, xmax, ymin, ymax, width, height, max_iter):
    """
    Genera una imagen del conjunto de Mandelbrot como objeto PIL.Image.
    """
    image = Image.new("RGB", (width, height))
    pixels = image.load()

    for iy in range(height):
        y = ymin + (ymax - ymin) * iy / (height - 1)
        for ix in range(width):
            x = xmin + (xmax - xmin) * ix / (width - 1)
            c = complex(x, y)
            z = 0 + 0j
            iter_count = 0

            while abs(z) <= 2 and iter_count < max_iter:
                z = z*z + c
                iter_count += 1

            if iter_count == max_iter:
                color_val = 255 - int(iter_count * 255 / max_iter)
                color = (color_val, color_val, color_val)
            else:
                color = (30, 30, 30)  # RGB de #1e1e1e

            pixels[ix, iy] = color

    return image
