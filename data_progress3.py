import pandas as pd

# Leer archivo CSV
df = pd.read_csv("pipol_dataset (1).csv")

# Mostrar primeras filas
print("=== DATASET ===")
print(df.head())

# Mostrar columnas
print("\n=== COLUMNAS DEL DATASET ===")
print(df.columns)

# Agrupar por país y ciudad
grupo_pais_ciudad = df.groupby(["country", "city"])

print("\n=== AGRUPACIÓN POR PAÍS Y CIUDAD ===")

# Mostrar grupo específico
try:
    print(grupo_pais_ciudad.get_group(("Mexico", "Mexico City")))
except:
    print("No existe el grupo solicitado")

# Cantidad de personas por país
print("\n=== CANTIDAD DE PERSONAS POR PAÍS ===")

cantidad = df.groupby("country")["name"].count()

print(cantidad)

# Usando agg()
print("\n=== USANDO AGG() ===")

cantidad_agg = df.groupby("country").agg({
    "name": "count"
})

print(cantidad_agg)