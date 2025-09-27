from manimlib.imports import *
import numpy as np

class BrownianSquareArray(Scene):
    def construct(self):
        # Background white
        background = Rectangle(
            width=FRAME_WIDTH,
            height=FRAME_HEIGHT,
            stroke_width=0,
            fill_color=WHITE,
            fill_opacity=1
        )
        self.add(background)

        # Define square size
        square_size = 4

        # Starting positions (corners + midpoints of square)
        starts = [
            [-square_size/2, -square_size/2, 0],  # bottom-left
            [ square_size/2, -square_size/2, 0],  # bottom-right
            [-square_size/2,  square_size/2, 0],  # top-left
            [ square_size/2,  square_size/2, 0],  # top-right
            [ 0, -square_size/2, 0],             # bottom-mid
            [ 0,  square_size/2, 0],             # top-mid
            [-square_size/2, 0, 0],              # left-mid
            [ square_size/2, 0, 0],              # right-mid
        ]

        # Create particles
        particles = VGroup(*[Dot(point=pos, color=RED) for pos in starts])
        self.add(particles)

        # Center goal point
        goal = Dot(point=ORIGIN, color=BLUE)
        self.add(goal)

        # Paths (traces)
        trails = VGroup(*[TracedPath(p.get_center, stroke_color=GRAY, stroke_width=2) for p in particles])
        self.add(trails)

        # Function for random step
        def random_step(point):
            step_size = 0.4
            dx, dy = np.random.normal(0, step_size, 2)  # 2D Brownian step
            return point + np.array([dx, dy, 0])

        # Animate movement
        def update_particles(mob, dt):
            for p in mob:
                new_pos = random_step(p.get_center())
                # Check if near goal
                if np.linalg.norm(new_pos[:2]) < 0.2:
                    p.set_color(GREEN)  # Mark success
                    p.move_to(ORIGIN)
                else:
                    p.move_to(new_pos)
                    # self.wait(0.05)

        particles.add_updater(update_particles)

        # Run animation
        self.wait(35)