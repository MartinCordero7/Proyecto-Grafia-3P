from PIL import ImageGrab

def save_canvas_snapshot(canvas, filename="fractal_capture.png"):
    # Guarda una captura del canvas (solo Windows)
    x = canvas.winfo_rootx()
    y = canvas.winfo_rooty()
    w = canvas.winfo_width()
    h = canvas.winfo_height()
    img = ImageGrab.grab((x, y, x + w, y + h))
    img.save(filename)
    print(f"Captura guardada en {filename}")
