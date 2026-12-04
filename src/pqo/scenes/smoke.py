"""Escena de prueba: comprueba que Manim y FFmpeg renderizan en GitHub Actions.

No usa LaTeX a propósito, para que la prueba no dependa de instalarlo.
"""
from manim import DOWN, UP, Create, FadeIn, Polygon, Scene, Text, Write


class Prueba(Scene):
    def construct(self):
        self.camera.background_color = "#0B0F14"
        titulo = Text("Por Qué Ocurre", font_size=64, color="#F2F4F7")
        self.play(Write(titulo))
        self.wait(0.5)
        self.play(titulo.animate.to_edge(UP))
        triangulo = Polygon(
            [-2.5, -1.5, 0], [2.5, -1.5, 0], [2.5, 1.2, 0], color="#FFC53D"
        )
        self.play(Create(triangulo))
        pie = Text("Prueba de render", font_size=28, color="#F2F4F7").next_to(
            triangulo, DOWN
        )
        self.play(FadeIn(pie))
        self.wait(1)
