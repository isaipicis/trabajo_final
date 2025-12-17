from data_read import read_data
from data_transform import transform_data
from model_predict import train_and_predict
from data_export import export_data

def main():
    print("INICIANDO PIPELINE ETL + ML")

    df = read_data()
    X, y = transform_data(df)
    resultados = train_and_predict(X, y)
    export_data(resultados)

    print("PIPELINE FINALIZADO CORRECTAMENTE")

if __name__ == "__main__":
    main()



