import pandas as pd
from pandas.errors import EmptyDataError, ParserError


class DataLoaderError(Exception):
    """Raised when a file can't be properly loaded and read."""


def load_data(source, **read_kwargs) -> pd.DataFrame:
    df = None
    for encoding in ("utf-8-sig", "latin-1"):
        try:
            if hasattr(source, "seek"):
                source.seek(0)
            df = pd.read_csv(source, encoding=encoding, **read_kwargs)
            break
        except UnicodeDecodeError:
            continue
        except EmptyDataError:
            raise DataLoaderError("file is empty") from None
        except ParserError as e:
            raise DataLoaderError(f"could not parse CSV: {e}") from None

    if df is None:
        raise DataLoaderError("could not load data with a supported encoding")
    if df.shape[1] == 0 or df.empty:
        raise DataLoaderError("this csv has no rows or columns")

    df.columns = df.columns.astype(str).str.strip()
    return df