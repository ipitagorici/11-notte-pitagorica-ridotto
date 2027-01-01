from custom_mobjects.palette import BLUE
from manim.animation.fading import FadeIn
from manim.mobject.text.tex_mobject import Tex
from manim.scene.scene import Scene


class QuestionMark(Scene):
    def construct(self) -> None:
        question = Tex("?", color=BLUE, font_size=300)

        self.play(FadeIn(question))
