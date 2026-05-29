import pandas as pd


def load_data(uploaded_file):

    file_name = (
        uploaded_file.name
        .lower()
    )

    if file_name.endswith(
        ".csv"
    ):

        return pd.read_csv(
            uploaded_file
        )

    if file_name.endswith(
        ".xlsx"
    ):

        return pd.read_excel(
            uploaded_file
        )

    raise ValueError(
        "Unsupported file format"
    )