from manim import *
from custom_mobjects.Tetraktys import Tetraktys

class Second(Scene):
    def construct(self) -> None:
        t = Tetraktys()
        self.add(t)
        self.add(ImageMobject("imgs/pitagorici-aps-logo.png"))

class SecondSecond(Scene):
    def construct(self) -> None:
        t = Tetraktys()
        self.add(t)
        self.add(ImageMobject("imgs/pitagorici-aps-logo.png"))