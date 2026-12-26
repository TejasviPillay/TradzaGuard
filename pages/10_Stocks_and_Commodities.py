import streamlit as st
import yfinance as yf

# name: (Yahoo Finance symbol, currency and unit)
ASSETS = {
    "Tata Steel": ("TATASTEEL.NS", "INR per share"),
    "Tata Motors Passenger Vehicles": ("TMPV.NS", "INR per share"),
    "Tata Motors Commercial Vehicles": ("TMCV.NS", "INR per share"),
    "Gold (international futures)": ("GC=F", "USD per troy ounce"),
    "Silver (international futures)": ("SI=F", "USD per troy ounce"),
}


def measure(prices):
    """Return (typical daily move %, biggest fall from a peak %)."""
    moves = [abs(new / old - 1) * 100 for old, new in zip(prices, prices[1:])]
    peak, worst = prices[0], 0.0
    for price in prices:
        peak = max(peak, price)
        worst = max(worst, (peak - price) / peak * 100)
    return sum(moves) / len(moves), worst


def level(daily_move):
    if daily_move < 1:
        return "LOW"
    return "MEDIUM" if daily_move < 2 else "HIGH"


@st.cache_data(ttl=600, show_spinner="Checking...")
def get_prices(symbol):
    close = yf.Ticker(symbol).history(period="1mo")["Close"].dropna()
    if len(close) < 10:
        raise ValueError("not enough price data")  # errors are not cached
    return [float(p) for p in close], close.index[-1].strftime("%d-%m-%Y")


st.title("Stocks and Commodities")
name = st.selectbox("Choose one", list(ASSETS))
typed = st.text_input("Or type any NSE symbol, such as INFY or RELIANCE", max_chars=20)

if st.button("Check price risk"):
    symbol, unit = ASSETS[name]
    typed = typed.strip().upper().removesuffix(".NS")
    if typed:
        name, symbol, unit = typed, typed + ".NS", "INR per share"
    st.subheader(name)
    try:
        prices, last_date = get_prices(symbol)
    except Exception:
        st.error("Could not get price data. Check the symbol, or try again in a minute.")
    else:
        daily, worst = measure(prices)
        rating = level(daily)
        box = {"LOW": st.info, "MEDIUM": st.warning, "HIGH": st.error}[rating]
        box(f"Price swing risk (last month): {rating}")
        st.write(f"Typical daily move: about {daily:.1f}%")
        st.write(f"Biggest fall from a peak: {worst:.1f}%")
        st.write(f"Latest price: {prices[-1]:,.2f} {unit}")
        st.caption(f"Data date: {last_date}. Source: Yahoo Finance, may be delayed.")

st.caption(
    "Measures past price swings only, not company health or scams. "
    "Gold and silver are not Indian market rates. Not financial advice."
)
