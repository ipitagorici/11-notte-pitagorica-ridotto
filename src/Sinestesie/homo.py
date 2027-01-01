from custom_mobjects.palette import BLUE, YELLOW
from manim.animation.creation import Write
from manim.constants import DOWN, UP
from manim.mobject.text.tex_mobject import Tex
from manim.scene.scene import Scene


class HomoSum(Scene):
    def construct(self) -> None:
        homo = Tex(
            r"Homo sum,\\" + r"humani nihil a me alienum puto.",
            color=BLUE,
            font_size=80,
        ).to_edge(UP, buff=1)

        umano = Tex(
            r"Sono umano,\\" + r"nulla di umano mi è estraneo.",
            color=YELLOW,
            font_size=80,
        ).to_edge(DOWN, buff=1)

        self.next_section("Homo")
        self.play(Write(homo))

        self.next_section("Umano")
        self.play(Write(umano))

        self.wait(5)
