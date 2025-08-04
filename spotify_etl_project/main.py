from etl.extract import extract_data
from etl.transform import transform_data
from etl.load import load_data_from_csv
import os
from config import DATA_PATH

def run_etl():
    for file in os.listdir(DATA_PATH):
        if file.endswith('.csv'):
            table_name = os.path.splitext(file)[0].lower()
            df = extract_data(file)
            df = transform_data(df, table_name)
            load_data_from_csv(df, table_name)


if __name__ == "__main__":
    run_etl()
    