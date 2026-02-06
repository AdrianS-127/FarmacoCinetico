import numpy as np
import tkinter as tk
from tkinter import ttk
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# ===============================
# FUNCIÓN DE SIMULACIÓN
# ===============================
def simular():
    peso = float(entry_peso.get())
    t_final = float(entry_tiempo.get())
    D0 = float(entry_iv.get())
    R = float(entry_anestesia.get())
    dose = float(entry_antibiotico.get())
    interval = float(entry_intervalo.get())

    # Ajuste de eliminación (base 80 kg)
    k_base = 0.3
    k = k_base * (80 / peso)

    # Tiempo
    t = np.linspace(0, t_final, 500)

    # Modelos farmacocinéticos
    iv = D0 * np.exp(-k * t)
    anestesia = (R / k) * (1 - np.exp(-k * t))

    antibiotico = np.zeros_like(t)
    for i, time in enumerate(t):
        n_doses = int(time // interval) + 1
        for n in range(n_doses):
            t_dose = n * interval
            if t_dose <= time:
                antibiotico[i] += dose * np.exp(-k * (time - t_dose))

    # Limpiar y redibujar gráfica
    ax.clear()
    ax.plot(t, iv, label="Dosis IV única")
    ax.plot(t, anestesia, label="Anestesia (infusión continua)")
    ax.plot(t, antibiotico, label="Antibiótico (dosis repetidas)")
    ax.set_xlabel("Tiempo (horas)")
    ax.set_ylabel("Cantidad de medicamento (mg)")
    ax.set_title("Modelo farmacocinético (EDO de primer orden)")
    ax.legend()
    ax.grid(True)

    canvas.draw()


# ===============================
# VENTANA PRINCIPAL
# ===============================
root = tk.Tk()
root.title("Modelo interactivo de medicina en el cuerpo")

# Frames
frame_inputs = ttk.Frame(root, padding=10)
frame_inputs.grid(row=0, column=0, sticky="N")

frame_plot = ttk.Frame(root, padding=10)
frame_plot.grid(row=0, column=1)

# ===============================
# CAMPOS DE ENTRADA
# ===============================
def campo(texto, fila, valor):
    ttk.Label(frame_inputs, text=texto).grid(row=fila, column=0, sticky="W", pady=2)
    entry = ttk.Entry(frame_inputs, width=12)
    entry.insert(0, valor)
    entry.grid(row=fila, column=1, pady=2)
    return entry

entry_peso = campo("Peso (kg)", 0, "80")
entry_tiempo = campo("Tiempo total (h)", 1, "24")
entry_iv = campo("Dosis IV (mg)", 2, "100")
entry_anestesia = campo("Infusión anestesia (mg/h)", 3, "20")
entry_antibiotico = campo("Dosis antibiótico (mg)", 4, "50")
entry_intervalo = campo("Intervalo antibiótico (h)", 5, "6")

ttk.Button(frame_inputs, text="Simular", command=simular)\
    .grid(row=6, column=0, columnspan=2, pady=10)

# ===============================
# GRÁFICA INCRUSTADA
# ===============================
fig = Figure(figsize=(6, 4))
ax = fig.add_subplot(111)

canvas = FigureCanvasTkAgg(fig, master=frame_plot)
canvas.get_tk_widget().pack()

root.mainloop()
