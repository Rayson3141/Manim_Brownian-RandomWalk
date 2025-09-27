from manimlib.imports import *
import numpy as np
import random


class RandomWalkSquareArray(Scene):
    def construct(self):
        # White background rectangle
        background = Rectangle(
            width=FRAME_WIDTH,
            height=FRAME_HEIGHT,
            stroke_width=0,
            fill_color=WHITE,
            fill_opacity=1
        )
        self.add(background)

        step_size = 0.15   # smaller = slower motion
        n_steps = 600      # total number of steps
        run_time = 0.1     # time per step

        # Target (center)
        target = Dot(ORIGIN, color=RED)
        self.add(target)

        #Create text
        add_random_walk_text(self, target)

        # Starting positions (corners + midpoints of a square)
        start_points = [
            2*UP + 2*LEFT, 2*UP, 2*UP + 2*RIGHT,
            2*LEFT,        2*RIGHT,
            2*DOWN + 2*LEFT, 2*DOWN, 2*DOWN + 2*RIGHT
        ]

        walkers = [Dot(p, color=BLUE) for p in start_points]
        paths = []
        for p in start_points:
            path = VMobject(color=BLUE)
            path.set_points_as_corners([p, p])  # initialize with a tiny segment
            path.set_stroke(width=1)
            paths.append(path)

        for w, path in zip(walkers, paths):
            self.add(path, w)

        # Random walk animation
        for _ in range(n_steps):
            new_positions = []
            for i, w in enumerate(walkers):
                pos = w.get_center()

                # Brownian-style step
                # dx, dy = np.random.normal(0, step_size, 2)
                direction = random.choice([
                    np.array([step_size, 0, 0]),
                    np.array([-step_size, 0, 0]),
                    np.array([0, step_size, 0]),
                    np.array([0, -step_size, 0]),
                ])

                # Move slightly towards center
                # direction_to_center = (ORIGIN - pos) * 0.01
                # new_pos = pos + np.array([dx, dy, 0]) + direction_to_center
                new_pos = pos + direction
                new_positions.append(new_pos)

            animations = []
            for w, path, new_pos in zip(walkers, paths, new_positions):
                animations.append(ApplyMethod(w.move_to, new_pos))
                path.add_points_as_corners([new_pos])

            self.play(*animations, run_time=run_time)

def add_random_walk_text(scene, target):
    formula = TexMobject(
        r"S_n = \sum_{k=1}^n X_k, \quad "
        r"X_k \stackrel{\text{i.i.d.}}{\sim} "
        r"\mathrm{Unif}\!\{(1,0),(-1,0),(0,1),(0,-1)\}",color=BLACK
    ).scale(0.4).next_to(target, UP*3)

    expect_text = TextMobject("Expected hitting time:",color=BLACK).scale(0.4).next_to(target, LEFT*3)
    expect_formula = TexMobject(r"\mathbb{E}[T_x] = \infty",color=BLACK).scale(0.6).next_to(expect_text, DOWN)

    rec_text = TextMobject("Yet the walk visits infinitely often:",color=BLACK).scale(0.4).next_to(target, RIGHT*3)
    rec_formula = TexMobject(r"\mathbb{P}(S_n = x \text{ i.o.}) = 1",color=BLACK).scale(0.6).next_to(rec_text, DOWN)

    # Sequential fade-ins
    scene.play(FadeIn(formula))
    scene.wait(1)
    scene.play(FadeIn(expect_text))
    scene.wait(0.5)
    scene.play(FadeIn(expect_formula))
    scene.wait(1)
    scene.play(FadeIn(rec_text))
    scene.wait(0.5)
    scene.play(FadeIn(rec_formula))
    scene.wait(2)
