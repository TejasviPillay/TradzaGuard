import streamlit as st

GUIDE = {
    "I shared my seed phrase or private key": [
        "Treat the wallet as compromised.",
        "Using a safe device, create a new wallet with a new seed phrase.",
        "Move your remaining funds to it quickly.",
        "Never use the old wallet again.",
    ],
    "I opened a suspicious website": [
        "Close it. Don't enter any password, OTP or seed phrase.",
        "Don't open anything it downloaded. Run a security scan.",
        "If you entered a password, change it from the official site.",
        "If you connected a wallet, disconnect it and check token approvals.",
    ],
    "I signed a suspicious transaction": [
        "Check the transaction on that network's block explorer.",
        "Review and revoke token approvals you don't trust (this may cost a gas fee).",
        "Move remaining funds to a new wallet if you're unsure.",
    ],
    "I sent money to a scammer": [
        "In India, call 1930 immediately and tell your bank.",
        "File a complaint at cybercrime.gov.in.",
        "Contact the exchange or platform you used.",
        "Don't send any more money.",
    ],
}

st.title("Emergency Guide")
choice = st.selectbox("What happened?", list(GUIDE))

for number, step in enumerate(GUIDE[choice], start=1):
    st.write(f"{number}. {step}")

st.subheader("Save the evidence")
st.write("Keep transaction IDs, wallet addresses, links, screenshots and messages.")
st.error("Beware of recovery scams: don't pay anyone who promises to get your money back.")
st.caption("Recovery is not guaranteed. Outside India, contact your local cybercrime authority.")
