import pandas as pd

def transform_data(df):

    df["Attrition"] = df["Attrition"].map({"Yes": 1, "No": 0})

    cols_drop = [
        "EmployeeCount",
        "Over18",
        "StandardHours",
        "EmployeeNumber"
    ]
    df = df.drop(columns=cols_drop, errors="ignore")

    cat_cols = df.select_dtypes(include="object").columns
    cat_cols = cat_cols.drop("Attrition", errors="ignore")

    df = pd.get_dummies(df, columns=cat_cols, drop_first=True)

    X = df.drop("Attrition", axis=1)
    y = df["Attrition"]

    return X, y


