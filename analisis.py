"""
analisis.py
Calcula speedup y eficiencia a partir de resultados.csv, estima la fraccion
paralelizable (f) de la Ley de Amdahl mediante ajuste de minimos cuadrados
sobre los datos experimentales, genera la curva teorica de Amdahl con un
valor de f estimado a partir del propio algoritmo, y produce las graficas
y la tabla final usadas en el informe.
"""

import csv
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

# ---------------------------------------------------------------------------
# 1. Cargar y promediar los datos experimentales
# ---------------------------------------------------------------------------
datos = {}  # num_hilos -> lista de tiempos
with open("resultados.csv") as f:
    reader = csv.DictReader(f)
    for row in reader:
        h = int(row["num_hilos"])
        t = float(row["tiempo_seg"])
        datos.setdefault(h, []).append(t)

hilos = sorted(datos.keys())
tiempo_prom = np.array([np.mean(datos[h]) for h in hilos])
tiempo_std  = np.array([np.std(datos[h])  for h in hilos])

T1 = tiempo_prom[0]  # tiempo de referencia con 1 hilo

speedup_exp   = T1 / tiempo_prom
eficiencia_exp = speedup_exp / np.array(hilos)

# ---------------------------------------------------------------------------
# 2. Ley de Amdahl
#    a) f_algoritmo: estimacion razonada a partir de la estructura del
#       algoritmo (ver justificacion en el informe). El bucle de suma es
#       enteramente paralelizable; la parte secuencial corresponde a la
#       creacion/union de hilos y la combinacion final de la reduccion.
#    b) f_ajustado: mejor ajuste de la formula de Amdahl a los datos
#       experimentales observados (minimos cuadrados), para contrastar
#       contra el resultado teorico.
# ---------------------------------------------------------------------------

def amdahl(p, f):
    return 1.0 / ((1.0 - f) + f / p)

f_algoritmo = 0.98  # justificado en el informe

p_continuo = np.linspace(1, 16, 200)
speedup_amdahl_teorico = amdahl(p_continuo, f_algoritmo)

# Ajuste de f a partir de los datos experimentales reales
try:
    popt, _ = curve_fit(amdahl, np.array(hilos, dtype=float), speedup_exp,
                         p0=[0.5], bounds=(0, 1))
    f_ajustado = float(popt[0])
except Exception:
    f_ajustado = 0.0

speedup_amdahl_ajustado = amdahl(p_continuo, f_ajustado)

# Limite asintotico (p -> infinito) para el f teorico
limite_asintotico = 1.0 / (1.0 - f_algoritmo)

# ---------------------------------------------------------------------------
# 3. Guardar tabla de resultados en CSV
# ---------------------------------------------------------------------------
with open("tabla_resultados.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["num_hilos", "tiempo_prom_seg", "desv_std_seg",
                      "speedup_exp", "eficiencia_exp",
                      "speedup_amdahl_f0.98"])
    for i, h in enumerate(hilos):
        writer.writerow([h,
                          f"{tiempo_prom[i]:.6f}",
                          f"{tiempo_std[i]:.6f}",
                          f"{speedup_exp[i]:.4f}",
                          f"{eficiencia_exp[i]:.4f}",
                          f"{amdahl(h, f_algoritmo):.4f}"])

print("f_algoritmo (teorico, razonado):", f_algoritmo)
print("f_ajustado (a partir de datos experimentales):", round(f_ajustado, 4))
print("Limite asintotico de speedup (f=0.98):", round(limite_asintotico, 2))
print()
print("Tabla:")
for i, h in enumerate(hilos):
    print(f"  hilos={h:2d}  T={tiempo_prom[i]:.6f}s (+-{tiempo_std[i]:.6f})  "
          f"S_exp={speedup_exp[i]:.4f}  E_exp={eficiencia_exp[i]:.4f}  "
          f"S_amdahl(f=0.98)={amdahl(h, f_algoritmo):.4f}")

# ---------------------------------------------------------------------------
# 4. Graficas
# ---------------------------------------------------------------------------
plt.rcParams.update({"font.size": 11})

# --- Grafica de Speedup ---
fig, ax = plt.subplots(figsize=(7, 5))
ax.plot(hilos, speedup_exp, "o-", color="#2563eb", linewidth=2,
         markersize=7, label="Speedup experimental")
ax.plot(p_continuo, speedup_amdahl_teorico, "--", color="#dc2626",
         linewidth=2, label=f"Amdahl teorico (f={f_algoritmo})")
ax.plot(p_continuo, speedup_amdahl_ajustado, ":", color="#16a34a",
         linewidth=2, label=f"Amdahl ajustado a datos (f={f_ajustado:.3f})")
ax.plot(p_continuo, p_continuo, "-", color="#9ca3af", linewidth=1,
         label="Speedup ideal (lineal)")
ax.set_xlabel("Numero de hilos (p)")
ax.set_ylabel("Speedup S(p)")
ax.set_title("Speedup vs. numero de hilos")
ax.set_xticks(hilos)
ax.legend(fontsize=9)
ax.grid(True, alpha=0.3)
fig.tight_layout()
fig.savefig("grafico_speedup.png", dpi=150)
plt.close(fig)

# --- Grafica de Eficiencia ---
fig, ax = plt.subplots(figsize=(7, 5))
eficiencia_amdahl_teorico = amdahl(p_continuo, f_algoritmo) / p_continuo
ax.plot(hilos, eficiencia_exp, "o-", color="#2563eb", linewidth=2,
         markersize=7, label="Eficiencia experimental")
ax.plot(p_continuo, eficiencia_amdahl_teorico, "--", color="#dc2626",
         linewidth=2, label=f"Eficiencia Amdahl (f={f_algoritmo})")
ax.axhline(1.0, color="#9ca3af", linewidth=1, label="Eficiencia ideal (=1)")
ax.set_xlabel("Numero de hilos (p)")
ax.set_ylabel("Eficiencia E(p)")
ax.set_title("Eficiencia vs. numero de hilos")
ax.set_xticks(hilos)
ax.set_ylim(0, 1.15)
ax.legend(fontsize=9)
ax.grid(True, alpha=0.3)
fig.tight_layout()
fig.savefig("grafico_eficiencia.png", dpi=150)
plt.close(fig)

print("\nGraficas guardadas: grafico_speedup.png, grafico_eficiencia.png")
