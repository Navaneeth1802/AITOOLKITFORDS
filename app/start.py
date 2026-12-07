import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="TEST",
    layout="wide"
)
st.title('App')
st.header("TEST")
st.subheader("SUbhead")
csv=st.file_uploader(label="CSV",type="csv")
if csv is not None:
    #missing_values&dtypes
    df=pd.read_csv(csv)
    col_names=pd.Series(df.columns.tolist())
    data_dtypes=pd.Series(df.dtypes.to_numpy())
    missing_values=df.isna().sum().to_numpy()
    unique=df.nunique(dropna=True).to_numpy()
    df2=pd.DataFrame({'colname':col_names,'dtype':data_dtypes,'missing_values':missing_values,'unique_values':unique})
    #dtype profiling
    data_profiling={
        "numerical":   df.select_dtypes(include="number").columns.tolist(),
        "categorical": df.select_dtypes(
                           exclude=["number", "bool", "datetime", "datetimetz", "timedelta"]
                       ).columns.tolist(),
        "datetime":    df.select_dtypes(include=["datetime", "datetimetz"]).columns.tolist(),
        "boolean":     df.select_dtypes(include="bool").columns.tolist(),
    }
    summary={}
    for cat,coluns in data_profiling.items():
        summary[cat]=len(coluns)
    st.table(summary)


else:
    st.write("Inserted CSV is empty")
