from custom_mobjects.palette import BLUE
from manim.animation.creation import Write
from manim.mobject.text.tex_mobject import Tex
from manim.scene.scene import Scene


class Man(Scene):
    def construct(self) -> None:
        man = Tex(
            r"A man will spend his whole life\\"
            + r"building a ladder to reach the sky.\\"
            + r"Just to find out...\\"
            + r"someone else was born with wings.",
            color=BLUE,
            font_size=80,
        )

        self.play(Write(man), run_time=5)

        self.wait(5)
