import os
import requests

DATA_URL = "https://d37ci6vzurychx.cloudfront.net/trip-data/yellow_tripdata_2023-01.parquet"
SAVE_PATH = "data/yellow_tripdata.parquet"

def download_data():
    if not os.path.exists("data"):
        os.makedirs("data")

    print("Downloading dataset...")
    response = requests.get(DATA_URL, stream=True)

    with open(SAVE_PATH, "wb") as f:
        for chunk in response.iter_content(chunk_size=1024):
            if chunk:
                f.write(chunk)

    print("Download complete!")

if __name__ == "__main__":
    download_data()