from custom_mobjects.palette import BLUE, YELLOW
from manim import ITALIC
from manim.animation.creation import Write
from manim.constants import DOWN, UP
from manim.mobject.text.tex_mobject import Tex
from manim.mobject.text.text_mobject import Text
from manim.mobject.types.image_mobject import ImageMobject
from manim.scene.scene import Scene


class Uznadze(Scene):
    def construct(self) -> None:
        uzandze_name = Tex("Dimitri Uzandze", font_size=100, color=BLUE).to_edge(UP)
        uzandze_period = Text("1886-1950", font_size=35, slant=ITALIC, color=YELLOW).next_to(
            uzandze_name, DOWN
        )
        uzandze = ImageMobject("assets/imgs/uznadze.png").scale(1.5).to_edge(DOWN)
        uzandze.shift(DOWN * uzandze.height * 2)

        self.play(Write(uzandze_name), Write(uzandze_period))
        self.play(uzandze.animate.next_to(uzandze_period, DOWN), run_time=2)

        self.wait(5)
