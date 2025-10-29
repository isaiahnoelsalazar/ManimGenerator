from manim import * # pip install manim

class Demo(Scene):
    def construct(self):
        circle = Circle()
        circle.set_fill(PINK, opacity=1)

        square = Square()
        square.flip(RIGHT)
        square.rotate(-3 * TAU / 8)

        square1 = Square()
        square1.set_fill(PINK, opacity=1)
        square1.rotate(-3 * TAU / 8)

        square2 = Square()
        square2.set_fill(GREEN, opacity=1)
        square2.rotate(-2 * TAU / 8)

        self.wait(1)
        self.play(Create(square))
        self.play(Transform(square, circle))
        self.wait(0.25)
        self.play(Transform(square, square1))
        self.play(Transform(square, square2))
        self.wait(0.25)
        self.play(FadeOut(square))
        self.wait(1)

class TextDemo(Scene):
    def construct(self):
        t = Text("Hello")
        self.play(Write(t))
        self.wait(3)

if __name__ == "__main__":
    import subprocess

    params = "manim -pqh main.py Demo".split()
    subprocess.run(params, check=True, capture_output=True, text=True)