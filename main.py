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

def calculate_conversion_rate(df):
    if df is None: return None
    
    sale_clicks = len(df[df['page 1 (main category)'] == 4])
    regular_clicks = len(df[df['page 1 (main category)'] != 4])
    
    ratio = sale_clicks / regular_clicks if regular_clicks > 0 else 0
    
    return {
        'Clics en Sale (Cat 4)': sale_clicks,
        'Clics Temporada Regular': regular_clicks,
        'Ratio (Sale / Regular)': round(ratio, 4)
    }

def analyze_price_elasticity(df):
    if df is None: return None
    
    expensive_clicks = len(df[df['price 2'] == 1])
    average_cheaper_clicks = len(df[df['price 2'] == 2])
    
    return {
        'Clics en productos más caros (Price 2=1)': expensive_clicks,
        'Clics en promedio/baratos (Price 2=2)': average_cheaper_clicks
    }

def identify_session_depth(df):
    if df is None: return None
    
    session_depth = df.groupby('session ID')['order'].max().sort_values(ascending=False)
    
    return session_depth.reset_index().rename(columns={'order': 'Total Clicks'}).head(10)

def color_popularity_by_category(df):
    if df is None: return None
    
    cat_map = {1: 'trousers', 2: 'skirts', 3: 'blouses'}
    color_map = {
        1: 'beige', 2: 'black', 3: 'blue', 4: 'brown', 5: 'burgundy', 
        6: 'gray', 7: 'green', 8: 'navy blue', 9: 'of many colors', 
        10: 'olive', 11: 'pink', 12: 'red', 13: 'violet', 14: 'white'
    }
    
    df_filtered = df[df['page 1 (main category)'].isin([1, 2, 3])]
    
    popular_colors = df_filtered.groupby('page 1 (main category)')['colour'].apply(
        lambda x: x.mode()[0]
    ).reset_index()
    
    popular_colors['Category'] = popular_colors['page 1 (main category)'].map(cat_map)
    popular_colors['Most_Popular_Color'] = popular_colors['colour'].map(color_map)
    
    return popular_colors[['Category', 'Most_Popular_Color']]