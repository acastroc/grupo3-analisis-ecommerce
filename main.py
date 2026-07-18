import pandas as pd

def cargar_datos(ruta_archivo):
    """
    Lee el dataset de e-shop clothing 2008.
    Argumentos: ruta_archivo (str)
    Retorna: DataFrame de pandas
    """
    try:
        # Nota: Ajustar el separador (sep) según el formato real del archivo (pueden ser espacios o comas)
        df = pd.read_csv(ruta_archivo, sep=';')
        print("Datos cargados exitosamente.")
        return df
    except Exception as e:
        print(f"Error al cargar el archivo: {e}")
        return None

def validate_page_flow(df):
    """
    Verifica que el número de página esté estrictamente entre 1 y 5.
    Retorna los registros que violan esta regla para auditoría.
    """
    # Según la descripción, las páginas van de 1 a 5 [cite: 1, 4]
    invalid_pages = df[(df['page'] < 1) | (df['page'] > 5)]
    if invalid_pages.empty:
        return "QA Pass: Todas las páginas están en el rango 1-5."
    return f"QA Fail: Se encontraron {len(invalid_pages)} registros fuera de rango."

def check_location_distribution(df):
    """
    Valida que la ubicación de la foto (LOCATION) sea un valor entero del 1 al 6.
    Asegura que no existan nulos en esta métrica crítica.
    """
    # La pantalla se divide en seis partes (1-6)
    valid_locations = [1, 2, 3, 4, 5, 6]
    issues = df[~df['location'].isin(valid_locations)]
    return {
    "is_valid": issues.empty,
    "null_count": df['location'].isnull().sum(),
    "invalid_entries": len(issues)
    }

def verify_model_photography(df):
    """
    Comprueba que la variable de fotografía solo contenga las categorías
    1 (en face) o 2 (profile).
    """
    # Variable con dos categorías específicas
    counts = df['model photography'].value_counts().to_dict()
    # Verificación de claves permitidas (1 y 2)
    isValid = all(k in [1, 2] for k in counts.keys())
    return f"Consistencia de fotografía: {'Correcta' if isValid else 'Error en categorías'}"

df = cargar_datos('./e-shop clothing 2008.csv')
print(validate_page_flow(df))
print(check_location_distribution(df))
print(verify_model_photography(df))