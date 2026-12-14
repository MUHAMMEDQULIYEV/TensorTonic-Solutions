import pandas as pd

def select_column(data: dict, column: str) -> dict:
    """
    Returns a dictionary with values as a list and length as an integer.
    """
    dataframe=pd.DataFrame(data)
    return {"values":data[column],"length":int(dataframe[column].count())}
