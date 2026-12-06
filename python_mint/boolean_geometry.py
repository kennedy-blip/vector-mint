def polygon_area(points):
    if len(points) < 3:
        return 0.0
    total = 0.0
    for i, point in enumerate(points):
        nxt = points[(i + 1) % len(points)]
        total += float(point['x']) * float(nxt['y']) - float(nxt['x']) * float(point['y'])
    return abs(total) / 2.0

def point_in_polygon(point, points):
    inside = False
    j = len(points) - 1
    for i, current in enumerate(points):
        previous = points[j]
        if (current['y'] > point['y']) != (previous['y'] > point['y']):
            cross = (previous['x'] - current['x']) * (point['y'] - current['y']) / (previous['y'] - current['y']) + current['x']
            if point['x'] < cross:
                inside = not inside
        j = i
    return inside
