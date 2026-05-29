import sys
import os

sys.path.append(
    os.path.abspath(
        os.path.join(
            os.path.dirname(__file__),
            ".."
        )
    )
)

import streamlit as st
import pandas as pd
import plotly.express as px

from app.loader import (
    load_data
)

from app.analytics import (
    generate_analytics
)

from app.exporter import (
    export_excel,
    export_csv
)

st.set_page_config(
    page_title=
    "SalesInsight AI",
    layout="wide"
)

st.title(
    "📊 SalesInsight AI"
)

uploaded_file = st.file_uploader(

    "Upload Sales File",

    type=[
        "csv",
        "xlsx"
    ]
)

if uploaded_file:

    df = load_data(
        uploaded_file
    )

    analytics = (
        generate_analytics(
            df
        )
    )

    # =====================
    # KPI DASHBOARD
    # =====================

    st.subheader(
        "📈 Dashboard"
    )

    col1, col2, col3, col4 = (
        st.columns(4)
    )

    col1.metric(
        "Revenue",
        f"${analytics['Total Revenue']:,.2f}"
    )

    col2.metric(
        "Profit",
        f"${analytics['Total Profit']:,.2f}"
    )

    col3.metric(
        "Orders",
        analytics[
            "Total Orders"
        ]
    )

    col4.metric(
        "Avg Order",
        f"${analytics['Average Order Value']:,.2f}"
    )

    # =====================
    # DATA TABLE
    # =====================

    st.subheader(
        "📋 Sales Records"
    )

    st.dataframe(
        df,
        use_container_width=True
    )

    # =====================
    # REVENUE BY REGION
    # =====================

    region_df = (
        df.groupby(
            "Region",
            as_index=False
        )["Revenue"]
        .sum()
    )

    region_chart = px.bar(

        region_df,

        x="Region",

        y="Revenue",

        title=
        "Revenue by Region"
    )

    st.plotly_chart(
        region_chart,
        use_container_width=True
    )

    # =====================
    # TOP PRODUCTS
    # =====================

    product_df = (
        df.groupby(
            "Product",
            as_index=False
        )["Revenue"]
        .sum()
        .sort_values(
            "Revenue",
            ascending=False
        )
        .head(10)
    )

    product_chart = px.bar(

        product_df,

        x="Product",

        y="Revenue",

        title=
        "Top Products"
    )

    st.plotly_chart(
        product_chart,
        use_container_width=True
    )

    # =====================
    # PROFIT BY CATEGORY
    # =====================

    category_df = (
        df.groupby(
            "Category",
            as_index=False
        )["Profit"]
        .sum()
    )

    category_chart = px.pie(

        category_df,

        names="Category",

        values="Profit",

        title=
        "Profit by Category"
    )

    st.plotly_chart(
        category_chart,
        use_container_width=True
    )

    # =====================
    # EXPORTS
    # =====================

    os.makedirs(
        "outputs",
        exist_ok=True
    )

    excel_path = (
        "outputs/"
        "sales_report.xlsx"
    )

    csv_path = (
        "outputs/"
        "sales_report.csv"
    )

    export_excel(
        df,
        excel_path
    )

    export_csv(
        df,
        csv_path
    )

    with open(
        excel_path,
        "rb"
    ) as file:

        st.download_button(

            "⬇ Download Excel",

            file,

            file_name=
            "sales_report.xlsx"
        )

    with open(
        csv_path,
        "rb"
    ) as file:

        st.download_button(

            "⬇ Download CSV",

            file,

            file_name=
            "sales_report.csv"
        )