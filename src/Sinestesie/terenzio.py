from manim.constants import ITALIC
from manim.animation.creation import Write
from manim.constants import DOWN, UP
from manim.mobject.text.tex_mobject import Tex
from manim.mobject.text.text_mobject import Text
from manim.mobject.types.image_mobject import ImageMobject
from manim.scene.scene import Scene


class Terenzio(Scene):
    def construct(self) -> None:
        terenzio_name = Tex("Terenzio", font_size=100)\
            .to_edge(UP)
        terenzio_period = Text("190-185 a.C.", font_size=35, slant=ITALIC)\
            .next_to(terenzio_name, DOWN)
        terenzio = ImageMobject("assets/imgs/terenzio.png")\
                .scale(2)\
                .to_edge(DOWN)
        terenzio.shift(DOWN*terenzio.height*2)
            
        self.play(Write(terenzio_name), Write(terenzio_period))
        self.play(terenzio.animate.next_to(terenzio_period, DOWN), run_time=2)


        self.wait(5)