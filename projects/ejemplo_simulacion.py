"""
Ejemplos de Simulación de Física
================================
Este script contiene ejemplos de simulaciones numéricas
de sistemas físicos usando NumPy, SciPy y Matplotlib.

Para ejecutar:
    python ejemplo_simulacion.py
"""

import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import odeint
from scipy.constants import g, c, h, hbar, e, m_e


def simulacion_oscilador_armonico():
    """
    Simula un oscilador armónico simple y amortiguado.
    """
    print("\n" + "=" * 50)
    print("OSCILADOR ARMÓNICO")
    print("=" * 50)
    
    # Parámetros
    m = 1.0      # masa (kg)
    k = 10.0     # constante del resorte (N/m)
    b = 0.5      # coeficiente de amortiguamiento
    
    omega_0 = np.sqrt(k / m)  # frecuencia natural
    gamma = b / (2 * m)       # factor de amortiguamiento
    
    print(f"Frecuencia natural: ω₀ = {omega_0:.3f} rad/s")
    print(f"Factor de amortiguamiento: γ = {gamma:.3f}")
    
    # Ecuación diferencial: m*x'' + b*x' + k*x = 0
    def oscilador(y, t, omega_0, gamma):
        x, v = y
        dxdt = v
        dvdt = -2 * gamma * v - omega_0**2 * x
        return [dxdt, dvdt]
    
    # Condiciones iniciales
    x0 = 1.0  # posición inicial (m)
    v0 = 0.0  # velocidad inicial (m/s)
    y0 = [x0, v0]
    
    # Tiempo de simulación
    t = np.linspace(0, 10, 1000)
    
    # Resolver
    solucion = odeint(oscilador, y0, t, args=(omega_0, gamma))
    x = solucion[:, 0]
    v = solucion[:, 1]
    
    # Graficar
    fig, axes = plt.subplots(2, 2, figsize=(12, 8))
    
    # Posición vs tiempo
    axes[0, 0].plot(t, x, 'b-', linewidth=2)
    axes[0, 0].set_xlabel('Tiempo (s)')
    axes[0, 0].set_ylabel('Posición (m)')
    axes[0, 0].set_title('Posición vs Tiempo')
    axes[0, 0].grid(True)
    
    # Velocidad vs tiempo
    axes[0, 1].plot(t, v, 'r-', linewidth=2)
    axes[0, 1].set_xlabel('Tiempo (s)')
    axes[0, 1].set_ylabel('Velocidad (m/s)')
    axes[0, 1].set_title('Velocidad vs Tiempo')
    axes[0, 1].grid(True)
    
    # Diagrama de fase
    axes[1, 0].plot(x, v, 'g-', linewidth=1)
    axes[1, 0].set_xlabel('Posición (m)')
    axes[1, 0].set_ylabel('Velocidad (m/s)')
    axes[1, 0].set_title('Diagrama de Fase')
    axes[1, 0].grid(True)
    
    # Energía
    E_cinetica = 0.5 * m * v**2
    E_potencial = 0.5 * k * x**2
    E_total = E_cinetica + E_potencial
    
    axes[1, 1].plot(t, E_cinetica, 'r-', label='Ec')
    axes[1, 1].plot(t, E_potencial, 'b-', label='Ep')
    axes[1, 1].plot(t, E_total, 'k--', label='E total')
    axes[1, 1].set_xlabel('Tiempo (s)')
    axes[1, 1].set_ylabel('Energía (J)')
    axes[1, 1].set_title('Energía del Sistema')
    axes[1, 1].legend()
    axes[1, 1].grid(True)
    
    plt.tight_layout()
    plt.savefig('/workspace/media/oscilador_armonico.png', dpi=150)
    plt.show()
    print("✓ Gráfico guardado: oscilador_armonico.png")


