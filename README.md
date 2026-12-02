# DataVoz | Sistema de Integración y Análisis de Datos

![Python](https://img.shields.io/badge/Python-3.8-3776AB?logo=python&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?logo=sqlite&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.39-FF4B4B?logo=streamlit&logoColor=white)
![Linux](https://img.shields.io/badge/Ubuntu-20.04-E95420?logo=ubuntu&logoColor=white)

## Descripción

DataVoz es un prototipo de sistema analítico desarrollado en Python para integrar, validar, procesar y visualizar datos provenientes de encuestas realizadas a través de diferentes canales de recolección.

El proyecto surge de un caso de estudio de DataVoz Consultores Ltda., cuya necesidad consiste en centralizar la información, evitar registros duplicados y garantizar la consistencia y trazabilidad de los resultados.

La aplicación implementa un pipeline de procesamiento de datos, almacenamiento en SQLite y un dashboard interactivo desarrollado con Streamlit.

## Objetivos

- Automatizar la integración de datos provenientes de múltiples fuentes.
- Garantizar la calidad y consistencia de la información.
- Detectar registros duplicados, incompletos o inválidos.
- Facilitar la consulta y visualización de resultados.
- Mantener la trazabilidad de los registros procesados.
- Aplicar buenas prácticas de desarrollo, seguridad y accesibilidad.

## Funcionalidades

### Procesamiento de datos

- Lectura de archivos CSV provenientes de encuestas telefónicas y web.
- Validación de campos obligatorios.
- Validación de edades y regiones.
- Clasificación automática por tramos etarios.
- Detección y eliminación de duplicados.
- Registro de respuestas rechazadas y sus motivos.
- Consolidación de información en SQLite.

### Análisis y visualización

- Dashboard interactivo con Streamlit.
- Filtros por región y tramo de edad.
- Agrupación de resultados por preferencia electoral.
- Visualización mediante gráficos de barras y tablas.
- Notificación cuando no existen resultados para los filtros seleccionados.

### Seguridad y calidad

- Consultas SQL parametrizadas.
- Conexión a la base de datos en modo de solo lectura desde el módulo de análisis.
- Minimización de datos almacenados.
- Trazabilidad mediante el archivo y la línea de origen.
- Pruebas unitarias y de integración.
- Comprobaciones manuales de accesibilidad.

## Tecnologías utilizadas

| Tecnología | Aplicación |
|---|---|
| Python 3.8.10 | Procesamiento y lógica del sistema |
| SQLite 3.31.1 | Almacenamiento de datos |
| Streamlit 1.39.0 | Dashboard interactivo |
| CSV | Fuentes de información |
| SQL | Consultas y agrupación de resultados |
| unittest | Pruebas automatizadas |
| Ubuntu 20.04 LTS | Entorno de desarrollo |
| Git y GitHub | Control de versiones |

## Arquitectura del sistema

El proyecto utiliza un flujo de procesamiento ETL (Extract, Transform, Load), separando las responsabilidades de extracción, transformación, almacenamiento, análisis y visualización.

```text
Encuestas telefónicas (CSV) ──┐
                              ├── Pipeline ETL
Encuestas web (CSV) ──────────┘        │
                                      ▼
                             Validación de datos
                                      │
                                      ▼
                               Base de datos
                                  SQLite
                                      │
                                      ▼
                              Análisis de datos
                                      │
                                      ▼
                             Dashboard Streamlit
```

## Estructura del proyecto

```text
DataVoz/
├── datos/
│   ├── telefonica.csv
│   ├── web.csv
│   └── regiones.csv
├── pipeline.py
├── analisis.py
├── app.py
├── test_validacion.py
├── test_integracion.py
├── requirements.txt
├── datavoz.sqlite
├── .gitignore
└── README.md
```

### Componentes principales

| Archivo | Responsabilidad |
|---|---|
| pipeline.py | Extracción, validación, transformación y carga de datos |
| analisis.py | Consultas SQL y agrupación de resultados |
| app.py | Interfaz gráfica y visualización |
| test_validacion.py | Pruebas unitarias |
| test_integracion.py | Pruebas del flujo de procesamiento |
| requirements.txt | Dependencias del proyecto |
| datavoz.sqlite | Base de datos generada por el pipeline |

## Instalación y ejecución

### 1. Crear un entorno virtual

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2. Instalar las dependencias

```bash
pip install -r requirements.txt
```

### 3. Ejecutar el pipeline

```bash
python3 pipeline.py
```

Este proceso valida los archivos CSV y genera la base de datos `datavoz.sqlite`.

### 4. Ejecutar las pruebas automatizadas

```bash
python3 -m unittest -v test_validacion test_integracion
```

### 5. Iniciar el dashboard

```bash
python -m streamlit run app.py --server.address 127.0.0.1 --server.port 8501
```

Abrir en el navegador:

http://127.0.0.1:8501

## Resultados de validación

El sistema fue evaluado utilizando un conjunto controlado de datos sintéticos.

| Indicador | Resultado |
|---|---:|
| Registros recibidos | 5 |
| Registros aceptados | 2 |
| Registros rechazados | 3 |
| Registros duplicados | 1 |
| Registros con edad inválida | 1 |
| Registros incompletos | 1 |

Las pruebas automatizadas verificaron los límites de edad, la clasificación por tramos etarios, la creación de la base de datos y la consistencia de los registros procesados.

## Accesibilidad

Se realizaron comprobaciones manuales considerando criterios de WCAG 2.2:

- Visibilidad del foco.
- Uso de selectores.
- Visualización de mensajes informativos.
- Legibilidad con ampliación al 200 %.
- Comportamiento en ventanas de tamaño reducido.

Estas comprobaciones no constituyen una certificación completa de accesibilidad.

## Privacidad y consideraciones éticas

El proyecto utiliza exclusivamente datos sintéticos y preferencias electorales ficticias con fines académicos y demostrativos.

No contiene información personal real ni registros provenientes del padrón electoral.

Los resultados no representan tendencias electorales reales ni permiten realizar inferencias sobre la población.

## Mejoras futuras

- Automatización del pipeline mediante tareas programadas.
- Incorporación de nuevos canales de recolección.
- Exportación de reportes.
- Ampliación de la cobertura de pruebas automatizadas.
- Registro de versiones y fechas de procesamiento.
- Incorporación de mecanismos de agregación y protección de datos.
- Integración continua mediante GitHub Actions.
- Despliegue en un entorno cloud.

## Referencias

- Servicio Electoral de Chile (2023). Resultados de participación electoral: Plebiscito Constitucional 2022.
- W3C (2024). Web Content Accessibility Guidelines (WCAG) 2.2.
- NIST (2020). Privacy Framework, Version 1.0.

## Autora

**Giannina Ansaldo**

Estudiante de Ingeniería en Informática | Full Stack Developer

[GitHub](https://github.com/GianninaAnsaldo)