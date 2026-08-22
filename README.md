# 📊 Proyecto End-to-End: Infraestructura Cloud, Modelado SQL y Análisis de Negocio Asistido por IA

Este proyecto tiene como objetivo replicar de forma estricta el **flujo de trabajo técnico habitual** de un Analista de Datos en la industria. A través de un entorno de desarrollo profesional, se aborda desde la ingesta de datos hasta la creación de un modelo relacional en la nube y la explotación de la información mediante consultas avanzadas y visualización.

En este repositorio se integran de forma nativa:
* **Entornos virtuales (`venv`) y librerías** especializadas para asegurar la reproducibilidad del código.
* **Editores de código (VSC) conectados a Agentes de IA** (GitHub Copilot / Equivalente), utilizándolos de manera crítica como aceleradores de productividad en la escritura de scripts y consultas.
* **Infraestructura Cloud y SQL**, asumiendo la responsabilidad total del diseño, estructuración, claves (primarias/foráneas) y optimización del modelo de datos.

> **Nota sobre el enfoque del proyecto:** A diferencia de mi proyecto anterior (donde me enfoqué en la extracción de datos altamente corruptos desde APIs y su posterior limpieza profunda en AWS), este proyecto se centra estratégicamente en la **arquitectura, el modelado relacional, el dominio de SQL avanzado en el día a día y la generación de métricas de negocio**.

---

## 🎯 Objetivos Principales del Proyecto

1. **Simulación del Entorno Real:** Desarrollar todo el pipeline dentro de un entorno virtual aislado, gestionando credenciales de forma segura y versionando con Git por línea de comandos.
2. **Diseño de Base de Datos:** Configurar y estructurar una base de datos relacional PostgreSQL en la nube, definiendo correctamente el modelo (hechos y dimensiones) y sus relaciones.
3. **Explotación con SQL Avanzado:** Practicar la lógica diaria de un analista mediante el uso de vistas, tablas temporales, funciones de ventana y CTEs para responder a preguntas de negocio.
4. **Visualización de Impacto:** Conectar la infraestructura a Power BI para diseñar un reporte final con KPIs y datos de interés para la toma de decisiones.

---


## 📅 Estructura del Proyecto

```text
├── .venv/               # Entorno virtual (excluido en .gitignore)
├── data/                # Archivos CSV en bruto (excluido en .gitignore)
├── sql/                 # Scripts de creación de tablas, vistas y consultas
├── scripts/             # Scripts de Python para ETL e ingesta de datos
├── .gitignore           # Archivo de exclusión de Git
├── README.md            # Documentación del proyecto
└── requirements.txt     # Dependencias del sistema
```