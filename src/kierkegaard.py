from manim.animation.fading import FadeIn, FadeOut
from manim.mobject.text.tex_mobject import Tex
from manim.scene.scene import Scene


class Kierkegaard(Scene):
    def construct(self) -> None:
        p1 = Tex(
            r"Quello che ogni uomo può compiere, e compie,\\"
            + r"è la sua opera nella vita:\\"
            + r"Se vi fossero persone che realizzano opere ed altre no\\"
            + r"e la cagione fosse la casualità del loro destino,\\"
            + r"lo scetticismo avrebbe il sopravvento.\\"
            r"Ogni persona realizza uguale lavoro."
        )
        p2 = Tex(
            r"Bisogna che io sia prudente nell'uso della parola 'realizzare'... \\"
            + r"non perché predico la pigrizia,\\"
            + r"ma perché questa parola è sempre oggetto di scherno\\"
            + r"e come dicesti una volta:\\"
            + r"tu hai studiato il calcolo integrale e differenziale e l’analysis infinitorum\\"
            + r"solo per calcolare quanto dovrebbe realizzare\\"
            + r"chi vuole passare per bravo lavoratore"
        )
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
            + r"e non perdo tempo a calcolare se ho realizzato qualcosa."
        )
        p4 = Tex(
            r"Un faggio che cresce e spande i suoi rami,\\"
            + r"rende felici gli uomini che si ritirano alla sua ombra.\\"
            + r"Ma se il faggio pensasse:”Qui non viene mai anima viva,\\"
            + r"dunque cosa importa che io cresca? Cosa realizzo con questo?”,\\"
            + r"con ciò ritarderebbe solo la sua crescita\\"
            + r"e se un giorno arriverebbe un viandante che direbbe:\\"
            + r"“se solo quest’albero non fosse malformato, mi sarei potuto riposare”.\\"
            + r"Pensa un po’... se l’albero potesse ascoltare!"
        )

        self.next_section("Ilaria")
        self.play(FadeIn(p1))

        self.next_section("AnnaBaldini")
        self.play(FadeOut(p1))
        self.play(FadeIn(p2))

        self.next_section("AnnaRicci")
        self.play(FadeOut(p2))
        self.play(FadeIn(p3))

        self.next_section("Marco")
        self.play(FadeOut(p3))
        self.play(FadeIn(p4))
