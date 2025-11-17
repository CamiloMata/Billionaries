# 📊 Dashboard de Estadísticas de Multimillonarios

Un dashboard interactivo construido con Streamlit que analiza y visualiza datos del "Billionaires Statistics Dataset".

Este proyecto ofrece una visión general de la distribución de la riqueza global, explorando las industrias, países y fuentes de riqueza de las personas más ricas del mundo.

## 🚀 Vista Previa

![Demo del Dashboard](sample.gif)

---

## ✨ Características Principales

El dashboard incluye:

* **Métricas Clave Globales (KPIs):**
    * Número total de multimillonarios.
    * Riqueza total combinada (en trillones de USD).
    * Riqueza promedio (en billones de USD).
    * Edad promedio.

* **Análisis de Riqueza (Top 10):**
    * **Top 10 Países:** Gráfico de barras que muestra la riqueza total por país.
    * **Top 10 Industrias:** Gráfico de pastel que detalla la participación de la riqueza por industria.
    * **Top 10 Fuentes de Riqueza:** Gráfico de barras que identifica las fuentes de ingreso más lucrativas.

* **Análisis Demográfico:**
    * **Distribución de Edades:** Un histograma que muestra la frecuencia de multimillonarios en diferentes rangos de edad.

* **Tabla Detallada:**
    * Un ranking completo, explorable y ordenado de todos los multimillonarios incluidos en el dataset.

---

## 📦 Dataset

Este dashboard utiliza el [Billionaires Statistics Dataset](https://www.kaggle.com/datasets/nelgiriyewithana/billionaires-statistics-dataset).

**Importante:** Para que la aplicación funcione localmente, el archivo `Billionaires Statistics Dataset.csv` debe estar ubicado en la misma carpeta que el script `billionaries.py`.

---

## 💻 Tecnologías Utilizadas

* **Python**
* **Streamlit:** Para la creación del dashboard web interactivo.
* **Pandas:** Para la carga, limpieza y manipulación de datos.
* **Plotly Express:** Para la generación de gráficos interactivos.

---

## 🏃‍♂️ Cómo Ejecutarlo Localmente

Sigue estos pasos para ejecutar el dashboard en tu propia máquina.

1.  **Clona el repositorio:**
    ```bash
    git clone [https://github.com/TU_USUARIO/TU_REPOSITORIO.git](https://github.com/TU_USUARIO/TU_REPOSITORIO.git)
    cd TU_REPOSITORIO
    ```
    *(Reemplaza `TU_USUARIO` y `TU_REPOSITORIO` con tu nombre de usuario y el nombre de tu repo)*

2.  **Crea un entorno virtual (Recomendado):**
    ```bash
    python -m venv venv
    ```
    * En Windows: `.\venv\Scripts\activate`
    * En macOS/Linux: `source venv/bin/activate`

3.  **Instala las dependencias:**
    Crea un archivo `requirements.txt` con el siguiente contenido:
    ```txt
    streamlit
    pandas
    plotly
    ```
    Y luego instálalo:
    ```bash
    pip install -r requirements.txt
    ```
    *(O instálalos manualmente: `pip install streamlit pandas plotly`)*

4.  **Asegúrate de tener el Dataset:**
    Descarga el archivo `Billionaires Statistics Dataset.csv` y colócalo en la raíz de la carpeta del proyecto.

5.  **Ejecuta la aplicación Streamlit:**
    ```bash
    streamlit run billionaries.py
    ```

6.  ¡Abre tu navegador en la dirección `http://localhost:8501` y explora el dashboard!