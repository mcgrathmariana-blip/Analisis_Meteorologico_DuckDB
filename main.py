
import duckdb

# Ruta del archivo CSV
archivo = "data/weather.csv"

# Conectar con DuckDB
conexion = duckdb.connect()

# Consultar directamente el archivo CSV
resultado = conexion.execute(f"""
    SELECT *
    FROM read_csv_auto(
        '{archivo}',
        skip=3,
        header=true
    )
    LIMIT 10
""").df()

# Mostrar los primeros 10 registros
print("Primeros 10 registros meteorológicos:")
print(resultado)

# Cerrar conexión
conexion.close()
conexion = duckdb.connect()

# Consulta 1: temperatura promedio por mes
promedios = conexion.execute("""
    SELECT
        MONTH(time) AS mes,
        ROUND(AVG("temperature_2m_mean (°C)"), 2) AS temperatura_promedio
    FROM read_csv_auto(
        'data/weather.csv',
        skip=3,
        header=true
    )
    WHERE "temperature_2m_mean (°C)" IS NOT NULL
    GROUP BY MONTH(time)
    ORDER BY mes
""").df()

print("\nTemperatura promedio por mes:")
print(promedios)

# Consulta 2: temperaturas máximas y mínimas del año
extremos = conexion.execute("""
    SELECT
        MAX("temperature_2m_max (°C)") AS temperatura_maxima,
        MIN("temperature_2m_min (°C)") AS temperatura_minima
    FROM read_csv_auto(
        'data/weather.csv',
        skip=3,
        header=true
    )
""").df()

print("\nTemperaturas extremas del año:")
print(extremos)

# Consulta 3: cantidad de días con temperaturas superiores a 30 °C
dias_calidos = conexion.execute("""
    SELECT
        COUNT(*) AS cantidad_dias_calidos
    FROM read_csv_auto(
        'data/weather.csv',
        skip=3,
        header=true
    )
    WHERE "temperature_2m_max (°C)" > 30
""").df()

print("\nCantidad de días con temperaturas superiores a 30 °C:")
print(dias_calidos)

# Consulta 4: identificar valores nulos en temperaturas
nulos = conexion.execute("""
    SELECT
        COUNT(*) AS total_registros,
        COUNT(*) FILTER (
            WHERE "temperature_2m_mean (°C)" IS NULL
        ) AS temperaturas_medias_nulas,
        COUNT(*) FILTER (
            WHERE "temperature_2m_max (°C)" IS NULL
        ) AS temperaturas_maximas_nulas,
        COUNT(*) FILTER (
            WHERE "temperature_2m_min (°C)" IS NULL
        ) AS temperaturas_minimas_nulas
    FROM read_csv_auto(
        'data/weather.csv',
        skip=3,
        header=true
    )
""").df()

print("\nControl de valores nulos:")
print(nulos)

# Crear una vista temporal con registros meteorológicos completos
conexion.execute("""
    CREATE OR REPLACE TEMP VIEW clima_limpio AS
    SELECT *
    FROM read_csv_auto(
        'data/weather.csv',
        skip=3,
        header=true
    )
    WHERE "temperature_2m_mean (°C)" IS NOT NULL
      AND "temperature_2m_max (°C)" IS NOT NULL
      AND "temperature_2m_min (°C)" IS NOT NULL
""")

# Consultar la cantidad de registros limpios
registros_limpios = conexion.execute("""
    SELECT COUNT(*) AS total_registros_limpios
    FROM clima_limpio
""").df()

print("\nCantidad de registros después de la limpieza:")
print(registros_limpios)

conexion.close()

