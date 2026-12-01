# Análisis Meteorológico con DuckDB y SQL

## Descripción del proyecto

Este proyecto realiza un análisis de datos meteorológicos de Buenos Aires durante el año 2024, utilizando Python, DuckDB y consultas SQL.

El objetivo es explorar información climática, obtener indicadores estadísticos y realizar una limpieza básica de los datos, consultando directamente un archivo CSV sin necesidad de crear una base de datos física.

## Fuente de datos

Los datos fueron descargados desde **Open-Meteo – Historical Weather API**.

- Ubicación: Buenos Aires, Argentina.
- Período: 1 de enero al 31 de diciembre de 2024.
- Frecuencia: registros diarios.
- Cantidad de registros: 366.

Variables utilizadas:
- `time`: fecha del registro.
- `temperature_2m_mean (°C)`: temperatura media diaria.
- `temperature_2m_max (°C)`: temperatura máxima diaria.
- `temperature_2m_min (°C)`: temperatura mínima diaria.
- `precipitation_sum (mm)`: precipitación acumulada diaria.

Fuente: [Open-Meteo Historical Weather API](https://open-meteo.com/en/docs/historical-weather-api).

## Tecnologías utilizadas

- Python
- DuckDB
- Pandas
- SQL
- CSV

## Estructura del proyecto

```text
Analisis_Meteorologico_DuckDB/
│
├── data/
│   └── weather.csv
│
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Análisis realizados

Se implementaron consultas SQL utilizando DuckDB para obtener distintos indicadores meteorológicos:

1. **Temperatura promedio por mes:** cálculo de la temperatura media mensual.
2. **Temperaturas extremas:** identificación de la temperatura máxima y mínima registradas durante el período.
3. **Días cálidos:** conteo de los días en los que la temperatura máxima superó los 30 °C.
4. **Control de valores nulos:** identificación de registros con temperaturas faltantes.

Además, se creó una vista temporal llamada `clima_limpio`, que permite trabajar únicamente con registros que tienen valores completos en las tres variables de temperatura.

## Resultados obtenidos

- Temperatura promedio mensual más alta: febrero, con 25,34 °C.
- Temperatura promedio mensual más baja: julio, con 8,68 °C.
- Temperatura máxima del período: 36,1 °C.
- Temperatura mínima del período: -1,4 °C.
- Cantidad de días con temperaturas máximas superiores a 30 °C: 25.
- Registros analizados: 366.
- Valores nulos en las variables de temperatura: 0.
- Registros luego de la limpieza: 366.

Los resultados muestran que no fue necesario eliminar registros, ya que las variables de temperatura no presentaron valores nulos.

## Instalación y ejecución

### 1. Clonar el repositorio

```bash
git clone https://github.com/mcgrathmariana-blip/Analisis_Meteorologico_DuckDB.git
```

### 2. Ingresar a la carpeta del proyecto

```bash
cd Analisis_Meteorologico_DuckDB
```

### 3. Crear un entorno virtual

```bash
python -m venv venv
```

### 4. Activar el entorno virtual

En Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Instalar las dependencias

```bash
pip install -r requirements.txt
```

### 6. Ejecutar el análisis

```bash
python main.py
```

El programa ejecuta las consultas SQL sobre el archivo CSV y muestra los resultados en la terminal.

## Consideraciones técnicas

- DuckDB consulta directamente el archivo CSV mediante `read_csv_auto()`.
- Se utiliza `skip=3` para omitir las líneas iniciales de metadatos del archivo descargado.
- La vista `clima_limpio` es temporal y no genera archivos de bases de datos.
- El proyecto no requiere una base de datos tradicional ni archivos binarios adicionales.

