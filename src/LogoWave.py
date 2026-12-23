from manim import *
import numpy as np


class LogoWave(Scene):
    """Points pop in like a wave sweeping from the side across the screen,
    then all dash rapidly to the center and explode into the APS logo."""

    def construct(self):
        rng = np.random.default_rng(7)
        frame_x, frame_y = 6.9, 3.9

        # --- logo target ---
        logo = ImageMobject("imgs/pitagorici-aps-logo.png")
        logo.set_height(4.6)

        # --- scattered dots ---
        n_dots = 260
        palette = [YELLOW_C, GOLD_C, BLUE_C, TEAL_C, WHITE]
        positions = rng.uniform(
            [-frame_x, -frame_y, 0], [frame_x, frame_y, 0], size=(n_dots, 3)
        )
        dots = VGroup(
            *[
                Dot(p, radius=float(rng.uniform(0.03, 0.065)))
                for p in positions
            ]
        )
        for d in dots:
            d.set_color(palette[rng.integers(len(palette))])

        # --- wave reveal: sinusoidal front sweeping left -> right ---
        front = positions[:, 0] + 1.2 * np.sin(1.5 * positions[:, 1])
        dots_sorted = VGroup(*[dots[i] for i in np.argsort(front)])
        self.play(
            LaggedStart(
                *[FadeIn(d, scale=0.2) for d in dots_sorted],
                lag_ratio=0.7,
                run_time=2.4,
            )
        )
        self.wait(0.3)

        # --- rapid dash to the center ---
        targets = [
            ORIGIN + np.array([rng.uniform(-0.15, 0.15), rng.uniform(-0.15, 0.15), 0])
            for _ in range(n_dots)
        ]
        self.play(
            *[
                d.animate.move_to(t)
                for d, t in zip(dots, targets)
            ],
            run_time=0.4,
            lag_ratio=0.05,
        )

        # --- explosion ---
        ring = Circle(radius=0.3, color=WHITE, stroke_width=6).set_fill(
            WHITE, opacity=0.15
        )
        n_particles = 70
        particles = VGroup(
            *[Dot(ORIGIN, radius=0.045, color=WHITE) for _ in range(n_particles)]
        )
        angles = rng.uniform(0, TAU, n_particles)
        distances = rng.uniform(1.5, 4.5, n_particles)
        destinations = [
            np.array([np.cos(a) * d, np.sin(a) * d, 0])
            for a, d in zip(angles, distances)
        ]
        self.play(
            FadeOut(dots, scale=0.3),
            ring.animate.scale(14).set_stroke(opacity=0).set_fill(opacity=0),
            Flash(
                ORIGIN,
                line_length=0.5,
                flash_radius=1.0,
                color=WHITE,
                num_lines=16,
            ),
            *[
                p.animate.move_to(dest).set_opacity(0)
                for p, dest in zip(particles, destinations)
            ],
            run_time=0.7,
        )

        # --- logo reveal ---
        self.play(FadeIn(logo, scale=1.25), run_time=0.8)
        self.wait(1.6)