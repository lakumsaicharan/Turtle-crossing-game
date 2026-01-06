from turtle import Turtle

FONT = ("Courier", 24, "normal")


class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.level = 0
        self.penup()
        self.hideturtle()
        self.goto(-280,250)
        self.increase_level()

    def update_scoreboard(self):
        self.clear()
        self.write(f'level: {self.level}', font=FONT, align='left')

    def increase_level(self):
        self.level += 1
        self.update_scoreboard()