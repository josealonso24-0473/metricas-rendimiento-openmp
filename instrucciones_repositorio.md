# Cómo subir este proyecto a GitHub (5 minutos)

1. Crea un repositorio nuevo en https://github.com/new
   - Nombre sugerido: `metricas-rendimiento-openmp`
   - Puede ser público o privado (si es privado, asegúrate de poder dar
     acceso de lectura a tu profesora si lo solicita).
   - NO marques "Add a README" (ya tienes uno en esta carpeta).

2. En tu terminal, dentro de esta carpeta del proyecto, ejecuta:

```bash
git init
git add .
git commit -m "Analisis de metricas de rendimiento en programacion paralela (OpenMP)"
git branch -M main
git remote add origin https://github.com/TU_USUARIO/metricas-rendimiento-openmp.git
git push -u origin main
```

3. Copia el enlace del repositorio (la URL que aparece en GitHub) y pégalo:
   - En la portada del informe PDF (sección "Repositorio de código").
   - En la sección 11 ("Entregables del proyecto") del informe.
   - En la descripción del video.

4. Verifica que el repositorio incluya al menos:
   - `suma_paralela_omp.c`
   - `benchmark.sh`
   - `analisis.py`
   - `resultados.csv` y `tabla_resultados.csv`
   - `grafico_speedup.png` y `grafico_eficiencia.png`
   - `Informe_Metricas_Rendimiento_OpenMP.pdf`
   - `README.md`
