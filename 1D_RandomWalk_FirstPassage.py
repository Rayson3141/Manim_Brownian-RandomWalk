from manimlib.imports import *
import numpy as np

class RandomWalkFirstPassage(Scene):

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

        # Horizontal axis
        line = Line(LEFT * 6, RIGHT * 6, color=BLACK)
        self.add(line)

        # Target point "a"
        a = 3
        target = Dot(color=GREEN, radius=0.1).move_to(RIGHT * a)
        label = TextMobject("a").scale(0.7).next_to(target, UP)
        self.add(target, label)

        # Particle
        particle = Dot(color=RED).move_to(ORIGIN)

        # Generate Brownian-like smooth path
        step_size = 0.05
        max_steps = 1000
        path_points = [ORIGIN]

        for _ in range(max_steps):
            # horizontal drift
            dx = np.random.choice([-1, 1]) * step_size
            new_point = path_points[-1] + np.array([dx, 0, 0])
            path_points.append(new_point)
            if abs(new_point[0]-a) < 0.1:  # Close enough to target
                break

        # Smooth path
        path = VMobject(color=BLUE)
        path.set_points_smoothly(path_points)

        # Trail traced by the particle
        trail = TracedPath(particle.get_center, stroke_color=BLUE, stroke_width=2)
        self.add(trail, particle)

        # Animate
        self.play(MoveAlongPath(particle, path, run_time=20, rate_func=linear))

        # Arrival highlight
        self.play(Flash(target, color=YELLOW, flash_radius=0.5))
        self.wait(1)