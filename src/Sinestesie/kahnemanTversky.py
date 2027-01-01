from custom_mobjects.palette import BLUE, YELLOW
from manim.animation.creation import Write
from manim.constants import DOWN, ITALIC, LEFT, RIGHT, UP
from manim.mobject.mobject import Group
from manim.mobject.text.tex_mobject import Tex
from manim.mobject.text.text_mobject import Text
from manim.mobject.types.image_mobject import ImageMobject
from manim.scene.scene import Scene


class KahnemanTversky(Scene):
    def construct(self) -> None:
        kahneman_name = Tex("Daniel Kahneman", font_size=80, color=BLUE).to_edge(UP)
        kahneman_period = Text(
            "1934-2024", slant=ITALIC, font_size=25, color=YELLOW
        ).next_to(kahneman_name, DOWN)
        kahneman = ImageMobject("assets/imgs/kahneman.png").scale(1)
        kahneman.shift(DOWN * kahneman.height * 2)
        kahneman_group = Group(kahneman_name, kahneman_period, kahneman)

        tversky_name = (
            Tex("Amos Tversky", font_size=80, color=BLUE).to_edge(UP).to_edge(RIGHT)
        )
        tversky_period = Text(
            "1937-1996", slant=ITALIC, font_size=25, color=YELLOW
        ).next_to(tversky_name, DOWN)
        tversky = ImageMobject("assets/imgs/tversky.png").scale(0.75).to_edge(RIGHT)
        tversky.shift(DOWN * tversky.height * 2)

        self.next_section("Kahneman")
        self.play(Write(kahneman_name), Write(kahneman_period))
        self.play(kahneman.animate.next_to(kahneman_period, DOWN))

        self.next_section("Tversky")
        self.play(kahneman_group.animate.to_edge(LEFT))
        self.play(Write(tversky_name), Write(tversky_period))
        self.play(tversky.animate.next_to(tversky_period, DOWN))

        self.wait(5)
