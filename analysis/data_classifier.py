import pandas as pd



def column_table(df: pd.DataFrame) -> pd.DataFrame:
    return pd.DataFrame({
        "colname": df.columns,
        "dtype": df.dtypes.astype(str).values,
        "missing_values": df.isna().sum().values,
        "unique_values": df.nunique(dropna=True).values,
    })


def classify_columns(df: pd.DataFrame) -> dict:
    return {
        "numerical":   df.select_dtypes(include="number").columns.tolist(),
        "categorical": df.select_dtypes(
                           exclude=["number", "bool", "datetime", "datetimetz", "timedelta"]
                       ).columns.tolist(),
        "datetime":    df.select_dtypes(include=["datetime", "datetimetz"]).columns.tolist(),
        "boolean":     df.select_dtypes(include="bool").columns.tolist(),
    }


def summarize(df: pd.DataFrame) -> pd.DataFrame:
    groups = classify_columns(df)
    return pd.DataFrame({
        "category": list(groups),
        "count": [len(cols) for cols in groups.values()],
        "columns": [", ".join(cols) for cols in groups.values()],
    })