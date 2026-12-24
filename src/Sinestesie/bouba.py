from manim import ImageMobject
from manim.animation.fading import FadeIn
from manim.scene.scene import Scene


class Bouba(Scene):
    def construct(self) -> None:
        bouba = ImageMobject("imgs/bouba.png")\
            .scale(2)
            
        self.play(FadeIn(bouba))


        self.wait(5)