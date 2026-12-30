from manim.animation.fading import FadeIn
from manim.constants import LEFT, RIGHT
from manim.mobject.types.image_mobject import ImageMobject
from manim.scene.scene import Scene


class KahnemanTversky(Scene):
    def construct(self) -> None:
        kahneman = ImageMobject("assets/imgs/kahneman.png")\
            .scale(2)\
            .shift(LEFT*2)
        tversky = ImageMobject("assets/imgs/tversky.png")\
            .scale(2)\
            .shift(RIGHT*2)

        self.next_section("Kahneman")
        self.play(FadeIn(kahneman))

        self.next_section("Tversky")
        self.play(FadeIn(tversky))


        self.wait(5)

        