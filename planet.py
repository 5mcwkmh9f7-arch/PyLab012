class Planet:
    """A planet that moves around the sun."""

    def __init__(self, name, radius, mass, distance, vel_x, vel_y, color):
        self.__name = name
        self.__radius = radius
        self.__mass = mass
        self.__distance = distance
        self.__x = distance
        self.__y = 0.0
        self.__vel_x = vel_x
        self.__vel_y = vel_y
        self.__color = color

    def get_name(self):
        return self.__name

    def get_color(self):
        return self.__color

    def get_radius(self):
        return self.__radius

    def get_mass(self):
        return self.__mass

    def get_distance(self):
        return self.__distance

    def get_x_pos(self):
        return self.__x

    def get_x_vel(self):
        return self.__vel_x

    def get_y_pos(self):
        return self.__y

    def get_y_vel(self):
        return self.__vel_y

    def set_x_vel(self, new_x_vel):
        self.__vel_x = new_x_vel

    def set_y_vel(self, new_y_vel):
        self.__vel_y = new_y_vel

    def set_distance(self, new_distance):
        self.__distance = new_distance

    def move_to(self, new_x, new_y):
        self.__x = new_x
        self.__y = new_y

    def __str__(self):
        return (f"{self.__name} position=({self.__x:.2f}, {self.__y:.2f}) "
                f"velocity=({self.__vel_x:.2f}, {self.__vel_y:.2f}) "
                f"distance={self.__distance:.2f}")
