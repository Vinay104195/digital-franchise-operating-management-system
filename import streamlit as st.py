import streamlit as st
import pandas as pd
import os
import plotly.express as px

# ---------------------------------------------------
# PAGE CONFIGURATION
# ---------------------------------------------------

st.set_page_config(
    page_title="Automated Investment Portfolio",
    page_icon="📈",
    layout="wide"
)

# ---------------------------------------------------
# FILE SETTINGS
# ---------------------------------------------------

FILE_NAME = "portfolio.csv"

# ---------------------------------------------------
# CREATE FILE IF IT DOES NOT EXIST
# ---------------------------------------------------

if not os.path.exists(FILE_NAME):
    df = pd.DataFrame(columns=[
        "Asset",
        "Type",
        "Quantity",
        "Buy Price",
        "Current Price"
    ])
    df.to_csv(FILE_NAME, index=False)

# ---------------------------------------------------
# LOAD DATA
# ---------------------------------------------------

df = pd.read_csv(FILE_NAME)

# ---------------------------------------------------
# SIDEBAR
# ---------------------------------------------------

st.sidebar.title("📊 Portfolio Manager")

menu = st.sidebar.radio(
    "Select Option",
    [
        "Dashboard",
        "Add Investment",
        "Portfolio",
        "Remove Investment"
    ]
)

# ===================================================
# DASHBOARD
# ===================================================

if menu == "Dashboard":

    st.title("📈 Automated Investment Portfolio")
    st.write("Track and analyze your investments automatically.")

    if len(df) == 0:
        st.info("No investments added yet.")
    else:

        # Calculate values
        df["Invested Amount"] = df["Quantity"] * df["Buy Price"]
        df["Current Value"] = df["Quantity"] * df["Current Price"]
        df["Profit/Loss"] = df["Current Value"] - df["Invested Amount"]

        total_invested = df["Invested Amount"].sum()
        total_value = df["Current Value"].sum()
        total_profit = df["Profit/Loss"].sum()

        if total_invested > 0:
            return_percent = (total_profit / total_invested) * 100
        else:
            return_percent = 0

        # ---------------------------------------------------
        # TOP METRICS
        # ---------------------------------------------------

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "💰 Total Invested",
            f"₹{total_invested:,.2f}"
        )

        col2.metric(
            "📊 Current Value",
            f"₹{total_value:,.2f}"
        )

        col3.metric(
            "📈 Profit / Loss",
            f"₹{total_profit:,.2f}"
        )

        col4.metric(
            "📌 Return",
            f"{return_percent:.2f}%"
        )

        st.divider()

        # ---------------------------------------------------
        # PORTFOLIO TABLE
        # ---------------------------------------------------

        st.subheader("Investment Summary")

        display_df = df[
            [
                "Asset",
                "Type",
                "Quantity",
                "Buy Price",
                "Current Price",
                "Invested Amount",
                "Current Value",
                "Profit/Loss"
            ]
        ]

        st.dataframe(
            display_df,
            use_container_width=True
        )

        # ---------------------------------------------------
        # PORTFOLIO ALLOCATION
        # ---------------------------------------------------

        st.subheader("🥧 Portfolio Allocation")

        allocation = df.groupby("Type")["Current Value"].sum().reset_index()

        fig = px.pie(
            allocation,
            names="Type",
            values="Current Value",
            title="Investment Allocation"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        # ---------------------------------------------------
        # PROFIT / LOSS CHART
        # ---------------------------------------------------

        st.subheader("📊 Profit / Loss by Investment")

        profit_chart = px.bar(
            df,
            x="Asset",
            y="Profit/Loss",
            title="Profit / Loss"
        )

        st.plotly_chart(
            profit_chart,
            use_container_width=True
        )

# ===================================================
# ADD INVESTMENT
# ===================================================

elif menu == "Add Investment":

    st.title("➕ Add Investment")

    with st.form("investment_form"):

        asset = st.text_input(
            "Asset Name",
            placeholder="Example: Reliance"
        )

        investment_type = st.selectbox(
            "Investment Type",
            [
                "Stock",
                "Mutual Fund",
                "ETF",
                "Gold",
                "Crypto",
                "FD",
                "Other"
            ]
        )

        quantity = st.number_input(
            "Quantity",
            min_value=0.01,
            value=1.0,
            step=0.01
        )

        buy_price = st.number_input(
            "Buy Price",
            min_value=0.0,
            value=100.0,
            step=1.0
        )

        current_price = st.number_input(
            "Current Price",
            min_value=0.0,
            value=100.0,
            step=1.0
        )

        submit = st.form_submit_button(
            "Add Investment"
        )

        if submit:

            if asset.strip() == "":
                st.error("Please enter an asset name.")

            else:

                new_data = pd.DataFrame({
                    "Asset": [asset],
                    "Type": [investment_type],
                    "Quantity": [quantity],
                    "Buy Price": [buy_price],
                    "Current Price": [current_price]
                })

                df = pd.concat(
                    [df, new_data],
                    ignore_index=True
                )

                df.to_csv(
                    FILE_NAME,
                    index=False
                )

                st.success(
                    f"{asset} added successfully!"
                )

# ===================================================
# PORTFOLIO
# ===================================================

elif menu == "Portfolio":

    st.title("💼 My Investment Portfolio")

    if len(df) == 0:

        st.info("Your portfolio is empty.")

    else:

        df["Invested Amount"] = (
            df["Quantity"] * df["Buy Price"]
        )

        df["Current Value"] = (
            df["Quantity"] * df["Current Price"]
        )

        df["Profit/Loss"] = (
            df["Current Value"] -
            df["Invested Amount"]
        )

        df["Return %"] = (
            df["Profit/Loss"] /
            df["Invested Amount"] * 100
        )

        st.dataframe(
            df,
            use_container_width=True
        )

        # Download portfolio

        csv = df.to_csv(index=False)

        st.download_button(
            "⬇️ Download Portfolio",
            csv,
            "investment_portfolio.csv",
            "text/csv"
        )

# ===================================================
# REMOVE INVESTMENT
# ===================================================

elif menu == "Remove Investment":

    st.title("🗑️ Remove Investment")

    if len(df) == 0:

        st.info("No investments available.")

    else:

        selected_asset = st.selectbox(
            "Select Investment",
            df["Asset"].tolist()
        )

        if st.button("Remove Investment"):

            df = df[
                df["Asset"] != selected_asset
            ]

            df.to_csv(
                FILE_NAME,
                index=False
            )

            st.success(
                f"{selected_asset} removed successfully!"
            )

            st.rerun()

# ---------------------------------------------------
# FOOTER
# ---------------------------------------------------

st.sidebar.divider()

st.sidebar.caption(
    "Automated Investment Portfolio v1.0"
)
