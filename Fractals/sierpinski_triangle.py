def sierpinski_triangle(iteration, p1, p2, p3):
    """
    Genera los puntos del Triángulo de Sierpinski.
    iteration: nivel de recursión
    p1, p2, p3: vértices del triángulo (tuplas (x, y))
    Devuelve una lista de triángulos (cada uno como lista de 3 puntos).
    """
    if iteration == 0:
        return [[p1, p2, p3]]
    
    # Calcular puntos medios de cada lado
    def midpoint(a, b):
        return ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    
    m12 = midpoint(p1, p2)
    m23 = midpoint(p2, p3)
    m31 = midpoint(p3, p1)
    
    # Recursión en los 3 triángulos más pequeños, dejando vacío el triángulo central
    t1 = sierpinski_triangle(iteration - 1, p1, m12, m31)
    t2 = sierpinski_triangle(iteration - 1, m12, p2, m23)
    t3 = sierpinski_triangle(iteration - 1, m31, m23, p3)
    
    return t1 + t2 + t3
