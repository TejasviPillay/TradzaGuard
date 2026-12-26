import requests
import streamlit as st

from agent import check_coin


@st.cache_data(ttl=600, show_spinner="Checking...")
def cached_check(query, named_founders):
    return check_coin(query, named_founders)


def show_coin(query, founders):
    try:
        result = cached_check(query, founders)
    except requests.RequestException:
        st.error(f"Could not get data for {query}. Wait a minute and try again.")
        return
    if result is None:
        st.warning(f"Coin not found: {query}")
        return

    market, risk, swings = result["market"], result["risk"], result["price_risk"]
    st.subheader(f"{market['name']} ({market['symbol']})")
    st.write(f"**Scam warning score:** {risk['score']} / 100 ({risk['band']})")
    st.write("**Price swing risk:**", swings["level"] if swings else "unknown")
    if swings:
        st.write(f"**Biggest fall (30 days):** {swings['worst_fall']}%")
    price, top10 = market["price"], result["top10"]
    st.write("**Price (USD):**", price if price is not None else "unknown")
    st.write("**Top wallet share:**", f"{top10}%" if top10 is not None else "unknown")

    st.write("**Warning signs:**")
    for reason in risk["reasons"] or ["None found in the checks that had data"]:
        st.write("•", reason)
    if risk["unknown"]:
        st.info("Incomplete. Could not check: " + ", ".join(risk["unknown"]))


st.title("Compare Coins")
choices = {"Not sure": None, "Yes": True, "No": False}

with st.form("compare"):
    queries, teams = [], []
    for number, column in enumerate(st.columns(2), start=1):
        with column:
            queries.append(st.text_input(f"Coin {number}", max_chars=50))
            teams.append(st.selectbox(f"Coin {number}: founders named?", list(choices)))
    submitted = st.form_submit_button("Compare")

if submitted:
    if not all(q.strip() for q in queries):
        st.info("Enter both coins.")
    else:
        for column, query, team in zip(st.columns(2), queries, teams):
            with column:
                show_coin(query.strip(), choices[team])

st.caption("Shows risk evidence side by side. It does not recommend either coin.")
