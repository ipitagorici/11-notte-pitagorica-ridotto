import numpy as np
from manim import *


class Titles(Scene):
    """One section per entry of ENTRIES: dots appear in a wave, dash to
    the center and explode into a title card — title as h1, 'by' as h3,
    name+surname as h2."""

    ENTRIES = (
        ("Sinestesie", "Marco Cottignoli"),
        ("Comete", "Emanuele Parini"),
        ("La signora della Luna", "Nikolas Panterini"),
    )

    def play_logo_wave(self, rng):
        """Dots appear, dash to the center, then explode."""
        frame_x, frame_y = 6.9, 3.9
        n_dots = 260

        positions = rng.uniform(
            [-frame_x, -frame_y, 0], [frame_x, frame_y, 0], size=(n_dots, 3)
        )
        palette = [YELLOW_C, GOLD_C, BLUE_C, TEAL_C, WHITE]
        dots = VGroup(
            *[Dot(p, radius=float(rng.uniform(0.03, 0.065))) for p in positions]
        )
        for d in dots:
            d.set_color(palette[rng.integers(len(palette))])

        # --- wave reveal: sinusoidal front sweeping left -> right ---
        front = positions[:, 0] + 1.2 * np.sin(1.5 * positions[:, 1])
        dots_sorted = VGroup(*[dots[i] for i in np.argsort(front)])
        self.play(
            LaggedStart(
                *[FadeIn(d, scale=0.2) for d in dots_sorted],
                lag_ratio=0.85,
                run_time=1.0,
            )
        )

        # --- dash to the center ---
        center_targets = [
            ORIGIN + np.array([rng.uniform(-0.15, 0.15), rng.uniform(-0.15, 0.15), 0])
            for _ in range(n_dots)
        ]
        self.play(
            *[d.animate.move_to(t) for d, t in zip(dots, center_targets)],
            run_time=0.5,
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
            Flash(ORIGIN, line_length=0.5, flash_radius=1.0, color=WHITE, num_lines=16),
            *[
                p.animate.move_to(dest).set_opacity(0)
                for p, dest in zip(particles, destinations)
            ],
            run_time=0.5,
        )

    def title_card(self, title, name):
        """Title as h1, 'by' as h3, name+surname as h2, stacked vertically."""
        title_mobj = Tex(title).set_height(1.2)
        by_label = Text("by", font_size=26, color=GREY_B)
        name_mobj = Text(name, font_size=40, slant=ITALIC)
        byline = VGroup(by_label, name_mobj).arrange(RIGHT, buff=0.3, aligned_edge=DOWN)
        return VGroup(title_mobj, byline).arrange(DOWN, buff=0.6).move_to(ORIGIN)

    def construct(self):
        rng = np.random.default_rng(7)
        for title, name in self.ENTRIES:
            self.next_section(f"{title} - {name}")
            self.play_logo_wave(rng)
            card = self.title_card(title, name)
            self.play(FadeIn(card, scale=0.2), run_time=0.5)
            self.wait(0.3)
            self.play(FadeOut(card, scale=0.9), run_time=0.3)
