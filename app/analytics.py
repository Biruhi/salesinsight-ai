import pandas as pd


def generate_analytics(df):

    total_revenue = (
        df["Revenue"]
        .sum()
    )

    total_profit = (
        df["Profit"]
        .sum()
    )

    total_orders = len(df)

    average_order_value = (
        total_revenue
        / total_orders
        if total_orders > 0
        else 0
    )

    return {

        "Total Revenue":
        round(
            total_revenue,
            2
        ),

        "Total Profit":
        round(
            total_profit,
            2
        ),

        "Total Orders":
        total_orders,

        "Average Order Value":
        round(
            average_order_value,
            2
        )
    }