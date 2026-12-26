import streamlit as st

LESSONS = {
    "Wallets": "A wallet holds the keys that control your crypto. Keep its recovery phrase private and offline.",
    "Networks": "Coins live on networks such as Ethereum or BNB Smart Chain. Check the network before sending.",
    "Tokens": "Anyone can create a token and copy a famous name. Check the contract address.",
    "Exchanges": "An exchange lets you buy and sell. Use the official app and turn on two-step verification.",
    "Gas fees": "A fee paid to the network for a transaction. It can be charged even if the transaction fails.",
    "Approvals": "An approval lets a contract spend your tokens. Avoid unlimited approvals you don't need.",
    "Phishing": "Fake sites and messages try to steal your secrets. Type official addresses yourself.",
    "Rug pulls": "Creators abandon a project with investors' money. Be careful with unknown teams.",
}

CHECKLIST = [
    "I checked the website address",
    "I checked the contract address and network",
    "Nobody is rushing or promising me profit",
    "I have not shared any seed phrase, password or OTP",
    "I understand what I'm approving or signing",
    "I can afford to lose this money",
]

st.title("Safety Academy")
for title, text in LESSONS.items():
    with st.expander(title):
        st.write(text)

st.subheader("Before you buy, connect or sign")
done = sum([st.checkbox(item) for item in CHECKLIST])
st.progress(done / len(CHECKLIST))
st.caption(f"{done} of {len(CHECKLIST)} checked. A full list does not guarantee safety.")
