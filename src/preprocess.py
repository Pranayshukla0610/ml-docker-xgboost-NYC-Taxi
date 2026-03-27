import pandas as pd
import numpy as np

def load_data(path):
    df = pd.read_parquet(path)
    return df


def preprocess(df):
    print("Initial Shape:", df.shape)

    # Drop missing
    df = df.dropna()

    # Feature Engineering
    df['trip_duration'] = (
        (df['tpep_dropoff_datetime'] - df['tpep_pickup_datetime'])
        .dt.total_seconds() / 60
    )

    # Filter unrealistic values
    df = df[(df['trip_duration'] > 1) & (df['trip_duration'] < 120)]

    # Select useful features
    df = df[['trip_distance', 'trip_duration', 'fare_amount', 'passenger_count']]

    print("Processed Shape:", df.shape)

    return df


def split_data(df):
    from sklearn.model_selection import train_test_split

    X = df.drop("fare_amount", axis=1)
    y = df["fare_amount"]

    return train_test_split(X, y, test_size=0.2, random_state=42)