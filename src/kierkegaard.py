from custom_mobjects.palette import BLUE
from manim.animation.creation import Write
from manim.animation.fading import FadeIn, FadeOut
from manim.constants import DOWN, UP
from manim.mobject.text.tex_mobject import Tex, Title
from manim.mobject.types.vectorized_mobject import VGroup
from manim.scene.scene import Scene


class Kierkegaard(Scene):
    def construct(self) -> None:
        text_size = 40

        s1 = Title("Ilaria")
        s2 = Title("Anna B.").next_to(s1)
        s3 = Title("Anna R.").next_to(s2)
        s4 = Title("Marco").next_to(s3)

        speakers = VGroup(s1, s2, s3, s4)
        speakers.set_color(BLUE)

        p1 = Tex(
            r"Quello che ogni uomo può compiere, e compie,\\"
            + r"è la sua opera nella vita:\\"
            + r"Se vi fossero persone che realizzano opere ed altre no\\"
            + r"e la cagione fosse la casualità del loro destino,\\"
            + r"lo scetticismo avrebbe il sopravvento.\\"
            r"Ogni persona realizza uguale lavoro.",
            font_size=text_size,
        ).next_to(speakers[0], DOWN*2)
        p2 = Tex(
            r"Bisogna che io sia prudente nell'uso della parola 'realizzare'... \\"
            + r"non perché predico la pigrizia,\\"
            + r"ma perché questa parola è sempre oggetto di scherno\\"
            + r"e come dicesti una volta:\\"
            + r"tu hai studiato il calcolo integrale e differenziale e l’analysis infinitorum\\"
            + r"solo per calcolare quanto dovrebbe realizzare\\"
            + r"chi vuole passare per bravo lavoratore",
            font_size=text_size,
        ).next_to(speakers[1], DOWN*2)
        p3 = Tex(
            r"La parola “realizzare” indica una relazione\\"
            + r"tra la mia azione\\"
            + r"e qualcosa al di fuori di me.\\"
            + r"Questa relazione è quindi al di fuori del volere di un uomo,\\"
            + r"di conseguenza il talento più cospicuo\\"
            + r"o l’uomo più insignificante,\\"
            + r"diventano uguali\\"
            + r"Il talento più bello può realizzare la sua opera,\\"
            + r"ma può realizzarla anche l’uomo più meschino.\\"
            + r"Decido quindi di rinunciare alla superbia di cui vanno tronfi gli uomini;\\"
            + r"io compio la mia opera\\"
            + r"e non perdo tempo a calcolare se ho realizzato qualcosa.",
            font_size=text_size,
        ).next_to(speakers[2], DOWN*2)
        p4 = Tex(
            r"Un faggio che cresce e spande i suoi rami,\\"
            + r"rende felici gli uomini che si ritirano alla sua ombra.\\"
            + r"Ma se il faggio pensasse:”Qui non viene mai anima viva,\\"
            + r"dunque cosa importa che io cresca? Cosa realizzo con questo?”,\\"
            + r"con ciò ritarderebbe solo la sua crescita\\"
            + r"e se un giorno arriverebbe un viandante che direbbe:\\"
            + r"“se solo quest’albero non fosse malformato, mi sarei potuto riposare”.\\"
            + r"Pensa un po’... se l’albero potesse ascoltare!",
            font_size=text_size,
        ).next_to(speakers[3], DOWN*2)

        phrases = VGroup(p1, p2, p3, p4)

        for i in range(4):
            self.next_section(f"Speaker {i}")
            if i == 0:
                self.play(Write(speakers[i]))
                self.play(FadeIn(phrases[i]))
            else:
                self.play(
                    speakers[i].animate.move_to(speakers[i - 1]),
                    speakers[i - 1].animate.shift(UP * 2),
                    phrases[i].animate.move_to(phrases[i - 1], aligned_edge=UP),
                    FadeOut(phrases[i - 1]),
                )

        self.wait(5)
