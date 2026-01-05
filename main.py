from manim import *
import math

class SineCircle(Scene):
    def construct(self):
        axes = Axes(
            x_range=[0, 2*PI, PI/2],
            y_range=[-1.5, 1.5, 1],
            x_length=6,
            y_length=3,
            tips=False,
        ).shift(RIGHT*3)

        labels = axes.get_axis_labels(x_label=r"\theta", y_label=r"sin(\theta)")
        labels[1].shift(UP)

        circle = Circle(radius=2, color=BLUE).shift(LEFT*3)
        center = circle.get_center()

        dot = Dot(point=center + RIGHT*2, color=YELLOW)

        sine_graph = axes.plot(lambda x: 2*np.sin(x), color=TEAL)
        sine_tracker = ValueTracker(0)

        sine_line = always_redraw(lambda: Line(
            start=axes.c2p(sine_tracker.get_value(), 0),
            end=axes.c2p(sine_tracker.get_value(),
                         2*np.sin(sine_tracker.get_value())),
            color=RED
        ))

        def update_dot(mob):
            angle = sine_tracker.get_value()
            mob.move_to(center + np.array([2*np.cos(angle), 2*np.sin(angle), 0]))

        dot.add_updater(update_dot)

        vertical = always_redraw(lambda: Line(
            start=dot.get_center(),
            end=[dot.get_center()[0], center[1], 0],
            color=GREEN
        ))

        horizontal = always_redraw(lambda: Line(
            start=dot.get_center(),
            end=[center[0], dot.get_center()[1], 0],
            color=RED
        ))

        def update_sine_graph(graph):
            x = sine_tracker.get_value()
            return axes.plot(lambda t: np.sin(t), x_range=[0, x], color=RED)

        sine_graph.add_updater(update_sine_graph)

        dot2 = Dot(color=YELLOW)

        def update_dot2(mob):
            x = sine_tracker.get_value()
            y = 2*np.sin(x)
            # Move the dot to
            mob.move_to(axes.c2p(x, y))

        dot2.add_updater(update_dot2)

        self.play(Create(circle), Create(axes), Write(labels))
        self.play(FadeIn(dot), Create(vertical), Create(horizontal))
        self.play(Create(sine_graph), Create(sine_line), FadeIn(dot2))
        # main animation!!!
        self.play(sine_tracker.animate.set_value(2*PI), run_time=6, rate_func=linear)

        self.wait(3)
