import math

def rotate(points, angle_deg, center=(0,0)):
    angle_rad = math.radians(angle_deg)
    cx, cy = center
    rotated = []
    for x, y in points:
        tx, ty = x - cx, y - cy
        rx = tx * math.cos(angle_rad) - ty * math.sin(angle_rad)
        ry = tx * math.sin(angle_rad) + ty * math.cos(angle_rad)
        rotated.append((rx + cx, ry + cy))
    return rotated

def scale(points, scale_factor, center=(0,0)):
    cx, cy = center
    scaled = []
    for x, y in points:
        sx = cx + (x - cx) * scale_factor
        sy = cy + (y - cy) * scale_factor
        scaled.append((sx, sy))
    return scaled

def translate(points, dx, dy):
    translated = []
    for x, y in points:
        translated.append((x + dx, y + dy))
    return translated
