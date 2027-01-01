from custom_mobjects.palette import BLUE
from manim.animation.creation import Create, Write
from manim.constants import DOWN, RIGHT
from manim.mobject.text.tex_mobject import Tex, Title
from manim.mobject.types.vectorized_mobject import VGroup
from manim.scene.scene import Scene
from manim.utils.color.manim_colors import BLUE_B, GREEN_B, ORANGE, RED_B, YELLOW_B


class Vocali(Scene):
    def construct(self) -> None:
        title = Title("Vocali").set_color(BLUE)

        vowels = (
            VGroup(
                Tex("A", color=ORANGE),
                Tex("E", color=RED_B),
                Tex("I", color=YELLOW_B),
                Tex("O", color=GREEN_B),
                Tex("U", color=BLUE_B),
            )
            .arrange(RIGHT, buff=2)
            .next_to(title, DOWN * 3)
        )

        self.next_section("Vocali")
        self.play(Create(title))

        for v in vowels:
            self.next_section(f"{v}")
            self.play(Write(v))
