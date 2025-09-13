from figure_areas.figures import *

def get_circle_area(radius: float):
    circle = Circle(radius)
    return circle.area()

def get_triangle_area(ab, bc, ac):
    triangle = Triangle(ab, bc, ac)
    return triangle.area()

def is_rectangular_(ab, bc, ac):
    triangle = Triangle(ab, bc, ac)
    return triangle.is_rect()

