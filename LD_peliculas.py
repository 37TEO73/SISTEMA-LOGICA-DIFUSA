import numpy as np # type: ignore
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import tkinter as tk
from tkinter import ttk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg # type: ignore
import matplotlib.pyplot as plt # type: ignore

#   LÓGICA DIFUSA

calificacion = np.arange(0, 5.1, 0.1)

rotten = ctrl.Antecedent(calificacion, 'RottenTomatoes')
pelisplus = ctrl.Antecedent(calificacion, 'PelisPlus')
cuevana = ctrl.Antecedent(calificacion, 'Cuevana')

resultado = ctrl.Consequent(calificacion, 'Resultado')

for entrada in [rotten, pelisplus, cuevana]:
    entrada['mala'] = fuzz.trapmf(calificacion, [0, 0, 2.5, 3.0])
    entrada['mediocre'] = fuzz.trimf(calificacion, [2.5, 3.5, 4.0])
    entrada['buena'] = fuzz.trapmf(calificacion, [3.5, 4.0, 5, 5])

resultado['mala'] = fuzz.trapmf(calificacion, [0, 0, 2.5, 3.0])
resultado['mediocre'] = fuzz.trimf(calificacion, [2.5, 3.5, 4.0])
resultado['buena'] = fuzz.trapmf(calificacion, [3.5, 4.0, 5, 5])

reglas = [
    ctrl.Rule(rotten['mala'] & pelisplus['mala'] & cuevana['mala'], resultado['mala']),
    ctrl.Rule(rotten['mala'] & pelisplus['mala'] & cuevana['mediocre'], resultado['mala']),
    ctrl.Rule(rotten['mala'] & pelisplus['mala'] & cuevana['buena'], resultado['mediocre']),
    ctrl.Rule(rotten['mala'] & pelisplus['mediocre'] & cuevana['mala'], resultado['mala']),
    ctrl.Rule(rotten['mala'] & pelisplus['mediocre'] & cuevana['mediocre'], resultado['mediocre']),
    ctrl.Rule(rotten['mala'] & pelisplus['mediocre'] & cuevana['buena'], resultado['mediocre']),
    ctrl.Rule(rotten['mala'] & pelisplus['buena'] & cuevana['mala'], resultado['mediocre']),
    ctrl.Rule(rotten['mala'] & pelisplus['buena'] & cuevana['mediocre'], resultado['mediocre']),
    ctrl.Rule(rotten['mala'] & pelisplus['buena'] & cuevana['buena'], resultado['buena']),
    ctrl.Rule(rotten['mediocre'] & pelisplus['mala'] & cuevana['mala'], resultado['mala']),
    ctrl.Rule(rotten['mediocre'] & pelisplus['mala'] & cuevana['mediocre'], resultado['mala']),
    ctrl.Rule(rotten['mediocre'] & pelisplus['mala'] & cuevana['buena'], resultado['mediocre']),
    ctrl.Rule(rotten['mediocre'] & pelisplus['mediocre'] & cuevana['mala'], resultado['mediocre']),
    ctrl.Rule(rotten['mediocre'] & pelisplus['mediocre'] & cuevana['mediocre'], resultado['mediocre']),
    ctrl.Rule(rotten['mediocre'] & pelisplus['mediocre'] & cuevana['buena'], resultado['mediocre']),
    ctrl.Rule(rotten['mediocre'] & pelisplus['buena'] & cuevana['mala'], resultado['mediocre']),
    ctrl.Rule(rotten['mediocre'] & pelisplus['buena'] & cuevana['mediocre'], resultado['mediocre']),
    ctrl.Rule(rotten['mediocre'] & pelisplus['buena'] & cuevana['buena'], resultado['buena']),
    ctrl.Rule(rotten['buena'] & pelisplus['mala'] & cuevana['mala'], resultado['mala']),
    ctrl.Rule(rotten['buena'] & pelisplus['mala'] & cuevana['mediocre'], resultado['mediocre']),
    ctrl.Rule(rotten['buena'] & pelisplus['mala'] & cuevana['buena'], resultado['mediocre']),
    ctrl.Rule(rotten['buena'] & pelisplus['mediocre'] & cuevana['mala'], resultado['mediocre']),
    ctrl.Rule(rotten['buena'] & pelisplus['mediocre'] & cuevana['mediocre'], resultado['buena']),
    ctrl.Rule(rotten['buena'] & pelisplus['mediocre'] & cuevana['buena'], resultado['buena']),
    ctrl.Rule(rotten['buena'] & pelisplus['buena'] & cuevana['mala'], resultado['buena']),
    ctrl.Rule(rotten['buena'] & pelisplus['buena'] & cuevana['mediocre'], resultado['buena']),
    ctrl.Rule(rotten['buena'] & pelisplus['buena'] & cuevana['buena'], resultado['buena'])
]

sistema_ctrl = ctrl.ControlSystem(reglas)
sistema = ctrl.ControlSystemSimulation(sistema_ctrl)

#   INTERFAZ GRÁFICA

ventana = tk.Tk()
ventana.title("SISTEMA DIFUSO DE RECOMENDACIÓN")
ventana.geometry("880x520")
ventana.minsize(860, 500)

style = ttk.Style(ventana)
try:
    style.theme_use("clam")
