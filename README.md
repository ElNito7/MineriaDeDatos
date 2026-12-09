# Minería de Datos

Repositorio con las actividades, tareas y laboratorios de la materia **Aplicaciones de Minería de Datos** (CETYS Universidad, campus Ensenada). El curso recorre el camino completo de un proyecto de datos: entender qué es un dato y cómo se organiza el proceso, limpiar y transformar tablas reales, modelar un almacén de datos, descubrir patrones de compra con reglas de asociación y, al final, agrupar usuarios y analizar redes para detectar fraude.

**Autor:** Ángel Rogelio Camacho Romero ([@ElNito7](https://github.com/ElNito7))

---

## Estructura del repositorio

Cada unidad vive en su propia carpeta y los datos compartidos están en una sola carpeta `datasets/`. Los notebooks leen esos datos con la ruta relativa `../datasets/`, por lo que **funcionan si abres Jupyter dentro de la carpeta del notebook** (el comportamiento por defecto).

```
MineriaDeDatos/
├── 00-verificar-entorno.ipynb
├── requirements.txt
├── datasets/                          Datos compartidos entre unidades
├── unidad-1-fundamentos/              Conceptos (PDF)
├── unidad-2-limpieza-y-geometria/     pandas: resumen, limpieza, escala
├── unidad-3-warehouse-y-olap/         Modelo multidimensional, estrella, OLAP
├── unidad-4-reglas-de-asociacion/     Apriori y minería con restricciones
└── unidad-5-clustering-y-grafos/      K-means, grafos y proyecto final
    └── proyecto-cazadores-de-bots/    Evaluación en tres etapas
```

---

## Contenido por unidad

### Unidad 1 · Fundamentos de la minería de datos

Es la unidad conceptual y se entrega en PDF. En *primer caso de uso* se analiza una cadena de cafeterías ficticia que quiere predecir inventario y reembolsar quejas automáticamente a partir de reseñas con texto y foto: hay que separar los datos estructurados, semiestructurados y no estructurados, y ubicar el problema en los cinco pasos del proceso KDD (selección, preprocesamiento, transformación, minería e interpretación). *Extendiendo el modelo multidimensional* explica la maldición de la dimensionalidad, por qué las distancias pierden significado y cómo los *word embeddings* colocan las palabras en un espacio donde la similitud de coseno mide qué tan cercanas son.

### Unidad 2 · Exploración, limpieza y geometría de datos

Empieza el trabajo práctico con **pandas**. Los notebooks 01 a 03 usan el Titanic para aprender a resumir una tabla (tasas, agrupaciones, cuartiles, valores atípicos, asimetría, curtosis y tablas cruzadas). Los notebooks 04 a 06 pasan a datos sucios de Google Play Store: nulos, duplicados, texto que debe volverse número (`"1,000,000+"`, `"$4.99"`), unidades mezcladas y fechas escritas como texto. El 05 genera `playstore_limpio.csv`, que se reutiliza después.

El bloque 07 trata la *geometría de los datos* en cuatro cuadernos: dos de clase (Titanic) y dos de tarea (Play Store).

| Notebook | Tema | Dataset |
|---|---|---|
| `01-desviacion-estandar` | Desviación estándar manual vs. NumPy; dispersión de `Fare` | Titanic y números aleatorios |
| `02-titanic-resumen` | Resumen, agrupación, varianza y subgrupos pequeños | Titanic |
| `03-asimetria-curtosis-crosstab` | Asimetría, curtosis y tablas cruzadas | Titanic |
| `04-valores-nulos` | Eliminar vs. imputar | Play Store |
| `05-duplicados-y-conversion` | Duplicados y conversión de texto a número | Play Store |
| `06-unidades-y-fechas` | Unidades de medida, fechas y decisiones sobre NaN | Play Store |
| `07a-escalado-y-discretizacion-clase` | Escala, Z-Score, Min-Max, `cut` vs. `qcut` | Titanic |
| `07b-escalado-y-discretizacion-tarea` | Escalamiento y discretización | Play Store |
| `07c-log1p-y-cardinalidad-clase` | `log1p`, cardinalidad y purga de columnas | Titanic |
| `07d-log1p-y-multicolinealidad-tarea` | Transformación logarítmica y multicolinealidad | Play Store |

### Unidad 3 · Modelo multidimensional, Data Warehouse y OLAP

Aquí una tabla pasa a verse como una **matriz de características** X ∈ ℝ^(n×p), donde cada fila es un punto en un espacio de p dimensiones. Con esa idea se calcula la distancia euclidiana entre usuarios, se ve cómo una variable de escala grande domina el resultado y se justifica operar con vectores en NumPy en lugar de recorrer filas con `for`. El notebook 03 lo aplica a un caso de *scouting* de fútbol: buscar al «gemelo» de un jugador estrella comparando distancia euclidiana y de Manhattan.

La segunda mitad pasa al almacenamiento: un **esquema de estrella** (tabla de hechos rodeada de dimensiones) con un ETL en memoria, y las operaciones **OLAP** (*roll-up*, *drill-down*, *slice* y *dice*), primero con datos de una liga de fútbol y luego con un cubo de las canciones más reproducidas de Spotify en 2024. Cierra con ingeniería de características: *label encoding*, *one-hot encoding* y eliminación de texto antes de entregar la matriz a un modelo. `target-encoding.pdf` es el resumen de apoyo para categorías con demasiados valores.

| Notebook | Tema | Dataset |
|---|---|---|
| `01-modelo-multidimensional` | Matriz de características, distancia euclidiana, proyección 3D | Sintéticos |
| `02-estandarizacion-y-distancia` | Por qué cambia la distancia al estandarizar | Sintéticos |
| `03-scouting-geometrico` | Euclidiana vs. Manhattan y visualización 4D | Jugadores 2025-2026 |
| `04-data-warehouse-estrella-clase` | Esquema de estrella, ETL y *roll-up* | Sintéticos |
| `04-data-warehouse-estrella-tarea` | Archivo plano → dimensiones + `Fact_Rendimiento` | Jugadores 2025-2026 |
| `05-operaciones-olap` | Cubo OLAP y 10 consultas analíticas | Spotify 2024 |
| `06-ingenieria-de-caracteristicas` | Label encoding, one-hot y purga de columnas | Jugadores 2025-2026 |

### Unidad 4 · Reglas de asociación

Usa **mlxtend** para descubrir qué elementos tienden a aparecer juntos. Se parte de listas de transacciones, se convierten a matriz booleana, se extraen conjuntos frecuentes con **Apriori** y se generan reglas evaluadas con soporte, confianza y *lift*. Después se agregan métricas que muchos análisis omiten: *leverage*, *conviction*, la dirección de las reglas (la confianza de A→B no es la de B→A) y la correlación Phi junto con las métricas de Zhang, para detectar reglas cuya alta confianza se debe solo a la popularidad del producto. El último laboratorio introduce la **minería con restricciones**: filtrar combos por peso máximo (restricción anti-monótona) y por exclusión mutua de categorías de riesgo.

| Notebook | Caso | Idea central |
|---|---|---|
| `01-apriori-cafeteria` | Cafetería «Café COVA» | De lista a matriz, Apriori y reglas con confianza > 60 % |
| `02-reglas-spotify` | Colaboraciones entre artistas | Cada canción es una «canasta» y los artistas son los artículos |
| `03-reglas-direccionales` | Tienda «GameStore» | Reglas direccionales, *leverage*, *conviction* y Phi |
| `04-minado-con-restricciones` | Almacén «Amazon Hub» | Restricciones de peso y exclusión mutua |

### Unidad 5 · Clustering y grafos

Agrupar usuarios con **K-means** (`01` y `02`) y después pasar de datos tabulares a **redes** con NetworkX: representación de grafos (matriz vs. lista de adyacencia), extracción de un grafo a partir de una tabla, grafos multiplex con varios tipos de relación (caso de la granja de trolls) y la detección matemática de un falso influencer. `metodos-de-clusterizacion.pdf` es el material de apoyo.

| Notebook | Tema |
|---|---|
| `01-k-means` | K-means sobre el comportamiento de jugadores |
| `02-logistica-baja-california` | Exploración y clustering de datos de logística |
| `03-representacion-de-grafos` | Matriz vs. lista de adyacencia |
| `04-extraccion-de-grafos` | De datos tabulares a topología de red (caso Twitch) |
| `05-grafos-multiplex` | Múltiples relaciones sobre los mismos nodos |
| `06-falso-influencer` | Extraer la red y detectar al fraude |

#### Proyecto: Operación Cazadores de Bots

Evaluación final por equipo, planteada como una competencia de Kaggle sobre una red de cuentas falsas. Sus tres etapas están en `unidad-5-clustering-y-grafos/proyecto-cazadores-de-bots/`:

1. **Limpieza y auditoría** (`etapa-1-limpieza-y-auditoria`): diagnóstico exploratorio y pipeline de limpieza e integración de perfiles y logs de actividad. Genera `maestro_usuarios_limpio.csv` y `red_interacciones_limpia.csv`, que `validador_p1.py` comprueba automáticamente.
2. **Modelos de Machine Learning** (`etapa-2-modelos`): un modelo base y una variante con *encoding*, evaluados sobre `train_p2.csv` y `test_p2.csv`.
3. **Topología de la red** (`etapa-3-grafos`): se construye el grafo y se decide a quién suspender con `simulador_negocio_p3.py`, bajo las restricciones de Legal (máximo 10 cuentas y 3 nodos de infraestructura, cero falsos positivos sobre usuarios VIP).

---

## Datasets

| Archivo (`datasets/`) | Registros | Columnas | Se usa en |
|---|--:|--:|---|
| `titanic.csv` | 891 | 12 | Unidad 2 |
| `playstore_limpio.csv` | 9,637 | 13 | Unidad 2 (generado en `05`) |
| `jugadores_2025_2026.csv` | 2,839 | 102 | Unidad 3 |
| `spotify_most_streamed_2024.csv` | 4,600 | 29 | Unidades 3 y 4 |
| `comportamiento_jugadores.csv` | 1,800 | 4 | Unidad 5 |
| `export_api_influencers.csv` | 75 | 4 | Unidad 5 |
| `api_troll_farm.json` | — | — | Unidad 5 |

El notebook `05-duplicados-y-conversion` crea `playstore_limpio.csv` en su propia carpeta y `07b` lo lee de ahí, así que ejecuta el 05 primero (o copia el archivo desde `datasets/`).

Los datos del proyecto final están en su propia carpeta `proyecto-cazadores-de-bots/datasets/`, para que el proyecto pueda entregarse o moverse completo.

**Datos que requieren internet.** Varios notebooks de las unidades 2 a 4 descargan su CSV directamente del repositorio del profesor (`mricardo89/data-mining`), así que necesitan conexión. Los casos de cafetería, GameStore y Amazon Hub usan transacciones sintéticas definidas dentro del propio notebook.

---

## Cómo ejecutarlo

Todo el repositorio usa **Python 3.10** sobre Jupyter.

```bash
git clone https://github.com/ElNito7/MineriaDeDatos.git
cd MineriaDeDatos

conda create -n mineria_datos python=3.10
conda activate mineria_datos
pip install -r requirements.txt

jupyter notebook
```

Abre `00-verificar-entorno.ipynb`: si imprime «¡Entorno configurado con éxito!» junto con un resumen estadístico, todo está listo.

`requirements.txt` no fija versiones; se instalan las más recientes compatibles con tu Python.

---

## Glosario con analogías

| Concepto | Analogía | Unidad |
|---|---|---|
| Matriz de características | Un mapa con *p* ejes donde cada observación es un punto con sus coordenadas | 3 |
| Z-Score vs. Min-Max | Calificar «a la curva» (cuántas desviaciones del promedio) frente a convertir todo a un porcentaje de 0 a 100 | 2 |
| `log1p` | La escala de Richter: comprime diferencias gigantescas para poder compararlas | 2 |
| `cut` vs. `qcut` | Cortar un pastel cada cierto número de centímetros frente a repartirlo en porciones para el mismo número de invitados | 2 |
| Esquema de estrella | Un ticket de supermercado (hechos) cuyos códigos apuntan a catálogos de producto, tienda y fecha (dimensiones) | 3 |
| *Roll-up* / *drill-down* | Alejar o acercar el zoom en un mapa: de ventas por día a ventas por mes y de regreso | 3 |
| Label vs. one-hot | Medallas de oro, plata y bronce (hay orden) frente a colores (no hay orden y no conviene inventarlo) | 3 |
| Soporte, confianza y *lift* | Qué tan seguido aparece un combo en los carritos, qué porcentaje de quienes llevan A también lleva B, y si esa pareja ocurre más de lo esperado por pura casualidad | 4 |
| Restricción anti-monótona | Si una caja ya excede el peso máximo, meterle más cosas solo empeora; se descarta toda esa rama sin revisarla | 4 |
| Grafo multiplex | Un mismo grupo de personas conectadas a la vez por amistad, trabajo y familia: tres mapas de relaciones sobre los mismos nodos | 5 |

---

## Contexto académico

Materia: Aplicaciones de Minería de Datos · CETYS Universidad, Ensenada, B.C.
