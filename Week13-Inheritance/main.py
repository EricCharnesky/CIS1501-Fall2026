import shapes

triangle = shapes.Triangle()
triangle.set_side_length(0, 3)
triangle.set_side_length(1, 4)
triangle.set_side_length(2, 5)

print(triangle.get_area())

print(triangle.get_perimeter())

rectangle = shapes.Rectangle()
rectangle.set_side_length(0, 1)
rectangle.set_side_length(1, 2)
rectangle.set_side_length(2, 3)
rectangle.set_side_length(3, 4)

print(rectangle.get_perimeter())

square = shapes.Square()
square.set_length(4)

print(f'Square perimeter: {square.get_perimeter()} - area: {square.get_area()}')