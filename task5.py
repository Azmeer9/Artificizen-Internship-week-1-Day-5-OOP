class Coordinates:
    def __init__(self, row, column):
        self.row = row
        self.column = column

    def __str__(self):
        return f"Location -> [{self.row}, {self.column}]"

    def __repr__(self):
        return f"Coordinates(row={self.row}, column={self.column})"


def display_coordinate(point):
    print("Using __str__:")
    print(point)

    print("\nUsing __repr__:")
    print(repr(point))


if __name__ == "__main__":
    position = Coordinates(8, 12)

    display_coordinate(position)

    coordinate_list = [
        Coordinates(2, 5),
        Coordinates(7, 9)
    ]

    print("\nCoordinate List:")
    print(coordinate_list)