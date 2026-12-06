class Sun:
    """The sun sits at the center of the solar system."""

    def __init__(self, name, radius, mass, temp):
        self.__name = name
        self.__radius = radius
        self.__mass = mass
        self.__temp = temp
        self.__x = 0.0
        self.__y = 0.0

    def get_mass(self):
        return self.__mass

    def get_x_pos(self):
        return self.__x

    def get_y_pos(self):
        return self.__y

    def __str__(self):
        return f"{self.__name} mass={self.__mass} position=({self.__x}, {self.__y})"
