from manim import *
import numpy as np


def _square_corners(p, q, centroid):
    """Corners of the square built outward on segment p-q."""
    d = q - p
    length = np.linalg.norm(d)
    normal = np.array([-d[1], d[0], 0.0])
    mid = (p + q) / 2
    if np.dot(normal, mid - centroid) < 0:
        normal = -normal
    normal = normal / length
    return [p, q, q + normal * length, p + normal * length]


def pythagorean_points(rng, n):
    """n points sampled along the outline of a 3-4-5 right triangle
    with squares on all three sides, centered on the origin."""
    a = np.array([0.0, 0.0, 0.0])
    b = np.array([4.0, 0.0, 0.0])
    c = np.array([0.0, 3.0, 0.0])
    centroid = (a + b + c) / 3

    segments = []
    for p, q in ((a, b), (b, c), (c, a)):
        square = _square_corners(p, q, centroid)
        for i in range(4):
            segments.append((square[i], square[(i + 1) % 4]))

    lengths = [np.linalg.norm(b - a) for a, b in segments]
    total = sum(lengths)

    points = []
    for _ in range(n):
        r = rng.uniform(0, total)
        acc = 0.0
        for (p, q), length in zip(segments, lengths):
            if acc + length >= r:
                points.append(p + (r - acc) / length * (q - p))
                break
            acc += length
    points = np.array(points)

    lo, hi = points.min(axis=0), points.max(axis=0)
    points -= (lo + hi) / 2
    points *= min(6.4 / (hi[1] - lo[1]), 12.0 / (hi[0] - lo[0]))
    # keep the half-diagonal inside the 8-unit-tall frame so the figure
    # stays fully visible while it spins
    max_r = np.max(np.linalg.norm(points, axis=1))
    points *= min(1.0, 3.8 / max_r)
    return points


class Intro(Scene):
    """Pre-show loop: dots appear in a wave, drift and sparkle, form a
    Pythagorean figure, spin it up, dash to the center and explode into
    the logo, which then dissolves back into dots at the starting
    positions so the animation can loop seamlessly."""

    def construct(self):
        N_STARS = 300
        STARS_APPEARANCE_DURATION = 15.0
        SPIN_STARTING_SPEED = 0.1  # revolutions per second
        SPIN_ENDING_SPEED = 3.0  # revolutions per second
        SPIN_DURATION = 10.0
        MOVING_DURATION = 15.0

        rng = np.random.default_rng(7)
        frame_x, frame_y = 6.9, 3.9

        logo = ImageMobject("imgs/pitagorici-aps-logo.png")
        logo.set_height(4.6)

        positions = rng.uniform(
            [-frame_x, -frame_y, 0], [frame_x, frame_y, 0], size=(N_STARS, 3)
        )
        palette = [YELLOW_C, GOLD_C, BLUE_C, TEAL_C, WHITE]
        dots = VGroup(
            *[Dot(p, radius=float(rng.uniform(0.03, 0.065))) for p in positions]
        )
        for d in dots:
            d.set_color(palette[rng.integers(len(palette))])

        # --- 1. wave reveal: sinusoidal front sweeping left -> right ---
        front = positions[:, 0] + 1.2 * np.sin(1.5 * positions[:, 1])
        dots_sorted = VGroup(*[dots[i] for i in np.argsort(front)])
        self.play(
            LaggedStart(
                *[FadeIn(d, scale=0.2) for d in dots_sorted],
                lag_ratio=0.85,
                run_time=STARS_APPEARANCE_DURATION,
            )
        )
        self.wait(0.8)

        # --- 2. floating drift: traveling wave of gentle motion ---
        drift_targets = positions + rng.uniform(-0.45, 0.45, (N_STARS, 3))
        self.play(
            *[d.animate.move_to(t) for d, t in zip(dots, drift_targets)],
            run_time=MOVING_DURATION,
            lag_ratio=0.1,
        )

        # --- 3. sparkle: staggered twinkle pulses ---
        twinkling = rng.choice(N_STARS, 120, replace=False)
        self.play(
            LaggedStart(
                *[ScaleInPlace(dots[i], scale_factor=2.0) for i in twinkling],
                lag_ratio=0.4,
                run_time=4.0,
            )
        )

        # --- 4. the Pythagorean figure ---
        figure = pythagorean_points(rng, N_STARS)
        dot_angles = np.arctan2(drift_targets[:, 1], drift_targets[:, 0])
        fig_angles = np.arctan2(figure[:, 1], figure[:, 0])
        targets = [None] * N_STARS
        for i, j in zip(np.argsort(dot_angles), np.argsort(fig_angles)):
            targets[i] = figure[j]
        self.play(
            LaggedStart(
                *[d.animate.move_to(t) for d, t in zip(dots, targets)],
                lag_ratio=0.3,
                run_time=3.5,
            )
        )
        self.wait(0.8)
        # spin-up with constant angular acceleration: speed ramps linearly
        # from SPIN_STARTING_SPEED to SPIN_ENDING_SPEED (rev/s), so the total
        # angle is the average speed times the duration
        spin_angle = (SPIN_STARTING_SPEED + SPIN_ENDING_SPEED) / 2 * SPIN_DURATION * TAU
        spin_rate = lambda s: (
            (
                2 * SPIN_STARTING_SPEED * s
                + (SPIN_ENDING_SPEED - SPIN_STARTING_SPEED) * s**2
            )
            / (SPIN_STARTING_SPEED + SPIN_ENDING_SPEED)
        )
        self.play(
            Rotate(dots, angle=spin_angle, run_time=SPIN_DURATION, rate_func=spin_rate)
        )

        # --- 5. dash to the center ---
        center_targets = [
            ORIGIN + np.array([rng.uniform(-0.15, 0.15), rng.uniform(-0.15, 0.15), 0])
            for _ in range(N_STARS)
        ]
        self.play(
            *[d.animate.move_to(t) for d, t in zip(dots, center_targets)],
            run_time=0.9,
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
            run_time=1.0,
        )

        # --- logo ---
        self.play(FadeIn(logo, scale=1.2), run_time=1.2)
        self.wait(5.0)

        # --- 6. loop-out: logo dissolves into dots swirling back out
        #        to the starting positions, which then fade -> empty screen ---
        loop_dots = VGroup(
            *[
                dots[i]
                .copy()
                .move_to(
                    ORIGIN
                    + np.array([rng.uniform(-0.15, 0.15), rng.uniform(-0.15, 0.15), 0])
                )
                for i in range(N_STARS)
            ]
        )
        swirl = np.argsort(np.arctan2(positions[:, 1], positions[:, 0]))
        self.play(
            FadeOut(logo, scale=0.75),
            LaggedStart(
                *[loop_dots[i].animate.move_to(positions[i]) for i in swirl],
                lag_ratio=0.5,
                run_time=1.8,
            ),
            run_time=1.8,
        )
        self.play(
            LaggedStart(
                *[FadeOut(loop_dots[i], scale=0.4) for i in swirl],
                lag_ratio=0.6,
                run_time=1.4,
            )
        )
        self.wait(0.8)