def simulacion_tiro_parabolico():
    """
    Simula el movimiento de proyectiles con resistencia del aire.
    """
    print("\n" + "=" * 50)
    print("TIRO PARABÓLICO CON RESISTENCIA DEL AIRE")
    print("=" * 50)
    
    # Parámetros
    v0 = 50.0        # velocidad inicial (m/s)
    angulo = 45      # ángulo de lanzamiento (grados)
    m = 0.145        # masa del proyectil (kg) - pelota de béisbol
    rho = 1.225      # densidad del aire (kg/m³)
    Cd = 0.47        # coeficiente de arrastre (esfera)
    A = 0.0042       # área transversal (m²)
    
    theta = np.radians(angulo)
    vx0 = v0 * np.cos(theta)
    vy0 = v0 * np.sin(theta)
    
    print(f"Velocidad inicial: {v0} m/s a {angulo}°")
    print(f"Componentes: vx={vx0:.2f} m/s, vy={vy0:.2f} m/s")
    
    # Ecuaciones de movimiento con arrastre
    def proyectil_con_arrastre(y, t, m, rho, Cd, A):
        x, vx, z, vz = y
        v = np.sqrt(vx**2 + vz**2)
        
        # Fuerza de arrastre
        F_arrastre = 0.5 * rho * Cd * A * v**2
        
        ax = -F_arrastre * vx / (m * v) if v > 0 else 0
        az = -g - F_arrastre * vz / (m * v) if v > 0 else -g
        
        return [vx, ax, vz, az]
    
    # Sin resistencia (analítico)
    t_vuelo = 2 * vy0 / g
    t_sin_arrastre = np.linspace(0, t_vuelo, 500)
    x_sin_arrastre = vx0 * t_sin_arrastre
    y_sin_arrastre = vy0 * t_sin_arrastre - 0.5 * g * t_sin_arrastre**2
    
    # Con resistencia (numérico)
    y0 = [0, vx0, 0, vy0]
    t_con_arrastre = np.linspace(0, t_vuelo * 1.5, 1000)
    
    sol = odeint(proyectil_con_arrastre, y0, t_con_arrastre, 
                 args=(m, rho, Cd, A))
    
    x_con_arrastre = sol[:, 0]
    z_con_arrastre = sol[:, 2]
    
    # Filtrar solo la parte del vuelo
    idx = z_con_arrastre >= 0
    x_con_arrastre = x_con_arrastre[idx]
    z_con_arrastre = z_con_arrastre[idx]
    
    # Graficar
    plt.figure(figsize=(10, 6))
    plt.plot(x_sin_arrastre, y_sin_arrastre, 'b-', 
             linewidth=2, label='Sin resistencia')
    plt.plot(x_con_arrastre, z_con_arrastre, 'r--', 
             linewidth=2, label='Con resistencia')
    plt.xlabel('Distancia horizontal (m)')
    plt.ylabel('Altura (m)')
    plt.title('Tiro Parabólico: Comparación con/sin resistencia del aire')
    plt.legend()
    plt.grid(True)
    plt.axis('equal')
    
    plt.savefig('/workspace/media/tiro_parabolico.png', dpi=150)
    plt.show()
    
    print(f"\nResultados:")
    print(f"  Alcance sin resistencia: {x_sin_arrastre[-1]:.2f} m")
    print(f"  Alcance con resistencia: {x_con_arrastre[-1]:.2f} m")
    print(f"  Reducción: {(1 - x_con_arrastre[-1]/x_sin_arrastre[-1])*100:.1f}%")


