def transform_data(df, table_name):
    """
    Cleans data based on table name.
    """
    if table_name == 'data':
        columns_not_to_keep = ['duration_ms']
        df = df.dropna()
        df = df.drop(columns=columns_not_to_keep)

    elif table_name == 'data_by_artist':
        columns_not_to_keep = ['count', 'duration_ms']
        df = df.dropna()
        df = df.drop(columns=columns_not_to_keep)
        
    elif table_name == 'data_by_genres':
        columns_not_to_keep = ['duration_ms']
        df = df.dropna()
        df = df.drop(columns=columns_not_to_keep)

    elif table_name == 'data_by_year':
        columns_not_to_keep = ['duration_ms']
        df = df.dropna()
        df = df.drop(columns=columns_not_to_keep)

    elif table_name == 'data':
        columns_not_to_keep = ['duration_ms']
        df = df.dropna()
        df = df.drop(columns=columns_not_to_keep)

    return df
