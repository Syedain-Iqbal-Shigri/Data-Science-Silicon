from manim import *


class DerivativeVisualization(Scene):
    def construct(self):
        axes = Axes(
            x_range=[-1.5, 2.5, 1],
            y_range=[-1, 5, 1],
            x_length=8,
            y_length=5,
        )
        axes_labels = axes.get_axis_labels(x_label="x", y_label="y")

        func = lambda x: x**2
        graph = axes.plot(func, color=BLUE, x_range=[-1.5, 2.2])
        graph_label = MathTex("f(x) = x^2", color=BLUE).to_corner(UR)

        self.play(Create(axes), Write(axes_labels))
        self.play(Create(graph), Write(graph_label))
        self.wait()

        x_val = ValueTracker(1)

        dot = always_redraw(
            lambda: Dot(
                axes.c2p(x_val.get_value(), func(x_val.get_value())),
                color=YELLOW,
            )
        )

        tangent = always_redraw(
            lambda: axes.get_secant_slope_group(
                x=x_val.get_value(),
                graph=graph,
                dx=0.01,
                secant_line_color=ORANGE,
                secant_line_length=3,
            )
        )

        self.play(FadeIn(dot), Create(tangent))
        self.play(x_val.animate.set_value(2.0), run_time=2)
        self.wait(2)