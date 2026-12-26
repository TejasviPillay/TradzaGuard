import requests
import streamlit as st

from agent import check_coin

st.set_page_config(page_title="TradzaGuard", page_icon="🛡️")


@st.cache_data(ttl=600, show_spinner="Checking...")
def cached_check(query, named_founders):
    return check_coin(query, named_founders)


st.title("🛡️ TradzaGuard")
st.caption("Check the risk of a coin before you buy it")

with st.form("check"):
    query = st.text_input("Coin name or symbol", max_chars=50)
    team = st.selectbox("Does the project name its founders?", ["Not sure", "Yes", "No"])
    submitted = st.form_submit_button("Check risk")

if submitted and query.strip():
    founders = {"Not sure": None, "Yes": True, "No": False}[team]
    try:
        result = cached_check(query.strip(), founders)
    except requests.RequestException:
        st.error("Could not get data. Wait a minute and try again.")
        st.stop()

    if result is None:
        st.warning("Coin not found. Check the spelling.")
        st.stop()

    market, risk, news = result["market"], result["risk"], result["news"]
    st.subheader(f"{market['name']} ({market['symbol']})")

    show = {"LOW": st.success, "MEDIUM": st.warning, "HIGH": st.error}[risk["band"]]
    if risk["band"] == "LOW" and risk["unknown"]:
        show = st.info  # no green box when checks are missing
    show(f"Scam warning score: {risk['score']} / 100 ({risk['band']})")
    st.caption("The scam score checks warning signs only. Price swings are rated separately below.")
    st.progress(risk["score"] / 100)

    swings = result["price_risk"]
    if swings is None:
        st.info("Price swing risk: unknown (not enough price data)")
    else:
        box = {"LOW": st.info, "MEDIUM": st.warning, "HIGH": st.error}[swings["level"]]
        box(f"Price swing risk (last 30 days): {swings['level']}")
        st.write(f"Typical daily move: about {swings['daily_swing']}%")
        st.write(f"Biggest fall from a peak: {swings['worst_fall']}%")
    st.markdown("**Think before you invest:** you can lose money even if both ratings are low.")

    st.markdown("**Warning signs found**")
    for reason in risk["reasons"] or ["None found in the checks that had data"]:
        st.write("•", reason)

    if risk["unknown"]:
        st.info("Score is incomplete. Could not check: " + ", ".join(risk["unknown"]))

    price = market["price"]
    st.write("Price (USD):", price if price is not None else "unknown")
    top10 = result["top10"]
    st.write("Top wallet share:", f"{top10}%" if top10 is not None else "unknown")

    st.write("News mood (not added to score):", news["mood"] or "unknown")
    for headline in news["headlines"][:5]:
        st.text("- " + headline)

st.divider()
st.caption(
    "A risk indicator, not financial advice. A low score does not mean a coin is safe. "
    "Data: CoinGecko, GoPlus, Google News. Mood: VADER."
)

st.subheader("More safety tools")
for file, label in [
    ("1_Message_Checker", "Message Checker"),
    ("2_Link_Checker", "Link Checker"),
    ("3_Scam_Dictionary", "Scam Dictionary"),
    ("4_Emergency_Guide", "Emergency Guide"),
    ("5_Quiz", "Quiz"),
    ("6_Safety_Academy", "Safety Academy"),
    ("7_Social_Checker", "Social Checker"),
    ("8_Wallet_Safety", "Wallet Safety"),
    ("9_Compare_Coins", "Compare Coins"),
]:
    st.page_link(f"pages/{file}.py", label=label, icon="🛡️")
