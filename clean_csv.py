import pandas as pd
import os

# Ruta del archivo
csv_path = r'c:\Users\grepi\Desktop\Proyectos Clase\AprendizajeAutomatico\DatasetFakeNews\WELFake_Dataset.csv'

# Leer el CSV con manejo especial para saltos de línea dentro de campos
print("Leyendo archivo CSV...")
df = pd.read_csv(csv_path, on_bad_lines='skip', engine='python')

print(f"Shape del dataset: {df.shape}")
print(f"Columnas: {df.columns.tolist()}")
print(f"\nPrimeras filas:")
print(df.head(2))

# Guardar el dataset limpio
clean_path = r'c:\Users\grepi\Desktop\Proyectos Clase\AprendizajeAutomatico\DatasetFakeNews\WELFake_Dataset_clean.csv'
df.to_csv(clean_path, index=False)
print(f"\nArchivo limpio guardado en: {clean_path}")
print(f"Nuevo tamaño: {os.path.getsize(clean_path) / (1024*1024):.2f} MB")
