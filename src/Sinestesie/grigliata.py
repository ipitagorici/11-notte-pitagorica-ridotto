from manim.animation.fading import FadeIn
from manim.mobject.frame import config
from manim.mobject.types.image_mobject import ImageMobject
from manim.scene.scene import Scene


class Grigliata(Scene):
    def construct(self) -> None:
        grigliata = ImageMobject("assets/imgs/grigliata.png")\
            .scale_to_fit_height(config.frame_height)
            
        self.play(FadeIn(grigliata))


        self.wait(5)