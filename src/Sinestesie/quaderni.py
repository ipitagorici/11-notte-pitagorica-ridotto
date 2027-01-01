from custom_mobjects.palette import BLUE, WHITE, YELLOW
from manim.animation.creation import Create, Write
from manim.constants import DOWN, LEFT, RIGHT
from manim.mobject.geometry.polygram import Rectangle
from manim.mobject.text.tex_mobject import Tex, Title
from manim.mobject.types.vectorized_mobject import VGroup
from manim.scene.scene import Scene
from manim.utils.color.manim_colors import BLUE_B, GREEN_B, PURPLE_B, RED_B, YELLOW_B


class Quaderni(Scene):
    def construct(self) -> None:
        title = Title("Quaderni").set_color(BLUE)

        materie = Tex("Materie:", color=YELLOW).next_to(title, DOWN * 5).to_edge(LEFT)
        ms = (
            VGroup(
                Tex("Italiano"),
                Tex("Matematica"),
                Tex("Storia"),
                Tex("Geografia"),
                Tex("Inglese"),
            )
            .arrange(RIGHT, buff=0.5)
            .next_to(materie)
        )

        cs = VGroup(
            Rectangle(color=WHITE, height=1.5, width=1).set_fill(RED_B, opacity=0.75),
            Rectangle(color=WHITE, height=1.5, width=1).set_fill(BLUE_B, opacity=0.75),
            Rectangle(color=WHITE, height=1.5, width=1).set_fill(GREEN_B, opacity=0.75),
            Rectangle(color=WHITE, height=1.5, width=1).set_fill(
                YELLOW_B, opacity=0.75
            ),
            Rectangle(color=WHITE, height=1.5, width=1).set_fill(
                PURPLE_B, opacity=0.75
            ),
        )
        for i in range(5):
            cs[i].next_to(ms[i], DOWN)

        self.next_section("Quaderni")
        self.play(Create(title))
        self.play(Write(materie))
        self.play(Create(ms))

        for i in range(5):
            self.next_section(f"{cs[i]}")
            self.play(Write(cs[i]))

        self.wait(5)
