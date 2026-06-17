/* ============================================================================
 * suma_paralela_omp.c
 *
 * Suma de un arreglo de numeros enteros utilizando OpenMP.
 * Permite variar el numero de hilos para medir tiempo de ejecucion,
 * speedup y eficiencia.
 *
 * Compilacion:
 *   gcc -O2 -fopenmp suma_paralela_omp.c -o suma_paralela_omp
 *
 * Ejecucion:
 *   ./suma_paralela_omp <tamano_arreglo> <num_hilos> <repeticiones>
 *
 * Salida (CSV por stdout):
 *   num_hilos,tamano_arreglo,suma_resultante,tiempo_promedio_segundos
 * ============================================================================
 */

#include <stdio.h>
#include <stdlib.h>
#include <omp.h>

int main(int argc, char *argv[]) {

    if (argc < 4) {
        fprintf(stderr,
            "Uso: %s <tamano_arreglo> <num_hilos> <repeticiones>\n",
            argv[0]);
        return 1;
    }

    long N            = atol(argv[1]);
    int  num_hilos    = atoi(argv[2]);
    int  repeticiones = atoi(argv[3]);

    /* Fija el numero de hilos que OpenMP usara en las regiones paralelas */
    omp_set_num_threads(num_hilos);

    /* --- Reserva e inicializacion del arreglo --- */
    int *arreglo = (int *) malloc((size_t) N * sizeof(int));
    if (arreglo == NULL) {
        fprintf(stderr, "Error: no se pudo reservar memoria para N=%ld\n", N);
        return 1;
    }

    for (long i = 0; i < N; i++) {
        arreglo[i] = (int)(i % 100);
    }

    /* --- Medicion del tiempo de ejecucion promedio --- */
    double    tiempo_total = 0.0;
    long long suma_final   = 0;

    for (int r = 0; r < repeticiones; r++) {

        long long suma = 0;
        double inicio = omp_get_wtime();

        /* Region paralela: cada hilo suma una porcion del arreglo y
         * OpenMP combina los resultados parciales mediante reduction(+:) */
        #pragma omp parallel for reduction(+:suma) schedule(static)
        for (long i = 0; i < N; i++) {
            suma += arreglo[i];
        }

        double fin = omp_get_wtime();
        tiempo_total += (fin - inicio);
        suma_final = suma;
    }

    double tiempo_promedio = tiempo_total / repeticiones;

    /* Salida en formato CSV para ser procesada por el script de analisis */
    printf("%d,%ld,%lld,%.6f\n", num_hilos, N, suma_final, tiempo_promedio);

    free(arreglo);
    return 0;
}
