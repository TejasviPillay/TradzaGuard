import streamlit as st

st.title("About and Privacy")

st.subheader("What TradzaGuard does")
st.write(
    "It helps beginners spot warning signs and understand price risk. "
    "It does not recommend buying or selling anything."
)

st.subheader("Limits")
st.write(
    "- A low score or no warnings does not mean something is safe.\n"
    "- Message and link checks use simple rules and can be wrong.\n"
    "- Price swing ratings look only at recent prices.\n"
    "- Data can be missing, delayed or wrong."
)

st.subheader("Data sources")
st.write("CoinGecko, GoPlus, Google News and Yahoo Finance.")

st.subheader("Your privacy")
st.write(
    "- Never enter a seed phrase, private key, password or OTP.\n"
    "- The message and link checker code does not save what you paste.\n"
    "- What you type is processed on the server that hosts this app.\n"
    "- Coin and stock searches are used to request data from outside services."
)
