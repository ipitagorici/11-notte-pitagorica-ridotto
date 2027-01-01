from custom_mobjects.palette import BLUE, YELLOW
from manim.animation.creation import Create, Write
from manim.animation.fading import FadeIn
from manim.constants import DOWN, LEFT, RIGHT, UP
from manim.mobject.geometry.arc import Ellipse
from manim.mobject.geometry.polygram import Rectangle
from manim.mobject.text.tex_mobject import Tex, Title
from manim.mobject.types.vectorized_mobject import VGroup
from manim.scene.scene import Scene
from manim.utils.color.manim_colors import RED_B


class Bundle(Scene):
    def construct(self) -> None:
        title = Title("In Negozio").set_color(BLUE)

        object_1 = Rectangle(color=BLUE, height=1, width=2).shift(LEFT * 2)
        price_1 = Tex("10€").move_to(object_1)
        product_1 = VGroup(object_1, price_1)

        bundle = Ellipse(width=7.5, height=4, color=YELLOW)

        plus = Tex("+")
        object_2 = Rectangle(color=BLUE, height=1, width=2).shift(RIGHT * 2)
        price_2 = Tex("10€").move_to(object_2)
        product_2 = VGroup(object_2, price_2)

        bundle_price = Tex("15€", color=YELLOW).next_to(bundle, UP)

        trick = Tex("!= 10 + 10", color=RED_B).next_to(bundle_price)

        fregatura = VGroup(product_1, plus, product_2, bundle, bundle_price, trick)
        fregatura.shift(DOWN)

        self.next_section("Negozio")
        self.play(Create(title))

        self.next_section("Prodotto1")
        self.play(Create(product_1))

        self.next_section("Bundle")
        self.play(FadeIn(bundle))

        self.next_section("Prodotto2")
        self.play(Write(plus), Create(product_2))

        self.next_section("PrezzoTotale")
        self.play(Write(bundle_price))

        self.next_section("Fregatura")
        self.play(Write(trick))

        self.wait(5)
