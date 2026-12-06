import random
import time
import turtle


class Simulation:
    """Runs the solar system for a number of periods and draws it with turtle."""

    def __init__(self, solar_system, width, height, num_periods):
        self.solar_system = solar_system
        self.width = width
        self.height = height
        self.num_periods = num_periods

    def draw_stars(self, edge):
        stars = turtle.Turtle()
        stars.hideturtle()
        stars.penup()
        for _ in range(120):
            stars.goto(random.uniform(-edge, edge), random.uniform(-edge, edge))
            stars.dot(random.choice([1, 2, 2, 3]), random.choice(["white", "gray80", "lightblue"]))

    def draw_sun(self):
        sun = self.solar_system.the_sun
        drawer = turtle.Turtle()
        drawer.hideturtle()
        drawer.penup()
        drawer.goto(sun.get_x_pos(), sun.get_y_pos())
        # Layers of color make the sun look like it glows.
        for size, color in [(60, "darkorange3"), (48, "darkorange"), (38, "orange"), (28, "gold"), (18, "yellow")]:
            drawer.dot(size, color)

    def run(self):
        # Set up the turtle window so the sun is in the middle.
        screen = turtle.Screen()
        screen.setup(self.width, self.height)
        screen.bgcolor("black")
        screen.title("Solar System Simulation")
        screen.tracer(0)

        # Fit the biggest orbit inside the window.
        biggest = max(planet.get_distance() for planet in self.solar_system.planets)
        edge = biggest * 1.4
        screen.setworldcoordinates(-edge, -edge, edge, edge)

        self.draw_stars(edge)
        self.draw_sun()

        # One turtle draws each planet and its orbit trail.
        planet_turtles = []
        name_writers = []
        for planet in self.solar_system.planets:
            t = turtle.Turtle()
            t.shape("circle")
            t.shapesize(planet.get_radius() / 40)
            t.color(planet.get_color())
            t.pensize(1)
            t.penup()
            t.goto(planet.get_x_pos(), planet.get_y_pos())
            t.pendown()
            planet_turtles.append(t)

            writer = turtle.Turtle()
            writer.hideturtle()
            writer.penup()
            writer.color("white")
            name_writers.append(writer)

        # Shows the title and the period number in the top corner.
        info = turtle.Turtle()
        info.hideturtle()
        info.penup()
        info.color("white")

        label_gap = edge * 0.07

        for period in range(self.num_periods):
            self.solar_system.move_planets()
            print(f"Period {period + 1}")
            self.solar_system.show_planets()

            for planet, t, writer in zip(self.solar_system.planets, planet_turtles, name_writers):
                t.goto(planet.get_x_pos(), planet.get_y_pos())
                writer.clear()
                writer.goto(planet.get_x_pos(), planet.get_y_pos() + label_gap)
                writer.write(planet.get_name(), align="center", font=("Arial", 9, "bold"))

            info.clear()
            info.goto(-edge * 0.95, edge * 0.88)
            info.write(f"Solar System Simulation   Period {period + 1} of {self.num_periods}",
                       font=("Arial", 11, "bold"))

            screen.update()
            time.sleep(0.005)

        info.goto(-edge * 0.95, -edge * 0.95)
        info.write("Done. Click the window to close.", font=("Arial", 10, "normal"))
        screen.exitonclick()