def simulacion_pendulo_doble():
    """
    Simula un péndulo doble (sistema caótico).
    """
    print("\n" + "=" * 50)
    print("PÉNDULO DOBLE (CAOS)")
    print("=" * 50)
    
    # Parámetros
    L1, L2 = 1.0, 1.0  # longitudes (m)
    m1, m2 = 1.0, 1.0  # masas (kg)
    
    def pendulo_doble(y, t, L1, L2, m1, m2):
        theta1, omega1, theta2, omega2 = y
        
        delta = theta2 - theta1
        
        den1 = (m1 + m2) * L1 - m2 * L1 * np.cos(delta)**2
        den2 = (L2 / L1) * den1
        
        dydt = np.zeros(4)
        dydt[0] = omega1
        dydt[1] = (m2 * L1 * omega1**2 * np.sin(delta) * np.cos(delta) +
                   m2 * g * np.sin(theta2) * np.cos(delta) +
                   m2 * L2 * omega2**2 * np.sin(delta) -
                   (m1 + m2) * g * np.sin(theta1)) / den1
        dydt[2] = omega2
        dydt[3] = (-m2 * L2 * omega2**2 * np.sin(delta) * np.cos(delta) +
                   (m1 + m2) * g * np.sin(theta1) * np.cos(delta) -
                   (m1 + m2) * L1 * omega1**2 * np.sin(delta) -
                   (m1 + m2) * g * np.sin(theta2)) / den2
        
        return dydt
    
    # Condiciones iniciales
    theta1_0 = np.pi / 2  # 90 grados
    theta2_0 = np.pi / 2
    omega1_0, omega2_0 = 0, 0
    
    y0 = [theta1_0, omega1_0, theta2_0, omega2_0]
    t = np.linspace(0, 20, 2000)
    
    sol = odeint(pendulo_doble, y0, t, args=(L1, L2, m1, m2))
    
    theta1 = sol[:, 0]
    theta2 = sol[:, 2]
    
    # Posiciones cartesianas
    x1 = L1 * np.sin(theta1)
    y1 = -L1 * np.cos(theta1)
    x2 = x1 + L2 * np.sin(theta2)
    y2 = y1 - L2 * np.cos(theta2)
    
    # Graficar trayectoria
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))
    
    # Trayectoria de la segunda masa
    axes[0].plot(x2, y2, 'b-', linewidth=0.5, alpha=0.7)
    axes[0].scatter([0], [0], color='black', s=100, zorder=5)
    axes[0].set_xlabel('x (m)')
    axes[0].set_ylabel('y (m)')
    axes[0].set_title('Trayectoria del Péndulo Doble')
    axes[0].set_aspect('equal')
    axes[0].grid(True)
    
    # Ángulos vs tiempo
    axes[1].plot(t, theta1, 'b-', label='θ₁')
    axes[1].plot(t, theta2, 'r-', label='θ₂')
    axes[1].set_xlabel('Tiempo (s)')
    axes[1].set_ylabel('Ángulo (rad)')
    axes[1].set_title('Evolución de los Ángulos')
    axes[1].legend()
    axes[1].grid(True)
    
    plt.tight_layout()
    plt.savefig('/workspace/media/pendulo_doble.png', dpi=150)
    plt.show()
    
    print("✓ Gráfico guardado: pendulo_doble.png")


def constantes_fisicas():
    """
    Muestra las constantes físicas disponibles.
    """
    print("\n" + "=" * 50)
    print("CONSTANTES FÍSICAS (scipy.constants)")
    print("=" * 50)
    
    print(f"\n  g (gravedad terrestre)  = {g} m/s²")
    print(f"  c (velocidad de la luz) = {c} m/s")
    print(f"  h (constante de Planck) = {h} J·s")
    print(f"  ħ (h barra)             = {hbar} J·s")
    print(f"  e (carga del electrón)  = {e} C")
    print(f"  mₑ (masa del electrón)  = {m_e} kg")


if __name__ == "__main__":
    print("""
╔══════════════════════════════════════════════════════╗
║     🔬 SIMULACIONES DE FÍSICA COMPUTACIONAL 🔬       ║
╚══════════════════════════════════════════════════════╝
    """)
    
    # Mostrar constantes físicas
    constantes_fisicas()
    
    # Ejecutar simulaciones
    simulacion_oscilador_armonico()
    simulacion_tiro_parabolico()
    simulacion_pendulo_doble()
    
    print("\n" + "=" * 50)
    print("✅ Todas las simulaciones completadas")
    print("📁 Gráficos guardados en /workspace/media/")
    print("=" * 50)
