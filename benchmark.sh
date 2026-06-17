#!/bin/bash
# ============================================================================
# benchmark.sh
# Ejecuta suma_paralela_omp para distintos numeros de hilos (1,2,4,8,16),
# repitiendo cada configuracion varias veces para obtener una medicion
# estable, y guarda los resultados en resultados.csv
# ============================================================================

set -e

TAMANO_ARREGLO=100000000   # 100 millones de enteros (~400 MB)
REPETICIONES_INTERNAS=20   # repeticiones promediadas dentro del programa C
CORRIDAS_EXTERNAS=5        # corridas independientes por configuracion de hilos
HILOS=(1 2 4 8 16)

SALIDA="resultados.csv"
echo "num_hilos,corrida,tamano_arreglo,suma,tiempo_seg" > "$SALIDA"

for h in "${HILOS[@]}"; do
    for c in $(seq 1 $CORRIDAS_EXTERNAS); do
        LINEA=$(./suma_paralela_omp "$TAMANO_ARREGLO" "$h" "$REPETICIONES_INTERNAS")
        # LINEA = num_hilos,tamano,suma,tiempo
        IFS=',' read -r nh tam suma tiempo <<< "$LINEA"
        echo "${nh},${c},${tam},${suma},${tiempo}" >> "$SALIDA"
        echo "Hilos=${nh} corrida=${c} tiempo=${tiempo}s"
    done
done

echo "Benchmark completo. Resultados guardados en $SALIDA"
