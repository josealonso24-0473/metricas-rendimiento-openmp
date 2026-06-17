# Análisis de Métricas de Rendimiento en Programación Paralela (OpenMP)

Proyecto académico — UNIBE
Estudiante: José Armando Alonso Polanco (24-0473)
Actividad: Semana 6 — Análisis de Speedup, Eficiencia y Ley de Amdahl

## Descripción

Este repositorio contiene la implementación de un algoritmo de suma de un
arreglo de números enteros utilizando **OpenMP**, junto con el script de
benchmarking y el análisis de las métricas de rendimiento (speedup,
eficiencia y comparación con la Ley de Amdahl) para distintas cantidades de
hilos (1, 2, 4, 8 y 16).

## Estructura del repositorio

```
.
├── suma_paralela_omp.c     # Programa en C con OpenMP (suma paralela del arreglo)
├── benchmark.sh             # Script que ejecuta el programa para p = 1,2,4,8,16
├── analisis.py               # Calcula speedup/eficiencia y genera las gráficas
├── resultados.csv             # Mediciones crudas de tiempo de ejecución
├── tabla_resultados.csv       # Tabla final de speedup y eficiencia
├── grafico_speedup.png        # Gráfica Speedup vs. número de hilos
├── grafico_eficiencia.png     # Gráfica Eficiencia vs. número de hilos
└── Informe_Metricas_Rendimiento_OpenMP.pdf   # Informe completo
```

## Compilación y ejecución

```bash
gcc -O2 -fopenmp suma_paralela_omp.c -o suma_paralela_omp
./suma_paralela_omp <tamano_arreglo> <num_hilos> <repeticiones>

# Ejemplo:
./suma_paralela_omp 100000000 4 20
```

Para reproducir el benchmark completo y el análisis:

```bash
chmod +x benchmark.sh
./benchmark.sh          # genera resultados.csv
python3 analisis.py     # genera tabla_resultados.csv y las gráficas .png
```

## Requisitos

- GCC con soporte OpenMP (`-fopenmp`)
- Python 3 con `numpy`, `scipy` y `matplotlib`

## Nota sobre el entorno de prueba

Las mediciones que se incluyen en `resultados.csv` fueron obtenidas en un
entorno con **un solo núcleo físico disponible**. Esto se documenta y se
discute en detalle en la sección de limitaciones del informe PDF, ya que
afecta directamente los resultados de speedup observados. Se recomienda
re-ejecutar `benchmark.sh` en una máquina multi-núcleo para obtener curvas
de speedup más representativas del comportamiento ideal del algoritmo.

## Autor

José Armando Alonso Polanco — 24-0473
Universidad Iberoamericana (UNIBE)
