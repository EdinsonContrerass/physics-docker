"""
Ejemplo de Manim para Física
============================
Este script demuestra cómo usar Manim para crear animaciones
de conceptos físicos.

Para ejecutar:
    manim -pql ejemplo_manim.py PenduloSimple
    manim -pql ejemplo_manim.py OndaSinusoidal
    manim -pql ejemplo_manim.py CampoElectrico
"""

from manim import *
import numpy as np


class PenduloSimple(Scene):
    """Animación de un péndulo simple"""
    
    def construct(self):
        # Título
        titulo = Text("Péndulo Simple", font_size=48)
        self.play(Write(titulo))
        self.wait()
        self.play(titulo.animate.to_edge(UP))
        
        # Fórmula del período
        formula = MathTex(r"T = 2\pi\sqrt{\frac{L}{g}}")
        formula.next_to(titulo, DOWN)
        self.play(Write(formula))
        self.wait()
        
        # Dibujar el péndulo
        pivot = Dot(ORIGIN + UP * 2, color=WHITE)
        pivot_label = Text("Pivote", font_size=20).next_to(pivot, UP)
        
        # Cuerda y masa
        length = 3
        angle = PI / 6
        
        def pendulum_position(theta):
            return pivot.get_center() + length * np.array([
                np.sin(theta), -np.cos(theta), 0
            ])
        
        bob = Dot(pendulum_position(angle), color=YELLOW, radius=0.2)
        rod = Line(pivot.get_center(), bob.get_center(), color=WHITE)
        
        self.play(
            Create(pivot),
            Write(pivot_label),
            Create(rod),
            Create(bob)
        )
        self.wait()
        
        # Animación del péndulo
        for _ in range(3):
            for theta in np.linspace(angle, -angle, 30):
                new_pos = pendulum_position(theta)
                bob.move_to(new_pos)
                rod.put_start_and_end_on(pivot.get_center(), new_pos)
                self.wait(0.03)
            for theta in np.linspace(-angle, angle, 30):
                new_pos = pendulum_position(theta)
                bob.move_to(new_pos)
                rod.put_start_and_end_on(pivot.get_center(), new_pos)
                self.wait(0.03)
        
        self.wait()


class OndaSinusoidal(Scene):
    """Animación de una onda sinusoidal viajera"""
    
    def construct(self):
        # Título
        titulo = Text("Onda Sinusoidal", font_size=48)
        self.play(Write(titulo))
        self.wait()
        self.play(titulo.animate.to_edge(UP))
        
        # Ecuación de onda
        ecuacion = MathTex(r"y(x,t) = A\sin(kx - \omega t)")
        ecuacion.next_to(titulo, DOWN)
        self.play(Write(ecuacion))
        
        # Ejes
        axes = Axes(
            x_range=[-1, 10, 1],
            y_range=[-2, 2, 1],
            x_length=10,
            y_length=3,
            axis_config={"include_tip": True}
        ).shift(DOWN)
        
        x_label = axes.get_x_axis_label("x")
        y_label = axes.get_y_axis_label("y")
        
        self.play(Create(axes), Write(x_label), Write(y_label))
        
        # Parámetros de la onda
        A = 1.5  # Amplitud
        k = 1    # Número de onda
        omega = 2  # Frecuencia angular
        
        # Crear onda y animarla
        t = ValueTracker(0)
        
        wave = always_redraw(lambda: axes.plot(
            lambda x: A * np.sin(k * x - omega * t.get_value()),
            x_range=[0, 9],
            color=BLUE
        ))
        
        self.play(Create(wave))
        
        # Animar la propagación
        self.play(t.animate.set_value(4 * PI), run_time=6, rate_func=linear)
        
        self.wait()


class CampoElectrico(Scene):
    """Visualización de líneas de campo eléctrico"""
    
    def construct(self):
        # Título
        titulo = Text("Campo Eléctrico", font_size=48)
        self.play(Write(titulo))
        self.wait()
        self.play(titulo.animate.to_edge(UP))
        
        # Ley de Coulomb
        ley = MathTex(r"\vec{E} = k_e \frac{q}{r^2} \hat{r}")
        ley.next_to(titulo, DOWN)
        self.play(Write(ley))
        
        # Carga positiva
        carga_pos = Dot(LEFT * 2, color=RED, radius=0.3)
        label_pos = MathTex("+q", color=RED).next_to(carga_pos, DOWN)
        
        # Carga negativa
        carga_neg = Dot(RIGHT * 2, color=BLUE, radius=0.3)
        label_neg = MathTex("-q", color=BLUE).next_to(carga_neg, DOWN)
        
        self.play(
            Create(carga_pos), Write(label_pos),
            Create(carga_neg), Write(label_neg)
        )
        
        # Líneas de campo
        lineas = VGroup()
        num_lineas = 8
        
        for i in range(num_lineas):
            angle = i * 2 * PI / num_lineas
            start = carga_pos.get_center() + 0.4 * np.array([
                np.cos(angle), np.sin(angle), 0
            ])
            
            # Curva hacia la carga negativa
            control1 = start + np.array([1, np.sin(angle) * 2, 0])
            control2 = carga_neg.get_center() + np.array([-1, np.sin(angle) * 2, 0])
            end = carga_neg.get_center() + 0.4 * np.array([
                np.cos(angle + PI), np.sin(angle + PI), 0
            ])
            
            linea = CubicBezier(start, control1, control2, end, color=YELLOW)
            flecha = Arrow(
                start=linea.point_from_proportion(0.4),
                end=linea.point_from_proportion(0.5),
                color=YELLOW,
                buff=0
            )
            lineas.add(linea, flecha)
        
        self.play(Create(lineas), run_time=2)
        self.wait(2)


class MRU(Scene):
    """Movimiento Rectilíneo Uniforme"""
    
    def construct(self):
        titulo = Text("Movimiento Rectilíneo Uniforme", font_size=40)
        self.play(Write(titulo))
        self.wait()
        self.play(titulo.animate.to_edge(UP))
        
        # Ecuaciones
        ecuaciones = VGroup(
            MathTex(r"x = x_0 + vt"),
            MathTex(r"v = \text{constante}"),
            MathTex(r"a = 0")
        ).arrange(DOWN, aligned_edge=LEFT)
        ecuaciones.to_edge(LEFT).shift(UP)
        
        for eq in ecuaciones:
            self.play(Write(eq))
        
        # Línea de movimiento
        linea = Line(LEFT * 5, RIGHT * 5, color=WHITE).shift(DOWN)
        marcas = VGroup(*[
            Line(UP * 0.1, DOWN * 0.1).shift(DOWN + RIGHT * i)
            for i in range(-5, 6)
        ])
        
        self.play(Create(linea), Create(marcas))
        
        # Partícula
        particula = Dot(LEFT * 5 + DOWN, color=GREEN, radius=0.15)
        velocidad = Arrow(
            particula.get_center(),
            particula.get_center() + RIGHT * 1.5,
            color=RED,
            buff=0
        )
        v_label = MathTex(r"\vec{v}", color=RED).next_to(velocidad, UP)
        
        self.play(Create(particula), Create(velocidad), Write(v_label))
        
        # Animar movimiento
        self.play(
            particula.animate.move_to(RIGHT * 5 + DOWN),
            velocidad.animate.shift(RIGHT * 10),
            v_label.animate.shift(RIGHT * 10),
            run_time=4,
            rate_func=linear
        )
        
        self.wait()


# Para ejecutar todas las escenas:
# manim -pql ejemplo_manim.py PenduloSimple OndaSinusoidal CampoElectrico MRU
