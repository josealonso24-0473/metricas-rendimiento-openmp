# Guion para el video de presentación (3–5 minutos sugeridos)

Este guion es una guía de apoyo para grabar el video que pide la actividad.
No es necesario leerlo palabra por palabra — úsalo como base y explícalo con
tus propias palabras frente a la pantalla compartiendo el código y el PDF.

## 1. Introducción (30 seg)
- "Hola, soy José Alonso, matrícula 24-0473. Este es mi análisis de métricas
  de rendimiento en programación paralela para la Semana 6."
- Menciona brevemente el objetivo: medir speedup, eficiencia y comparar con
  la Ley de Amdahl usando un algoritmo de suma de arreglo en OpenMP.

## 2. Explicación del algoritmo (45 seg)
- Muestra el archivo `suma_paralela_omp.c`.
- Explica: "El algoritmo suma 100 millones de enteros. Es un problema de
  reducción: cada hilo puede sumar una parte del arreglo de forma
  independiente, y al final se combinan los resultados parciales."

## 3. Explicación del código y directivas OpenMP (1 min)
- Señala en pantalla las líneas clave:
  - `omp_set_num_threads(num_hilos)` — controla cuántos hilos se usan.
  - `#pragma omp parallel for reduction(+:suma) schedule(static)` — reparte
    el bucle entre los hilos y combina los resultados sin condiciones de
    carrera.
  - `omp_get_wtime()` — mide el tiempo con precisión.
- Explica brevemente qué hace cada una (puedes apoyarte en la sección 4 del
  informe PDF, que tiene esta misma explicación redactada).

## 4. Resultados (1 min)
- Comparte en pantalla la Tabla 1 del informe y las dos gráficas
  (`grafico_speedup.png`, `grafico_eficiencia.png`).
- Explica: "Como pueden ver, el speedup se mantuvo cercano a 1 en todas las
  configuraciones de hilos, y la eficiencia bajó conforme aumentaban los
  hilos."

## 5. Ley de Amdahl y limitaciones (1 min) — la parte más importante
- "Calculé el límite teórico con la Ley de Amdahl asumiendo que el
  algoritmo es 98% paralelizable, lo que predice un speedup de hasta 12.3x
  con 16 hilos."
- "Sin embargo, los resultados reales no se acercaron a esa predicción.
  Verifiqué el entorno de ejecución con el comando `nproc` y descubrí que
  solo tenía un núcleo físico de CPU disponible. Por eso, aunque el
  algoritmo es paralelizable en teoría, no había hardware paralelo real
  que aprovechar, y todos los hilos compitieron por el mismo núcleo."
- Esto demuestra que entendiste no solo cómo calcular las métricas, sino
  también cómo interpretarlas críticamente.

## 6. Conclusión (30 seg)
- Resume: el algoritmo está bien paralelizado, las métricas se calcularon
  correctamente, y la limitación observada es del entorno de hardware, no
  del diseño del algoritmo.
- Cierra agradeciendo y mencionando el enlace al repositorio en la
  descripción del video.

---

**Tip:** Puedes grabar la pantalla con la grabadora de Windows (Win+Alt+R),
con OBS Studio, o directamente desde Zoom/Google Meet en una llamada
contigo mismo, compartiendo pantalla con el PDF y el editor de código
abiertos.
