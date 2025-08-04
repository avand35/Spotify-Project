import pandas as pd
from config import DATA_PATH

def extract_data(table_name):
    df = pd.read_csv(DATA_PATH +'/'+ table_name)
    return df