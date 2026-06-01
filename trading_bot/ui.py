import streamlit as st
from bot.logging_config import setup_logging
from bot.orders import execute_order

# Initialize persistent standard logging streams
setup_logging()

API_KEY = "BINANCE_API_KEY"
SECRET_KEY = "BINANCE_SECRET_KEY"

st.set_page_config(page_title="Binance Trading Dashboard", page_icon="⚡", layout="centered")

st.title("⚡ Binance Futures Testnet Engine")
st.write("Execute live mock trades across USDT-Margined contracts via a lightweight interface.")

st.sidebar.markdown("### Client Status")
st.sidebar.success("Testnet API Configuration Loaded")

with st.form("order_form"):
    st.subheader("New Order Panel")
    symbol = st.text_input("Asset Symbol", value="BTCUSDT").upper().strip()
    side = st.selectbox("Action Side", ["BUY", "SELL"])
    order_type = st.selectbox("Execution Type", ["MARKET", "LIMIT"])
    quantity = st.number_input("Target Quantity", min_value=0.0, step=0.001, format="%.3f")
    
    price = None
    if order_type == "LIMIT":
        price = st.number_input("Limit Price Target", min_value=0.0, step=0.1, format="%.2f")

    # Corrected function name below
    submit_button = st.form_submit_button("Transmit Order to Testnet")

if submit_button:
    if quantity <= 0:
        st.error("Validation Error: Quantity must exceed 0.")
    elif order_type == "LIMIT" and (price is None or price <= 0):
        st.error("Validation Error: Limit execution types require valid price targets.")
    else:
        with st.spinner("Broadcasting payload to Binance Testnet..."):
            try:
                response = execute_order(
                    api_key=API_KEY,
                    secret_key=SECRET_KEY,
                    symbol=symbol,
                    side=side,
                    order_type=order_type,
                    quantity=quantity,
                    price=price if order_type == "LIMIT" else None
                )
                st.success("🎉 Order Fulfilled Successfully!")
                st.json({
                    "orderId": response.get("orderId"),
                    "status": response.get("status"),
                    "executedQty": response.get("executedQty"),
                    "avgPrice": response.get("avgPrice", "0.00")
                })
            except Exception as e:
                st.error(f"Transaction Failed: {str(e)}")