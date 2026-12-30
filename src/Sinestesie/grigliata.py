from manim.animation.fading import FadeIn
from manim.mobject.types.image_mobject import ImageMobject
from manim.scene.scene import Scene


class Grigliata(Scene):
    def construct(self) -> None:
        grigliata = ImageMobject("assets/imgs/grigliata.png")\
            .scale(2)
            
        self.play(FadeIn(grigliata))


        self.wait(5)