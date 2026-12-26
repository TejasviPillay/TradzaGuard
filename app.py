import streamlit as st

st.set_page_config(page_title="TradzaGuard", page_icon="🛡️", layout="wide")


def page(file, title, icon):
    return st.Page(file, title=title, icon=f":material/{icon}:")


navigation = st.navigation({
    "": [st.Page("home.py", title="Overview", icon=":material/dashboard:", default=True)],
    "Scan": [
        page("pages/0_Coin_Scanner.py", "Coin Scanner", "search"),
        page("pages/2_Link_Checker.py", "Link Checker", "link"),
        page("pages/1_Message_Checker.py", "Message Checker", "chat"),
        page("pages/7_Social_Checker.py", "Social Checker", "person_search"),
    ],
    "Compare and track": [
        page("pages/9_Compare_Coins.py", "Compare Coins", "compare_arrows"),
        page("pages/10_Stocks_and_Commodities.py", "Stocks & Commodities", "show_chart"),
        page("pages/12_Watchlist.py", "Watchlist & History", "bookmark"),
    ],
    "Stay safe": [
        page("pages/8_Wallet_Safety.py", "Wallet Safety", "account_balance_wallet"),
        page("pages/4_Emergency_Guide.py", "Emergency Guide", "emergency"),
    ],
    "Learn": [
        page("pages/6_Safety_Academy.py", "Safety Academy", "school"),
        page("pages/3_Scam_Dictionary.py", "Scam Dictionary", "menu_book"),
        page("pages/5_Quiz.py", "Quiz", "quiz"),
        page("pages/11_About_and_Privacy.py", "About & Privacy", "info"),
    ],
})
# name: (accent 1, accent 2, hero gradient)
STYLES = {
    "Navy": ("#3b82f6", "#a78bfa", "#101d3a, #1d3a6e, #2b4f94, #101d3a"),
    "Teal": ("#2dd4bf", "#38bdf8", "#0f3d57, #0f6f72, #14907f, #0f3d57"),
    "Neon": ("#a855f7", "#22d3ee", "#3b0764, #7e22ce, #0e7490, #3b0764"),
    "Gold": ("#d4a72c", "#f5d77a", "#0a0a0a, #3d2f0a, #7a5c12, #0a0a0a"),
}
style = st.sidebar.selectbox("Style", list(STYLES), key="style")
accent, accent2, gradient = STYLES[style]

CSS = """
<style>
[data-testid="stAppViewContainer"]::before {
    content: "";
    position: fixed;
    inset: -20%;
    pointer-events: none;
    background:
        radial-gradient(circle at 75% 20%, ACCENT140 0%, transparent 30%),
        radial-gradient(circle at 25% 80%, ACCENT233 0%, transparent 28%);
    animation: drift 14s ease-in-out infinite alternate;
}
[data-testid="stMain"] h1:not(.hero h1) {
    background: linear-gradient(90deg, ACCENT1, ACCENT2, #38bdf8, ACCENT1);
    background-size: 300% auto;
    -webkit-background-clip: text;
    background-clip: text;
    -webkit-text-fill-color: transparent;
    animation: shine 6s linear infinite;
}
[data-testid="stForm"], [data-testid="stExpander"], [data-testid="stAlert"], [data-testid="stMetric"] {
    animation: rise .6s ease both;
}
[data-testid="stForm"], [data-testid="stExpander"] {
    border-radius: 16px;
    border-color: ACCENT155;
    transition: box-shadow .25s, translate .25s;
}
[data-testid="stForm"]:hover, [data-testid="stExpander"]:hover {
    translate: 0 -3px;
    box-shadow: 0 10px 28px ACCENT133;
}
.stButton button:hover, .stFormSubmitButton button:hover, .stDownloadButton button:hover {
    box-shadow: 0 0 18px ACCENT1aa;
}
[class*="st-key-card"] {
    background: linear-gradient(160deg, ACCENT11f, ACCENT208);
    border: 1px solid ACCENT155;
    border-radius: 18px;
    animation: rise .6s ease both;
    transition: translate .2s, box-shadow .2s, border-color .2s;
}
[class*="st-key-card"]:hover {
    translate: 0 -5px;
    border-color: ACCENT1;
    box-shadow: 0 12px 32px ACCENT140;
}
[data-testid="stPageLink"] a {
    border: 1px solid ACCENT1;
    border-radius: 999px;
    padding: 4px 16px;
    width: fit-content;
}
[data-testid="stPageLink"] a:hover { background: ACCENT133; }
[data-testid="stMetric"] {
    background: ACCENT114;
    border: 1px solid ACCENT155;
    border-radius: 14px;
    padding: 14px;
}
.stButton button, .stFormSubmitButton button, .stDownloadButton button {
    border-radius: 999px;
    border-color: ACCENT1;
}
.hero {
    background: linear-gradient(120deg, GRADIENT);
    background-size: 300% 300%;
    animation: flow 7s ease infinite;
    border: 1px solid ACCENT166;
    border-radius: 22px;
    padding: 44px 34px;
    margin-bottom: 8px;
}
.hero small { letter-spacing: 3px; color: ACCENT2; }
.hero h1 { color: #ffffff; font-size: clamp(2rem, 4vw, 3.2rem); padding: 8px 0; }
.hero p { color: #f1f5f9; font-size: 1.1rem; margin: 0; }
@keyframes drift { from { transform: translate(-6%, -4%); } to { transform: translate(6%, 5%) scale(1.12); } }
@keyframes shine { to { background-position: 300% center; } }
@keyframes flow { 0%, 100% { background-position: 0% 50%; } 50% { background-position: 100% 50%; } }
@keyframes rise { from { opacity: 0; transform: translateY(16px); } to { opacity: 1; transform: none; } }
@media (prefers-reduced-motion: reduce) { *, *::before { animation: none !important; } }
</style>
"""
st.markdown(
    CSS.replace("ACCENT1", accent).replace("ACCENT2", accent2).replace("GRADIENT", gradient),
    unsafe_allow_html=True,
)

navigation.run()
