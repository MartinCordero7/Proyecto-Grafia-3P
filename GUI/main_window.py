import tkinter as tk
from tkinter import ttk
from Fractals.koch_curve import koch_curve
from Utils.transformations import rotate, scale, translate
from Fractals.sierpinski_triangle import sierpinski_triangle
from Fractals.mandelbrot_set import mandelbrot_set
from Fractals.julia_set import julia_set
from Fractals.fractal_tree import fractal_tree
from Utils.image_utils import save_canvas_snapshot

class MainWindow(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Visualizador Interactivo de Fractales")
        self.state("zoomed")
        self.configure(bg="#1e1e1e")

        style = ttk.Style()
        style.theme_use("default")
        style.configure("Dark.TCombobox",
                        fieldbackground="#2a2a2a",
                        background="#2a2a2a",
                        foreground="#f0f0f0",
                        arrowcolor="#f0f0f0")
        style.map("Dark.TCombobox",
                  fieldbackground=[("readonly", "#2a2a2a")],
                  background=[("readonly", "#2a2a2a")],
                  foreground=[("readonly", "#f0f0f0")])
        style.configure("TScale",
                        background="#1e1e1e",
                        troughcolor="#3a3a3a",
                        sliderlength=15,
                        relief="flat")

        self.default_values = {
            "iteration": 4,
            "rotation_angle": 0,
            "zoom_factor": 1.0,
            "translate_x": 0,
            "translate_y": 0,
            "julia_c_real": -0.7,
            "julia_c_imag": 0.27015
        }
        self.iteration = self.default_values["iteration"]
        self.rotation_angle = self.default_values["rotation_angle"]
        self.zoom_factor = self.default_values["zoom_factor"]
        self.translate_x = self.default_values["translate_x"]
        self.translate_y = self.default_values["translate_y"]

        self.selected_fractal = tk.StringVar(value="Curva de Koch")
        self.julia_c_real = tk.DoubleVar(value=self.default_values["julia_c_real"])
        self.julia_c_imag = tk.DoubleVar(value=self.default_values["julia_c_imag"])
        self.julia_c_real.trace_add("write", self.safe_draw_julia)
        self.julia_c_imag.trace_add("write", self.safe_draw_julia)

        main_frame = tk.Frame(self, bg="#1e1e1e")
        main_frame.pack(fill=tk.BOTH, expand=True)

        self.canvas = tk.Canvas(main_frame, bg='#ffffff')
        self.canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        right_frame = tk.Frame(main_frame, width=320, bg="#23272e")
        right_frame.pack(side=tk.RIGHT, fill=tk.Y, padx=0, pady=0)

        # Selector de fractal
        selector_frame = tk.Frame(right_frame, bg="#23272e")
        selector_frame.pack(fill=tk.X, pady=(20, 10))
        tk.Label(selector_frame, text="Fractal:", bg="#23272e", fg="#f0f0f0", font=("Segoe UI", 12, "bold")).pack(side=tk.LEFT, padx=5)
        fractal_combo = ttk.Combobox(
            selector_frame,
            textvariable=self.selected_fractal,
            state="readonly",
            values=["Curva de Koch", "Triángulo de Sierpinski", "Mandelbrot", "Julia", "Árbol Fractal"],
            style="Dark.TCombobox"
        )
        fractal_combo.pack(side=tk.LEFT, padx=5, fill=tk.X, expand=True)
        fractal_combo.bind("<<ComboboxSelected>>", lambda e: self.on_fractal_change())

        # Controles agrupados
        self.controls_frame = tk.LabelFrame(right_frame, text="Controles", bg="#23272e", fg="#f0f0f0", font=("Segoe UI", 11, "bold"), bd=2, relief="groove", labelanchor="n")
        self.controls_frame.pack(fill=tk.X, padx=15, pady=(0, 10))

        # Sliders
        self.slider_widgets = {}

        def add_slider(label, var, from_, to, command, step=1, fmt=None):
            frame = tk.Frame(self.controls_frame, bg="#23272e")
            frame.pack(fill=tk.X, pady=6)
            lbl = tk.Label(frame, text=label, bg="#23272e", fg="#f0f0f0", width=13, anchor="w", font=("Segoe UI", 10))
            lbl.pack(side=tk.LEFT, padx=(5, 0))
            slider = ttk.Scale(frame, from_=from_, to=to, orient=tk.HORIZONTAL, command=command, style="TScale")
            slider.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)
            if fmt:
                val_label = tk.Label(frame, text=fmt(var.get()), bg="#23272e", fg="#f0f0f0", width=6, anchor="e")
                val_label.pack(side=tk.RIGHT, padx=(0, 5))
                def update_val_label(val):
                    val_label.config(text=fmt(float(val)))
                    command(val)
                slider.config(command=update_val_label)
            slider.set(var.get())
            return slider

        self.iteration_slider = add_slider("Iteraciones", tk.IntVar(value=self.iteration), 0, 5, self.update_iteration, step=1, fmt=lambda v: f"{int(float(v))}")
        self.rotation_slider = add_slider("Rotación (°)", tk.DoubleVar(value=self.rotation_angle), 0, 360, self.update_rotation, fmt=lambda v: f"{int(float(v))}°")
        self.zoom_slider = add_slider("Zoom", tk.DoubleVar(value=self.zoom_factor), 0.1, 5.0, self.update_zoom, fmt=lambda v: f"{float(v):.2f}x")
        self.translate_x_slider = add_slider("Traslación X", tk.DoubleVar(value=self.translate_x), -500, 500, self.update_translate_x, fmt=lambda v: f"{int(float(v))}")
        self.translate_y_slider = add_slider("Traslación Y", tk.DoubleVar(value=self.translate_y), -400, 400, self.update_translate_y, fmt=lambda v: f"{int(float(v))}")

        self.slider_widgets = {
            "iteration": self.iteration_slider,
            "rotation": self.rotation_slider,
            "zoom": self.zoom_slider,
            "translate_x": self.translate_x_slider,
            "translate_y": self.translate_y_slider
        }

        # Julia controls
        self.julia_frame = tk.LabelFrame(right_frame, text="Parámetro Julia", bg="#23272e", fg="#f0f0f0", font=("Segoe UI", 10, "bold"), bd=1, relief="ridge", labelanchor="n")
        self.julia_frame.pack(fill=tk.X, padx=15, pady=(0, 10))
        julia_inner = tk.Frame(self.julia_frame, bg="#23272e")
        julia_inner.pack(pady=5)
        tk.Label(julia_inner, text="c real:", bg="#23272e", fg="#f0f0f0").grid(row=0, column=0, padx=2)
        self.julia_real_spinbox = tk.Spinbox(julia_inner, from_=-2.0, to=2.0, increment=0.01,
                                             textvariable=self.julia_c_real, width=8, format="%.2f", font=("Segoe UI", 10))
        self.julia_real_spinbox.grid(row=0, column=1, padx=2)
        tk.Label(julia_inner, text="c imag:", bg="#23272e", fg="#f0f0f0").grid(row=0, column=2, padx=2)
        self.julia_imag_spinbox = tk.Spinbox(julia_inner, from_=-2.0, to=2.0, increment=0.01,
                                             textvariable=self.julia_c_imag, width=8, format="%.2f", font=("Segoe UI", 10))
        self.julia_imag_spinbox.grid(row=0, column=3, padx=2)
        self.julia_frame.pack_forget()

        # Botón de guardar
        btn_save = ttk.Button(right_frame, text="Guardar captura", command=self.save_snapshot)
        btn_save.pack(pady=15, padx=15, fill=tk.X)

        self.on_fractal_change()

    def reset_controls(self):
        self.iteration_slider.set(self.default_values["iteration"])
        self.rotation_slider.set(self.default_values["rotation_angle"])
        self.zoom_slider.set(self.default_values["zoom_factor"])
        self.translate_x_slider.set(self.default_values["translate_x"])
        self.translate_y_slider.set(self.default_values["translate_y"])
        self.julia_c_real.set(self.default_values["julia_c_real"])
        self.julia_c_imag.set(self.default_values["julia_c_imag"])

    def save_snapshot(self):
        save_canvas_snapshot(self.canvas)

    def on_fractal_change(self):
        self.reset_controls()
        fractal = self.selected_fractal.get()
        # Mostrar el slider de iteraciones para todos los fractales
        self.slider_widgets["iteration"].pack(side=tk.TOP, fill=tk.X, pady=6)
        if fractal == "Julia":
            self.julia_frame.pack(fill=tk.X, padx=15, pady=(0, 10))
        else:
            self.julia_frame.pack_forget()
        self.draw_fractal()

    def update_iteration(self, val):
        self.iteration = int(float(val))
        self.draw_fractal()

    def update_rotation(self, val):
        self.rotation_angle = float(val)
        self.draw_fractal()

    def update_zoom(self, val):
        self.zoom_factor = float(val)
        self.draw_fractal()

    def update_translate_x(self, val):
        self.translate_x = float(val)
        self.draw_fractal()

    def update_translate_y(self, val):
        self.translate_y = float(val)
        self.draw_fractal()

    def safe_draw_julia(self, *args):
        try:
            real = float(self.julia_c_real.get())
            imag = float(self.julia_c_imag.get())
            if not -2 <= real <= 2 or not -2 <= imag <= 2:
                return
            self.draw_fractal()
        except (tk.TclError, ValueError):
            pass

    def draw_fractal(self):
        self.canvas.delete("all")
        width = self.canvas.winfo_width()
        height = self.canvas.winfo_height()
        center = (width // 2, height // 2)
        fractal = self.selected_fractal.get()

        if fractal == "Curva de Koch":
            p1 = (100, height // 2)
            p2 = (width - 100, height // 2)
            points = koch_curve(self.iteration, p1, p2)
            points = scale(points, self.zoom_factor, center=center)
            points = rotate(points, self.rotation_angle, center=center)
            points = translate(points, self.translate_x, self.translate_y)

            for i in range(len(points) - 1):
                self.canvas.create_line(points[i][0], points[i][1], points[i + 1][0], points[i + 1][1], fill='black', width=2)

        elif fractal == "Triángulo de Sierpinski":
            p1 = (width // 2, 50)
            p2 = (50, height - 50)
            p3 = (width - 50, height - 50)

            triangles = sierpinski_triangle(self.iteration, p1, p2, p3)
            for tri in triangles:
                tri_transformed = scale(tri, self.zoom_factor, center=center)
                tri_transformed = rotate(tri_transformed, self.rotation_angle, center=center)
                tri_transformed = translate(tri_transformed, self.translate_x, self.translate_y)
                points = tri_transformed + [tri_transformed[0]]
                for i in range(3):
                    self.canvas.create_line(points[i][0], points[i][1], points[i + 1][0], points[i + 1][1], fill='black', width=2)

        elif fractal == "Mandelbrot":
            max_iter = max(10, self.iteration * 20)  # Usa el slider de iteraciones
            xmin, xmax, ymin, ymax = -2.5, 1.5, -2.0, 2.0
            width_px, height_px = 300, 300

            pil_img = mandelbrot_set(xmin, xmax, ymin, ymax, width_px, height_px, max_iter)

            # Aumentar contraste antes de invertir colores
            from PIL import ImageOps, ImageEnhance
            pil_img = pil_img.convert('L')
            enhancer = ImageEnhance.Contrast(pil_img)
            pil_img = enhancer.enhance(2.5)  # Factor de contraste ajustable
            pil_img = ImageOps.invert(pil_img).convert('RGB')

            zoomed_size = int(width_px * self.zoom_factor), int(height_px * self.zoom_factor)
            from PIL import Image
            pil_img = pil_img.resize(zoomed_size, resample=Image.Resampling.LANCZOS)

            if self.rotation_angle != 0:
                pil_img = pil_img.rotate(self.rotation_angle, expand=True, resample=Image.Resampling.BICUBIC)

            from PIL import ImageTk
            tk_img = ImageTk.PhotoImage(pil_img)
            self.canvas.create_image(
                center[0] + self.translate_x,
                center[1] + self.translate_y,
                image=tk_img,
                anchor=tk.CENTER
            )
            self.canvas.image = tk_img

        elif fractal == "Julia":
            max_iter = max(10, self.iteration * 20)  # Usa el slider de iteraciones
            c = complex(self.julia_c_real.get(), self.julia_c_imag.get())

            width_px, height_px = 300, 300
            xmin, xmax, ymin, ymax = -2.0, 2.0, -2.0, 2.0

            pil_img = julia_set(c, xmin, xmax, ymin, ymax, width_px, height_px, max_iter)

            # Aumentar contraste antes de invertir colores
            from PIL import ImageOps, ImageEnhance
            pil_img = pil_img.convert('L')
            enhancer = ImageEnhance.Contrast(pil_img)
            pil_img = enhancer.enhance(2.5)  # Factor de contraste ajustable
            pil_img = ImageOps.invert(pil_img).convert('RGB')

            zoomed_size = int(width_px * self.zoom_factor), int(height_px * self.zoom_factor)
            from PIL import Image
            pil_img = pil_img.resize(zoomed_size, resample=Image.Resampling.LANCZOS)

            if self.rotation_angle != 0:
                pil_img = pil_img.rotate(self.rotation_angle, expand=True, resample=Image.Resampling.BICUBIC)

            from PIL import ImageTk
            tk_img = ImageTk.PhotoImage(pil_img)

            self.canvas.create_image(
                center[0] + self.translate_x,
                center[1] + self.translate_y,
                image=tk_img,
                anchor=tk.CENTER
            )
            self.canvas.image = tk_img 


        elif fractal == "Árbol Fractal":
            length = 100
            start_point = center 
            lines = fractal_tree((self.iteration * 2), start_point, length, -90)

            transformed_lines = []
            for line in lines:
                p_start, p_end = line
                segment = [p_start, p_end]
                segment = scale(segment, self.zoom_factor, center=center)
                segment = rotate(segment, self.rotation_angle, center=center)
                segment = translate(segment, self.translate_x, self.translate_y)
                transformed_lines.append((segment[0], segment[1]))


            for line in transformed_lines:
                (x1, y1), (x2, y2) = line
                self.canvas.create_line(x1, y1, x2, y2, fill='black', width=2)


if __name__ == "__main__":
    app = MainWindow()
    app.mainloop()