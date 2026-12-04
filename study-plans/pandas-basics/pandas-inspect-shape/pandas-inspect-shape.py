import pandas as pd

def inspect_dataframe(data: dict) -> dict:
    """
    Returns rows, cols, columns, dtypes, and total_values in a dictionary.
    """
    df=pd.DataFrame(data)
    datatype={col:str(dtype)for col,dtype in df.dtypes.items()}
    return  {"rows":df.shape[0],"cols":df.shape[1],"columns":list(df.columns),"dtypes":datatype,"total_values":df.shape[0]*df.shape[1]}
