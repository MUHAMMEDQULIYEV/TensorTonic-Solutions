import pandas as pd

def data_types_overview(data: dict) -> dict:
    """
    Returns a dictionary with dtypes, type_counts, and num_columns.
    """
    data_frame = pd.DataFrame(data)
    dtypes = data_frame.dtypes.astype(str)
    return {
        "dtypes": dtypes.to_dict(),
        "type_counts": dtypes.value_counts().to_dict(),
        "num_columns": data_frame.shape[1]
    }