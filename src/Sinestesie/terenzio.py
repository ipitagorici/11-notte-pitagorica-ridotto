from manim.animation.fading import FadeIn
from manim.mobject.types.image_mobject import ImageMobject
from manim.scene.scene import Scene


class Terenzio(Scene):
    def construct(self) -> None:
        terenzio = ImageMobject("assets/imgs/terenzio.png")\
            .scale(2)
            
        self.play(FadeIn(terenzio))


        self.wait(5)