from manim import *
from math import ceil, sqrt

class CreateCircle(Scene):
    def make_dot_grid(self, n_dots, color=BLUE_B, r=0.07, buff=0.22):
        """
        Build a dot grid with ~square dimensions, placing exactly n_dots dots.
        Chooses cols ~= ceil(sqrt(n)), rows ~= ceil(n/cols).
        """
        if n_dots <= 0:
            raise ValueError("n_dots must be > 0")

        cols = ceil(sqrt(n_dots))
        rows = ceil(n_dots / cols)

        dots = VGroup(*[Dot(radius=r, color=color) for _ in range(n_dots)])
        dots.arrange_in_grid(rows=rows, cols=cols, buff=buff)
        return dots

    def construct(self):
        n_total = 700
        n_selected = 67

        dots = self.make_dot_grid(n_total, color=BLUE_B)
        dots.scale_to_fit_height(5).move_to(ORIGIN)

        ## Draw Main Grid
        self.play(FadeIn(dots, lag_ratio=0.01), run_time=0.8)
        self.wait(0.2)

        tex = Tex(f"{n_total} Total Users", font_size=84)
        tex.next_to(dots, UP, buff=0.4)
        self.play(FadeIn(tex, lag_ratio=0.01), run_time=0.8)

        ## Show Subset
        selected = VGroup(*dots[:n_selected]) # type: ignore
        unselected = VGroup(*dots[n_selected:]) # type: ignore

        self.play(
            FadeOut(tex),
            LaggedStart(
                *[dot.animate.set_color(GREEN_D) for dot in selected], # type: ignore
                lag_ratio=0.02
            ),
            run_time=1.2
        )

        self.wait(0.5)

        target = self.make_dot_grid(n_selected, color=GREEN_D)
        target.scale_to_fit_height(4).move_to(ORIGIN)

        tex = Tex(f"{n_selected} Active Users", font_size=64)
        tex.next_to(selected, UP, buff=0.4)

        self.play(
            Transform(selected, target),
            LaggedStart(
                *[FadeOut(d) for d in unselected],
                lag_ratio=0.02
            ),
            FadeIn(tex, lag_ratio=0.01),
            run_time=1.2
        )

        self.remove(selected, unselected)

        self.play(
            FadeOut(tex),
            target.animate.to_edge(LEFT), 
            run_time=0.8
        )

        arrow = Arrow(start=LEFT, end=RIGHT, color=GOLD)
        arrow.next_to(target, direction=RIGHT)

        self.play(GrowArrow(arrow))

        