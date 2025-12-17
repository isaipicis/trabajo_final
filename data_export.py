import os

def export_data(df):

    output_dir = r"C:\ProgramData\Jenkins\.jenkins\workspace\trabajo_final\data\output"
    os.makedirs(output_dir, exist_ok=True)

    output_path = os.path.join(output_dir, "reporte_prediccion.xlsx")
    df.to_excel(output_path, index=False)

    print(f"Archivo exportado en: {output_path}")



