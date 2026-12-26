import streamlit as st

st.title("Wallet and Approval Safety")
st.write("This page never needs your seed phrase, private key or wallet connection.")

st.subheader("What is a token approval?")
st.write("It is permission for a contract to spend a token from your wallet.")

st.subheader("Why unlimited approvals are risky")
st.write("If that contract is malicious or hacked, it can take all of that token, even later.")

st.subheader("How to stay safer")
st.write(
    "- Approve only the amount you need.\n"
    "- Read the wallet pop-up before signing.\n"
    "- Review old approvals on a trusted block explorer.\n"
    "- Revoking is a separate transaction and may cost gas."
)
st.caption("Learning page only. It does not read your approvals.")
