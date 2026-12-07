import math
from typing import override


class Polygon:

    def __init__(self, number_of_sides):
        self._number_of_sides = number_of_sides
        self._side_lengths = [0] * number_of_sides

    def get_number_of_sides(self):
        return self._number_of_sides

    def get_side_length(self, side_index):
        return self._side_lengths[side_index]

    def set_side_length(self, side_index, length):
        if length <= 0:
            raise ValueError("Invalid length")
        self._side_lengths[side_index] = length

    def get_perimeter(self):
        return sum(self._side_lengths)

    def get_area(self):
        raise NotImplementedError

class Rectangle(Polygon):

    def __init__(self):
        super().__init__(4)

    @override
    def set_side_length(self, side_index, length):
        if side_index % 2: # == 1
            super().set_side_length(1, length)
            super().set_side_length(3, length)
        else:
            super().set_side_length(0, length)
            super().set_side_length(2, length)

    def set_length(self, length):
        super().set_side_length(1, length)
        super().set_side_length(3, length)

    def set_width(self, width):
        super().set_side_length(0, width)
        super().set_side_length(2, width)

    @override
    def get_area(self):
        return self.get_side_length(0) * self.get_side_length(1)


class Square(Rectangle):

    # implicit for superclass with NO parameters in init
    #def __init__(self):
    #    super().__init__()

    @override
    def set_side_length(self, side_index, length):
        super().set_length(length)
        super().set_width(length)

    @override
    def set_length(self, length):
        super().set_length(length)
        super().set_width(length)

    @override
    def set_width(self, width):
        super().set_length(width)
        super().set_width(width)

class Triangle(Polygon):

    def __init__(self):
        super().__init__(3)

    @override
    def get_area(self):
        semi_perimeter = self.get_perimeter() / 2
        return math.sqrt( semi_perimeter*
                          (semi_perimeter-self.get_side_length(0))*
                          (semi_perimeter-self.get_side_length(1))*
                          (semi_perimeter-self.get_side_length(2)))