import streamlit as st

st.markdown(
    """
<div class="hero">
<small>🛡️ TRADZAGUARD</small>
<h1>Trade smarter. Stay protected.</h1>
<p>Check before you trust. Spot warning signs in coins, websites and messages.</p>
</div>
""",
    unsafe_allow_html=True,
)
st.page_link("pages/0_Coin_Scanner.py", label="**Start a safety check**", icon=":material/arrow_forward:")

CARDS = [
    ("🔍 Coin Scanner", "Check a coin's warning signs and price swings.", "pages/0_Coin_Scanner.py"),
    ("🔗 Link Checker", "Spot lookalike and suspicious links.", "pages/2_Link_Checker.py"),
    ("💬 Message Checker", "Find pressure tactics in a message.", "pages/1_Message_Checker.py"),
    ("🎓 Safety Academy", "Learn the basics in short lessons.", "pages/6_Safety_Academy.py"),
]
for number, (column, (title, text, file)) in enumerate(zip(st.columns(4), CARDS)):
    with column.container(border=True, key=f"card_{number}"):
        st.markdown(f"#### {title}")
        st.write(text)
        st.page_link(file, label="Open")

left, right = st.columns([2, 1])
with left.container(border=True, key="card_recent"):
    st.subheader("Recent scans")
    history = st.session_state.get("history", [])
    if history:
        st.dataframe(history[::-1][:5], hide_index=True)
        st.page_link("pages/12_Watchlist.py", label="View full history")
    else:
        st.write("No scans yet this visit. Your coin checks will appear here.")
with right.container(border=True, key="card_watch"):
    st.subheader("Watchlist")
    watchlist = st.session_state.get("watchlist", [])
    if watchlist:
        for item in watchlist:
            st.text(item)
    else:
        st.write("Nothing saved yet.")
    st.page_link("pages/12_Watchlist.py", label="Manage watchlist")

st.info("**Safety tip:** never share your seed phrase, private key or OTP with anyone.")

st.subheader("Shortcuts")
SHORTCUTS = [
    ("Scam Dictionary", "pages/3_Scam_Dictionary.py"),
    ("Wallet Safety", "pages/8_Wallet_Safety.py"),
    ("Compare Coins", "pages/9_Compare_Coins.py"),
    ("Emergency Guide", "pages/4_Emergency_Guide.py"),
]
for number, (column, (label, file)) in enumerate(zip(st.columns(4), SHORTCUTS)):
    with column.container(border=True, key=f"card_short_{number}"):
        st.page_link(file, label=label)

st.caption("A risk indicator, not financial advice. A low score does not mean a coin is safe.")
