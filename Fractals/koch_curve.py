def koch_curve(iteration, p1, p2):
    """
    Genera los puntos de la curva de Koch entre dos puntos p1 y p2
    con un número de iteraciones dado.
    p1, p2: tuplas (x, y)
    Devuelve una lista de puntos (tuplas).
    """
    if iteration == 0:
        return [p1, p2]
    
    # Calcular los puntos para subdividir el segmento
    x1, y1 = p1
    x5, y5 = p2
    dx = (x5 - x1) / 3
    dy = (y5 - y1) / 3
    
    x2, y2 = x1 + dx, y1 + dy
    x3 = 0.5 * (x1 + x5) - (3**0.5)/6 * (y5 - y1)
    y3 = 0.5 * (y1 + y5) + (3**0.5)/6 * (x5 - x1)
    x4, y4 = x1 + 2*dx, y1 + 2*dy
    
    # Recursión en cada segmento
    part1 = koch_curve(iteration-1, p1, (x2, y2))[:-1]
    part2 = koch_curve(iteration-1, (x2, y2), (x3, y3))[:-1]
    part3 = koch_curve(iteration-1, (x3, y3), (x4, y4))[:-1]
    part4 = koch_curve(iteration-1, (x4, y4), p2)
    
    return part1 + part2 + part3 + part4
