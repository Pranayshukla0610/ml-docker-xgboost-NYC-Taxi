from src.data_loader import download_data
from src.preprocess import load_data, preprocess, split_data
from src.train import train_model
from src.evaluate import evaluate

def run_pipeline():
    download_data()

    df = load_data("data/yellow_tripdata.parquet")
    df = preprocess(df)

    X_train, X_test, y_train, y_test = split_data(df)

    model = train_model(X_train, y_train)

    evaluate(model, X_test, y_test)


if __name__ == "__main__":
    run_pipeline()