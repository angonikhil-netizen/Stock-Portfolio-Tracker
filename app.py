import streamlit as st
import pandas as pd
import os


STOCK_PRICES = {
    "AAPL": 180.00,
    "TSLA": 250.00,
    "GOOGL": 150.00,
    "AMZN": 175.00,
    "MSFT": 400.00
}
DATA_FILE = 'portfolio.csv'


def save_to_csv(symbol, quantity):
    file_exists = os.path.isfile(DATA_FILE)
    df = pd.DataFrame([{'Symbol': symbol, 'Quantity': quantity}])
    df.to_csv(DATA_FILE, mode='a', index=False, header=not file_exists)

def load_portfolio():
    if os.path.exists(DATA_FILE):
        df = pd.read_csv(DATA_FILE)
        # Calculate values
        df['Price'] = df['Symbol'].map(STOCK_PRICES)
        df['Total Value'] = df['Price'] * df['Quantity']
        return df
    return pd.DataFrame(columns=['Symbol', 'Quantity', 'Price', 'Total Value'])


st.set_page_config(page_title="Stock Portfolio Tracker")
st.title("📈 Stock Portfolio Tracker")

# Sidebar for adding stocks 
st.sidebar.header("Add to Portfolio")
with st.sidebar.form(key='add_stock_form', clear_on_submit=True):
    symbol = st.selectbox("Select Stock Symbol", options=list(STOCK_PRICES.keys()))
    quantity = st.number_input("Quantity", min_value=1, step=1)
    submit_button = st.form_submit_button(label='Add Stock')

if submit_button:
    save_to_csv(symbol, quantity)
    st.sidebar.success(f"Added {quantity} shares of {symbol}")
    st.rerun()


portfolio_df = load_portfolio()

if not portfolio_df.empty:
    # Display Total Portfolio Value
    total_value = portfolio_df['Total Value'].sum()
    st.metric(label="Total Portfolio Value", value=f"${total_value:,.2f}")

    # Display Table 
    st.subheader("Your Holdings")
    st.dataframe(portfolio_df, use_container_width=True)

    # Clear Portfolio Button
    if st.button("🗑️ Clear Portfolio"):
        if os.path.exists(DATA_FILE):
            os.remove(DATA_FILE)
        st.rerun()
else:
    st.info("Your portfolio is currently empty. Add stocks using the sidebar!")

# Display available market prices
with st.expander("View Market Prices"):
    st.write(STOCK_PRICES)