import pandas as pd
import os

# Ruta relativa al script actual
csv_filename = "WELFake_Dataset.csv"
csv_path = os.path.join(os.path.dirname(__file__), csv_filename)
# Leer el CSV con manejo especial para saltos de línea dentro de campos
print("Leyendo archivo CSV...")
df = pd.read_csv(csv_path, on_bad_lines='skip', engine='python')

print(f"Shape del dataset: {df.shape}")
print(f"Columnas: {df.columns.tolist()}")
print(f"\nPrimeras filas:")
print(df.head(2))

# Guardar el dataset limpio
clean_filename = "WELFake_Dataset_clean.csv"
clean_path = os.path.join(os.path.dirname(__file__), clean_filename)
df.to_csv(clean_path, index=False)
print(f"\nArchivo limpio guardado en: {clean_path}")
print(f"Nuevo tamaño: {os.path.getsize(clean_path) / (1024*1024):.2f} MB")
