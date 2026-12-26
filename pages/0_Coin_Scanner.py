from datetime import datetime, timedelta, timezone

import requests
import streamlit as st

from agent import check_coin

TOTAL_CHECKS = 6
STATUS = {"LOW": "Lower observed risk", "MEDIUM": "Caution", "HIGH": "High observed risk"}


@st.cache_data(ttl=600, show_spinner="Checking...")
def cached_check(query, named_founders):
    result = check_coin(query, named_founders)
    if result is not None:
        ist = timezone(timedelta(hours=5, minutes=30))
        result["checked_at"] = datetime.now(ist).strftime("%d-%m-%Y %H:%M IST")
    return result


st.title("Coin Scanner")
st.caption("Check a crypto coin's warning signs before you trust it.")

with st.form("check"):
    left, right = st.columns([2, 1])
    query = left.text_input("Coin name or symbol", max_chars=50)
    team = right.selectbox("Does the project name its founders?", ["Not sure", "Yes", "No"])
    submitted = st.form_submit_button("Check risk", type="primary")

if not submitted or not query.strip():
    st.info("Enter a coin to see its risk evidence.")
    st.stop()

try:
    result = cached_check(query.strip(), {"Not sure": None, "Yes": True, "No": False}[team])
except requests.RequestException:
    st.error("Could not get data. Wait a minute and try again.")
    st.stop()
if result is None:
    st.warning("Coin not found. Check the spelling.")
    st.stop()

market, risk, news = result["market"], result["risk"], result["news"]
swings, top10, price = result["price_risk"], result["top10"], market["price"]
contract = market.get("eth_contract")
missing = risk["unknown"]
done = TOTAL_CHECKS - len(missing)
status = STATUS[risk["band"]]

# Identity
with st.container(border=True):
    st.subheader(f"{market['name']} ({market['symbol']})")
    if contract:
        st.caption(f"Ethereum contract: {contract[:6]}...{contract[-4:]}")
        with st.expander("Show full contract address"):
            st.code(contract, language=None)
    else:
        st.caption("No Ethereum contract address available. Confirm this is the coin you meant.")

# Status
show = {"LOW": st.success, "MEDIUM": st.warning, "HIGH": st.error}[risk["band"]]
if risk["band"] == "LOW" and missing:
    show = st.info
show(f"**{status}**" + (" (some checks are missing)" if missing else ""))

a, b, c, d = st.columns(4)
a.metric("Scam warning score", f"{risk['score']} / 100")
b.metric("Checks completed", f"{done} of {TOTAL_CHECKS}")
c.metric("Price swing risk", swings["level"] if swings else "Unknown")
d.metric("Price (USD)", price if price is not None else "Unknown")

# Evidence
st.subheader("Evidence")
one, two, three = st.columns(3)
with one.container(border=True):
    st.markdown("**Warning signs**")
    for reason in risk["reasons"] or ["None found in the checks that had data"]:
        st.write("•", reason)
with two.container(border=True):
    st.markdown("**Holder concentration**")
    st.write(f"Top wallets hold {top10}%" if top10 is not None else "Data not available")
    st.caption("If a few wallets hold a lot, their selling can move the price.")
with three.container(border=True):
    st.markdown("**Price movement, 30 days**")
    if swings:
        st.write(f"Typical daily move: {swings['daily_swing']}%")
        st.write(f"Biggest fall from a peak: {swings['worst_fall']}%")
    else:
        st.write("Not enough price data")

if missing:
    st.warning("Could not check: " + ", ".join(missing))

st.markdown(
    "**Safer next steps:** confirm the contract address on the project's official site, "
    "look into anything missing, and only risk what you can afford to lose."
)

with st.expander("News mood and headlines (not added to score)"):
    st.write("Mood:", news["mood"] or "unknown")
    for headline in news["headlines"][:5]:
        st.text("- " + headline)

st.caption(f"Data checked: {result['checked_at']}. Sources: CoinGecko, GoPlus, Google News.")
st.link_button("View on CoinGecko", f"https://www.coingecko.com/en/coins/{market['id']}")

# Shared with the Overview and Watchlist pages
row = {
    "Coin": market["name"],
    "Checked": result["checked_at"],
    "Scam score": f"{risk['score']} ({risk['band']})",
    "Price swing": swings["level"] if swings else "unknown",
    "Price USD": price,
    "Missing checks": ", ".join(missing) or "none",
}
history = st.session_state.setdefault("history", [])
if row not in history:
    history.append(row)

report = "\n".join(
    ["TradzaGuard safety report", f"Status: {status}"]
    + [f"{key}: {value}" for key, value in row.items()]
    + [
        "Warning signs: " + (", ".join(risk["reasons"]) or "none found in checks with data"),
        "Sources: CoinGecko, GoPlus, Google News",
        "Not financial advice. A low score does not mean a coin is safe.",
    ]
)
st.download_button("Download report", report, file_name=f"{market['symbol']}_report.txt", on_click="ignore")
