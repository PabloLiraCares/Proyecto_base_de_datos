# 📊 Proyecto End-to-End: Infraestructura Cloud, Modelado SQL y Análisis de Negocio (Olist E-Commerce)

Este proyecto tiene como objetivo replicar de forma estricta el **flujo de trabajo técnico habitual** de un Analista de Datos en la industria. A través de un entorno de desarrollo profesional utilizando el dataset real de **Olist (Brazilian E-Commerce)**, se aborda desde la ingesta masiva en Python hasta la creación de un modelo relacional en la nube (PostgreSQL/Neon) y la explotación de la información mediante consultas SQL avanzadas y visualización ejecutiva en **Power BI**.

En este repositorio se integran de forma nativa:
* **Entornos virtuales (`venv`) y gestión segura de credenciales (`.env`)** para asegurar la reproducibilidad del código y el versionado limpio con Git.
* **Editores de código (VS Code) conectados a Agentes de IA** (GitHub Copilot / LLMs), utilizándolos de manera crítica como aceleradores de productividad en la escritura de scripts, optimización de consultas y resolución de problemas de modelado.
* **Infraestructura Cloud, SQL y Business Intelligence**, asumiendo la responsabilidad total del diseño, estructuración, claves (primarias/foráneas), modelado dimensional y definición de métricas de negocio.

> **Nota sobre el enfoque del proyecto:** A diferencia de proyectos enfocados únicamente en la extracción de datos corruptos desde APIs, este proyecto se centra estratégicamente en la **arquitectura end-to-end, el modelado relacional, el dominio de SQL avanzado en el día a día y la comunicación visual de métricas de negocio**.

---

## 🏗️ Arquitectura del Flujo de Datos

```text
[CSVs Olist] ➔ [Python (psycopg2 / COPY)] ➔ [PostgreSQL en la nube (Neon)] ➔ [SQL Avanzado & Jupyter] ➔ [Power BI (Modelo Estrella & DAX)]
```

1. **Simulación del Entorno Real e Ingesta Masiva (`scripts/cargar_tablas.py`):** Pipeline aislado en entorno virtual (`venv`) que automatiza la carga eficiente de los CSV hacia PostgreSQL en la nube utilizando `psycopg2` y comandos `COPY`.
2. **Diseño del Esquema Relacional (`scripts/configurar_esquema.py`):** Estructuración de las tablas originales de Olist en la nube, definiendo claves primarias y foráneas e integridad referencial.
3. **Explotación con SQL Avanzado (`scripts/consultas.ipynb`):** Cuaderno de análisis exploratorio que emplea **CTEs (Common Table Expressions)** y **funciones de ventana** para auditar datos, detectar anomalías y responder preguntas de negocio antes de visualizar.
4. **Visualización de Impacto (`powerbi/`):** Limpieza espacial en **Power Query**, diseño de un **Esquema en Estrella**, desarrollo de **14 medidas explícitas en DAX** organizadas en carpetas temáticas y construcción de un informe ejecutivo de 4 páginas.

---

## 📈 Dashboard Ejecutivo (Power BI)

Puedes explorar el informe completo en formato PDF aquí: **[📄 Ver Dashboard en PDF](powerbi/Dashboard_olist.pdf)** o descargar el archivo editable **[Dashboard_olist_dataset.pbix](powerbi/Dashboard_olist_dataset.pbix)**.

### 1. Categorías Más Vendidas y Estacionalidad
Análisis del volumen de artículos comercializados por categoría y evolución mensual, identificando el fuerte pico estacional del *Black Friday* en noviembre.
![Categorías Más Vendidas](assets/01_categorias.png)

### 2. Finanzas y Métodos de Pago
Conversión dinámica de reales brasileños (BRL) a euros (EUR) aplicando tasas de cambio históricas por año (`SUMX` + `SWITCH`), comparativa interanual (`SAMEPERIODLASTYEAR`), peso del coste de envío sobre el ticket y distribución por medio de pago y cuotas.
![Finanzas y Pagos](assets/02_finanzas.png)

### 3. Logística y Tiempos de Entrega
Seguimiento de pedidos entregados vs. retrasados, ranking dinámico del Top 5 de categorías con mayor volumen de incidencias y distribución geográfica por estado y código postal.
![Logística y Entregas](assets/03_logistica.png)

### 4. Satisfacción del Cliente y Reseñas
Evaluación del impacto directo de los tiempos de entrega en la experiencia del usuario y distribución geográfica de la calificación media mediante umbrales objetivos de e-commerce (`≥ 4,0` Excelente, `3,0–3,9` Alerta, `< 3,0` Crítico).
![Satisfacción del Cliente](assets/04_satisfaccion.png)

---

## 💡 Hallazgos Clave del Negocio

* **Impacto crítico de la logística en la satisfacción:** Los pedidos entregados dentro del plazo estimado alcanzan una calificación media de **4,3 ★**, mientras que los pedidos con retraso desploman la valoración hasta **2,3 ★**.
* **Brecha geográfica en la experiencia:** Mientras los estados del sur y sureste interior (São Paulo, Minas Gerais, Paraná) mantienen calificaciones medias superiores a **4,0 ★**, gran parte de la costa noreste y Río de Janeiro entran en zona de alerta (`3,0–3,9 ★`) asociada a mayores incidencias de entrega.
* **Comportamiento financiero y costes:** La tarjeta de crédito concentra la mayor parte de la facturación y el pago en cuotas se dispara en tickets altos, mientras que el coste de envío representa el **13,82 %** del gasto total en 2017.

---

## 🛠️ Retos Técnicos Resueltos en BI y Modelado

* **Deduplicación espacial:** Agrupación de coordenadas en `geolocation` por código postal mediante Power Query para transformar una relación de muchos a muchos (`*:*`) en un esquema en estrella limpio (`1:*`).
* **Control de flujo de filtros en DAX:** Uso selectivo de `CROSSFILTER(..., BOTH)` dentro de `CALCULATE` para habilitar cruces bidireccionales controlados entre tablas de hechos (`order_payments`, `order_items` y `orders`) sin comprometer la integridad del modelo.
* **Cálculo de divisas dinámicas:** Implementación de `SUMX` sobre `VALUES(Calendario[Año])` para aplicar la tasa de cambio histórica correspondiente a cada año antes de totalizar los ingresos en euros.

---

## 📂 Estructura del Proyecto

```text
├── .venv/                             # Entorno virtual (excluido en .gitignore)
├── assets/                            # Capturas de pantalla del dashboard
│   ├── 01_categorias.png
│   ├── 02_finanzas.png
│   ├── 03_logistica.png
│   └── 04_satisfaccion.png
├── data/                              # Archivos CSV en bruto (excluido en .gitignore)
├── powerbi/                           # Archivos de Business Intelligence
│   ├── Dashboard_olist.pdf            # Exportación estática del informe (4 páginas)
│   └── Dashboard_olist_dataset.pbix   # Archivo editable de Power BI
├── scripts/                           # Scripts de Python, esquema y análisis
│   ├── cargar_tablas.py               # Ingesta masiva con psycopg2 y COPY
│   ├── conexion_db.py                 # Gestión de conexión a Neon PostgreSQL
│   ├── configurar_esquema.py          # Definición de tablas, PKs y FKs
│   └── consultas.ipynb                # Consultas SQL avanzadas (CTEs y Window Functions)
├── .env                               # Variables de entorno y credenciales (excluido en .gitignore)
├── .gitignore                         # Archivo de exclusión de Git
├── README.md                          # Documentación completa del proyecto
└── requirements.txt                   # Dependencias del sistema
```
