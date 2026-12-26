import csv
import io
from datetime import datetime, timedelta, timezone

import streamlit as st

from agent import check_coin

IST = timezone(timedelta(hours=5, minutes=30))
watchlist = st.session_state.setdefault("watchlist", [])
history = st.session_state.setdefault("history", [])


@st.cache_data(ttl=600, show_spinner="Checking...")
def cached_check(query):
    result = check_coin(query)
    if result is not None:
        result["checked_at"] = datetime.now(IST).strftime("%d-%m-%Y %H:%M IST")
    return result


st.title("Watchlist and History")
st.info("Saved only for this visit. Refreshing or closing the page clears it.")

with st.form("add", clear_on_submit=True):
    coin = st.text_input("Coin name or symbol", max_chars=50).strip().lower()
    if st.form_submit_button("Add to watchlist") and coin and coin not in watchlist:
        if len(watchlist) < 5:
            watchlist.append(coin)
        else:
            st.warning("You can watch up to 5 coins.")

for item in list(watchlist):
    left, right = st.columns([3, 1])
    left.text(item)
    if right.button("Remove", key="remove_" + item):
        watchlist.remove(item)
        st.rerun()

if watchlist and st.button("Check all"):
    for item in watchlist:
        try:
            result = cached_check(item)
        except Exception:
            st.error(f"Could not check {item}. Try again in a minute.")
            continue
        if result is None:
            st.warning(f"Coin not found: {item}")
            continue
        market, risk, swings = result["market"], result["risk"], result["price_risk"]
        row = {
            "Coin": market["name"],
            "Checked": result["checked_at"],
            "Scam score": f"{risk['score']} ({risk['band']})",
            "Price swing": swings["level"] if swings else "unknown",
            "Price USD": market["price"],
            "Missing checks": ", ".join(risk["unknown"]) or "none",
        }
        if row not in history:
            history.append(row)

if history:
    st.subheader("Scan history")
    st.dataframe(history[::-1], hide_index=True)
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=list(history[0]))
    writer.writeheader()
    writer.writerows(history)
    st.download_button("Download history", buffer.getvalue(), file_name="history.csv", on_click="ignore")
    if st.button("Clear history"):
        history.clear()
        st.rerun()
