import pandas as pd

def read_data():
    ruta = r"C:\ProgramData\Jenkins\.jenkins\workspace\trabajo_final\dataset_final.txt"
    print(f"Leyendo archivo: {ruta}")

    df = pd.read_csv(ruta, sep="|")
    print("Columnas detectadas:", df.columns.tolist())

    return df