except Exception:
    pass

LIGHT = {
    "BG": "#F7F7F9",
    "CARD": "#FFFFFF",
    "TEXT": "#111827",
    "SUBTEXT": "#4B5563",
    "BORDER": "#E5E7EB",
    "PRIMARY": "#0F62FE",
    "PRIMARY_HOVER": "#0043CE"
}
PALETTE = LIGHT

def apply_palette(p):
    ventana.configure(bg=p["BG"])
    style.configure(".", font=("Segoe UI", 10), foreground=p["TEXT"])
    style.configure("TLabel", background=p["BG"], foreground=p["TEXT"])
    style.configure("TRadiobutton", background=p["BG"], foreground=p["TEXT"])
    style.configure("Primary.TButton",
                    background=p["PRIMARY"], foreground="#FFFFFF",
                    padding=8, relief="flat")
    style.map("Primary.TButton",
              background=[("active", p["PRIMARY_HOVER"]), ("disabled", "#9CA3AF")])
    style.configure("Card.TFrame", background=p["CARD"])

apply_palette(PALETTE)

label_title = tk.Label(ventana, text="SISTEMA DE RECOMENDACIÓN DE PELÍCULAS",
                       font=("Segoe UI Semibold", 22),
                       bg=PALETTE["BG"], fg=PALETTE["TEXT"])
label_title.pack(pady=(10, 6))

sub = tk.Label(ventana,
               text="Ingrese calificaciones de 0 a 5 para cada fuente.",
               font=("Segoe UI", 9),
               bg=PALETTE["BG"], fg=PALETTE["SUBTEXT"])
sub.pack(pady=(0, 8))

left_panel = ttk.Frame(ventana, style="Card.TFrame")
left_panel.place(x=24, y=90, width=420, height=300)
left_border = tk.Frame(left_panel, bg=PALETTE["CARD"],
                       highlightbackground=PALETTE["BORDER"], highlightthickness=1)
left_border.pack(fill="both", expand=True)

tk.Label(left_border, text="RottenTomatoes:", bg=PALETTE["CARD"], fg=PALETTE["TEXT"]).place(x=20, y=30)
entry_rt = ttk.Entry(left_border, width=10)
entry_rt.place(x=180, y=30)

tk.Label(left_border, text="PelisPlus:", bg=PALETTE["CARD"], fg=PALETTE["TEXT"]).place(x=20, y=70)
entry_pp = ttk.Entry(left_border, width=10)
entry_pp.place(x=180, y=70)

tk.Label(left_border, text="Cuevana:", bg=PALETTE["CARD"], fg=PALETTE["TEXT"]).place(x=20, y=110)
entry_cv = ttk.Entry(left_border, width=10)
entry_cv.place(x=180, y=110)

right_panel = ttk.Frame(ventana, style="Card.TFrame")
right_panel.place(x=470, y=90, width=380, height=300)
right_border = tk.Frame(right_panel, bg=PALETTE["CARD"],
                        highlightbackground=PALETTE["BORDER"], highlightthickness=1)
right_border.pack(fill="both", expand=True)

label_recomendaciones = tk.Label(right_border, text="RESULTADO",
                                 font=("Segoe UI", 16),
                                 bg=PALETTE["CARD"], fg=PALETTE["TEXT"])
label_recomendaciones.place(x=16, y=12)

card = tk.Frame(right_border, bg=PALETTE["CARD"],
                highlightbackground=PALETTE["BORDER"], highlightthickness=1)
card.place(x=16, y=52, width=340, height=210)

label_mensaje = tk.Message(
    card,
    text="Sin cálculo...",
    font=("Segoe UI", 10),
    width=310,
    justify="left",
    bg=PALETTE["CARD"],
    fg=PALETTE["TEXT"]
)
label_mensaje.place(x=10, y=10)

frame_grafico = tk.Frame(ventana, bg=PALETTE["BG"])
frame_grafico.place(x=200, y=430, width=500, height=250)

canvas_figura = None  

def calcular():
    global canvas_figura
    try:
        rt = float(entry_rt.get())
        pp = float(entry_pp.get())
        cv = float(entry_cv.get())

        if not (0 <= rt <= 5 and 0 <= pp <= 5 and 0 <= cv <= 5):
            label_mensaje.config(text="❌ Error: Las calificaciones deben estar entre 0 y 5.")
            return

        sistema.input['RottenTomatoes'] = rt
        sistema.input['PelisPlus'] = pp
        sistema.input['Cuevana'] = cv
        sistema.compute()

        resultado_final = sistema.output['Resultado']
        if resultado_final <= 2.9:
            clasificacion = "Mala"
        elif resultado_final < 4:
            clasificacion = "Mediocre"
        else:
            clasificacion = "Buena"

        mensaje = f"Valor difuso: {resultado_final:.2f}\nClasificación: {clasificacion}"
        label_mensaje.config(text=mensaje)
        resultado.view(sim=sistema)
        plt.show()
    except ValueError:
        label_mensaje.config(text="❌ Error: Ingrese valores numéricos.")

boton = ttk.Button(ventana, text="¡VAMOS!", width=20,
                   style="Primary.TButton", command=calcular)
boton.place(x=360, y=400)

ventana.mainloop()
