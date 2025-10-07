# Dashboard de Ventas con Streamlit

Este es un dashboard interactivo de ventas desarrollado con Streamlit que muestra métricas y visualizaciones de datos de ventas.

## Requisitos Previos

- Python 3.8 o superior
- pip (gestor de paquetes de Python)
- Git (opcional, solo si vas a clonar el repositorio)

## Instalación

### 1. Clonar el repositorio (opcional)
Si tienes el código en un repositorio Git, puedes clonarlo con:

```bash
git clone [URL_DEL_REPOSITORIO]
cd nombre-del-repositorio
```

### 2. Crear un entorno virtual
Es recomendable usar un entorno virtual para aislar las dependencias del proyecto:

```bash
# Crear el entorno virtual
python3 -m venv mi_entorno_streamlit

# Activar el entorno virtual
# En Linux/Mac:
source mi_entorno_streamlit/bin/activate
# En Windows:
# .\mi_entorno_streamlit\Scripts\activate
```

### 3. Instalar dependencias
Con el entorno virtual activado, instala las dependencias:

```bash
pip install streamlit pandas numpy pyngrok
```

## Ejecutar la aplicación

### Opción 1: Modo local
```bash
# Asegúrate de estar en el directorio del proyecto
streamlit run app.py
```

### Opción 2: Con ngrok (para compartir en internet)
Si deseas compartir tu aplicación temporalmente en internet, puedes usar ngrok:

```bash
# Instalar ngrok (si no lo tienes)
# Descargar de: https://ngrok.com/download

# En una terminal, ejecuta:
ngrok http 8501

# En otra terminal, con el entorno virtual activado:
streamlit run app.py --server.port=8501
```

## Estructura del Proyecto

```
.
├── app.py              # Código principal de la aplicación Streamlit
├── README.md           # Este archivo
└── mi_entorno_streamlit/  # Directorio del entorno virtual (no se incluye en el repositorio)
```

## Cómo funciona Streamlit

Streamlit es un framework de Python que permite crear aplicaciones web interactivas con muy poco código. Algunos conceptos clave:

1. **Interfaz de Usuario**: Se crea mediante código Python puro, sin necesidad de HTML o CSS.
2. **Widgets**: Elementos interactivos como botones, selectores y deslizadores.
3. **Caché**: Optimiza el rendimiento almacenando en caché cálculos costosos.
4. **Layout**: Organiza la interfaz con columnas, barras laterales y pestañas.

### Ejemplo Básico

```python
import streamlit as st

# Título
st.title('Mi Primera Aplicación')

# Widgets
nombre = st.text_input('¿Cuál es tu nombre?')
if st.button('Saludar'):
    st.write(f'Hola, {nombre}!')

# Gráfico
import pandas as pd
import numpy as np

df = pd.DataFrame({
    'x': np.random.randn(100),
    'y': np.random.randn(100)
})

st.scatter_chart(df)
```

## Personalización

Puedes personalizar el dashboard modificando `app.py`:
- Añadir más gráficos
- Incluir más filtros
- Cambiar la paleta de colores
- Agregar más páginas

## Solución de Problemas

- **Error de puerto en uso**: Cambia el puerto con `streamlit run app.py --server.port=8502`
- **Problemas con las dependencias**: Asegúrate de tener el entorno virtual activado y las dependencias instaladas.

## Recursos Adicionales

- [Documentación de Streamlit](https://docs.streamlit.io/)
- [Galería de aplicaciones Streamlit](https://streamlit.io/gallery)
- [Tutoriales de Streamlit](https://docs.streamlit.io/develop/tutorials)

## Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo `LICENSE` para más detalles.
