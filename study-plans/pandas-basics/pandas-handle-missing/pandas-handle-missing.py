import pandas as pd

def handle_missing(data: dict, fill_value: float) -> dict:
    """
    Returns null_counts as a dictionary of integers and cleaned_data as a dictionary of lists.
    """
    df = pd.DataFrame(data)
    null_counts = df.isnull().sum().to_dict()   # count before filling
    cleaned = df.fillna(fill_value)

    return {
        "null_counts": null_counts,
        "cleaned_data": cleaned.to_dict(orient="list"),
    }