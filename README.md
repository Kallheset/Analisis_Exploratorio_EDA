# Análisis Exploratorio de Accidentes de Tráfico en Madrid

## Descripción

Práctica técnica final del bloque de Python. El proyecto se divide en dos fases principales:

1. **EDA (Análisis Exploratorio de Datos)**: Estudio profundo del dataset de accidentes del Ayuntamiento de Madrid para identificar patrones, hotspots geográficos y factores de riesgo.
2. **Modelo de Regresión Logística**: Desarrollo de un modelo predictivo para estimar la probabilidad de que un implicado dé positivo en alcohol, utilizando la lógica implementada en `src/models.py`.

### Objetivos principales

- **Pregunta de Negocio**: Identificar en qué franja horaria se producen los accidentes con mayor gravedad y qué condiciones (clima, tipo de accidente, etc.) influyen en ellos.
- **Modelado**: Crear una herramienta capaz de predecir la positividad en alcohol pese al fuerte desbalanceo de los datos originales.

## Estructura del Proyecto

```text
EDA-Final/
|-- data/            # Datasets oficiales (CSV/Excel)
|-- notebooks/       # Notebook principal con el EDA y ejecución del modelo
|-- src/             # Código fuente (clase AlcoholLogisticModel)
|-- outputs/         # Exportación de gráficas y modelos entrenados (PKL)
|-- requirements.txt # Dependencias del proyecto
|-- README.md        # Documentación principal
```

## Requisitos Clave Implementados

- **Variable `ai_alchool`**: Estandarizada como variable binaria (S/N -> 1/0) para el análisis y modelado.
- **Ingeniería de Variables**:
  - `franja_horaria`: Clasificación temporal (Madrugada, Mañana, Tarde, Noche).
  - `gravedad`: Mapeo exhaustivo de la lesividad según el diccionario oficial.
  - `gravedad_binaria`: Agrupación estratégica para análisis de accidentes de alta gravedad.
- **Modelo Balanceado**: Implementación de pesos de clase para compensar el desequilibrio en la positividad de alcohol.

## Instalación y Uso

### Opción 1: Docker (Recomendado)

Si tienes Docker instalado, puedes levantar todo el entorno (incluyendo Jupyter) con un solo comando:

```bash
docker compose up --build
```

Una vez levantado, accede a `http://localhost:8888` en tu navegador para ver los notebooks.

### Opción 2: Instalación Local

1. **Clonar el repositorio**:

    ```bash
    git clone <url-del-repositorio>
    cd EDA-Final
    ```

2. **Crear entorno virtual**:

    ```bash
    python -m venv venv
    source venv/bin/activate  # En Windows: .\venv\Scripts\activate
    ```

3. **Instalar dependencias**:

    ```bash
    pip install -r requirements.txt
    ```

4. **Ejecutar**:
    Abre y ejecuta el notebook `notebooks/EDA_Accidentes_Madrid_Final.ipynb`.
5. **Uso del modelo**:

    ```python
    from src.models import AlcoholLogisticModel
    model = AlcoholLogisticModel.load_model('outputs/modelo_alcohol.pkl')
    ```

## Hallazgos Principales

- **Hotspots**: Se identificaron distritos como Puente de Vallecas y Salamanca con alta densidad de incidentes.
- **Gravedad**: La **madrugada (00-06h)** es la franja más crítica para accidentes graves y fallecidos, correlacionada con una mayor incidencia de alcohol.
- **Meteorología**: Aunque la mayoría ocurre en condiciones normales, la lluvia aumenta drásticamente la frecuencia de colisiones por alcance.

## Datos

- **Fuente**: [Portal de Datos Abiertos - Ayuntamiento de Madrid](https://datos.madrid.es/).
- **Dataset**: Accidentes de tráfico - Detalle.
