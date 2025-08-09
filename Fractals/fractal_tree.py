import math

def fractal_tree(iteration, p1, length, angle):
    """
    Genera las ramas de un árbol fractal recursivo.
    
    iteration: nivel de recursión
    p1: punto inicial (x, y)
    length: longitud de la rama actual
    angle: ángulo de la rama actual en grados
    
    Devuelve una lista de líneas, donde cada línea es ((x_start, y_start), (x_end, y_end))
    """
    if iteration == 0:
        return []
    
    x1, y1 = p1
    # Calcular el punto final de la rama usando trigonometría
    x2 = x1 + length * math.cos(math.radians(angle))
    y2 = y1 + length * math.sin(math.radians(angle))
    line = [(x1, y1), (x2, y2)]
    
    # Recursivamente dibujar dos ramas en ángulos diferentes (izquierda y derecha)
    left_branch = fractal_tree(iteration - 1, (x2, y2), length * 0.7, angle + 30)
    right_branch = fractal_tree(iteration - 1, (x2, y2), length * 0.7, angle - 30)
    
    return [line] + left_branch + right_branch
