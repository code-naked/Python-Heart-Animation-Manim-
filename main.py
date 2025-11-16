from manim import *
import numpy as np

class Heart(Scene):
    def construct(self):
        # Create heart VMobject
        heart = VMobject(color=RED, stroke_width=10)

        def heart_shape(t):
            x = 16 * np.sin(t)**3
            y = 13*np.cos(t) - 5*np.cos(2*t) - 2*np.cos(3*t) - np.cos(4*t)
            return np.array([x/20, y/20, 0])

        # Build the heart curve
        points = [heart_shape(t) for t in np.linspace(0, 2*np.pi, 800)]
        heart.set_points_smoothly(points)

        # MAKE IT BIGGER (x4 scale)
        heart.scale(4)

        # DRAW HEART
        self.play(Create(heart, run_time=2, rate_func=smooth))

        # COLOR TRANSITION
        self.play(heart.animate.set_color(PINK), run_time=0.8)

        # STROKE THICKNESS BOOST
        self.play(heart.animate.set_stroke(width=16), run_time=0.5)

        # CUSTOM PULSE EFFECT
        pulse = heart.copy()
        pulse.set_stroke(color=RED, width=26)
        pulse.set_opacity(0.6)

        self.add(pulse)
        self.play(
            pulse.animate.scale(1.25).set_opacity(0),
            run_time=1,
            rate_func=linear
        )
        self.remove(pulse)

        self.wait(1)
