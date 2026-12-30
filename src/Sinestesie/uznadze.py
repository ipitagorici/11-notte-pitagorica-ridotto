from manim.animation.fading import FadeIn
from manim.mobject.types.image_mobject import ImageMobject
from manim.scene.scene import Scene


class Uznadze(Scene):
    def construct(self) -> None:
        uznadze = ImageMobject("assets/imgs/uznadze.png")\
            .scale(2)
            
        self.play(FadeIn(uznadze))


        self.wait(5)