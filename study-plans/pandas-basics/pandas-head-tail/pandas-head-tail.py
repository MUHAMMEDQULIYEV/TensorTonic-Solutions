import pandas as pd

def head_tail(data: dict, n: int) -> dict:
    """
    Returns head and tail as dictionaries mapping columns to value lists.
    """
    data_pd=pd.DataFrame(data)

    
    return {
    "head": data_pd.head(n).to_dict(orient="list"),
    "tail": data_pd.tail(n).to_dict(orient="list"),
}
