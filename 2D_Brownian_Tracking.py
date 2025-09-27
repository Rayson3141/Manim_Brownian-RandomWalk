from manimlib.imports import *
import numpy as np

class BrownianTracking(MovingCameraScene):
    def construct(self):
        # White background
        background = Rectangle(
            width=FRAME_WIDTH,
            height=FRAME_HEIGHT,
            stroke_width=0,
            fill_color=WHITE,
            fill_opacity=1
        )
        self.add(background)

        # Brownian particle
        particle = Dot(color=BLUE).move_to(ORIGIN)
        path = TracedPath(particle.get_center, stroke_color=BLUE, stroke_width=4)
        self.add(particle, path)

        # Target point (first passage location on x-axis)
        target = Dot(color=RED).move_to(RIGHT*4)
        self.add(target)

        # Zoom in initially
        self.play(self.camera_frame.scale, 0.5)

        # Let the camera follow the particle smoothly
        self.camera_frame.add_updater(lambda mob: mob.move_to(particle.get_center()))

        # Animate the Brownian motion (2D wandering)
        for _ in range(300):
            dx = np.random.normal(0, 0.15)   # horizontal step
            dy = np.random.normal(0, 0.15)    # vertical wobble
            particle.shift(RIGHT*dx + UP*dy)
            self.wait(0.07)

        # Stop camera following after motion ends
        self.camera_frame.clear_updaters()