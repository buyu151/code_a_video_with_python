from manim import *

class Ball(Scene):
    def construct(self):
        ball = Circle(radius=0.5, color=ORANGE, fill_opacity=1).shift(LEFT * 5)
        self.play(ball.animate.shift(RIGHT * 10), run_time=3)

# run with:  manim -pqh ball_manim.py Ball
