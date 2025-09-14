from figure_areas.figures import *
import pytest

def test_correct_circle_area():
    circle = Circle(1)
    area = circle.area()
    assert area == pi

def test_incorrect_circle_initialization():
    with pytest.raises(ValueError) as exception:
        Circle(-3)
    assert str(exception.value) == 'Radius must be positive'

def test_correct_triangle_area():
    triangle = Triangle(10, 20, 25)
    area = triangle.area()
    p = (10+20+25)/2
    correct_area = (p*(p-10)*(p-20)*(p-25))**0.5
    assert area == correct_area

def test_negative_triangle_initialization():
    with pytest.raises(ValueError) as exception:
        Triangle(-3, 1, 2)
    assert str(exception.value) == 'All arguments must be positive'

def test_incorrect_initialization():
    with pytest.raises(ValueError) as exception:
        Triangle(10, 20, 31)
    assert 'greater then' in str(exception.value)

def test_rect_triangle():
    triangle = Triangle(3, 4, 5)
    assert triangle.is_rect()

def test_non_rest_triangle():
    triangle = Triangle(10, 20, 25)
    assert not triangle.is_rect()