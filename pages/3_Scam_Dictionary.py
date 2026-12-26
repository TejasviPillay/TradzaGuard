import streamlit as st

# term: (meaning, example, warning signs, what to do)
TERMS = {
    "Airdrop scam": ("A fake free-token offer used to steal money or wallet access.",
        "A DM says you won free tokens: connect your wallet to claim.",
        "Surprise reward, deadline, asks to connect or pay.",
        "Don't connect. Check the project's official website."),
    "Drainer": ("A malicious site or contract that takes funds after you approve it.",
        "A fake mint page asks you to sign, then tokens disappear.",
        "Unfamiliar site, unclear signature request.",
        "Don't sign. If you already did, check your token approvals and move remaining funds."),
    "Honeypot": ("A token you can buy but cannot sell.",
        "The price only rises, yet your sell keeps failing.",
        "Few or no successful sells, unverified contract.",
        "Check the contract before buying. Don't send more money."),
    "Phishing": ("A fake message or site that tricks you into giving secrets.",
        "An email links to a copy of your exchange's login page.",
        "Lookalike address, urgency, asks for password or OTP.",
        "Type the official address yourself. Change exposed passwords."),
    "Pump and dump": ("A group pushes a price up, then sells to newcomers.",
        "A Telegram group announces a coin to buy at a set time.",
        "Sudden hype, sharp price jump, pressure to buy now.",
        "Don't chase the hype."),
    "Recovery scam": ("Someone offers to recover lost crypto for a fee.",
        "After you post about a loss, an 'expert' messages you.",
        "Upfront fee, guaranteed recovery, asks for your seed phrase.",
        "Don't pay. Report the loss through official channels."),
    "Rug pull": ("Creators abandon a project and take investors' money.",
        "A new token's team removes the liquidity and vanishes.",
        "Unknown team, unlocked liquidity, few wallets holding most tokens.",
        "Research before buying and risk only what you can lose."),
    "Seed phrase": ("The words that restore a wallet. Whoever has them controls it.",
        "Fake support asks you to type them to fix your wallet.",
        "Any request for these words.",
        "Never share them. If shared, move funds to a new wallet from a safe device."),
}

st.title("Scam Dictionary")
search = st.text_input("Search a term").strip().lower()

matches = {t: v for t, v in TERMS.items() if search in t.lower() or search in v[0].lower()}
if not matches:
    st.info("No match found. Try another word.")

for term, (meaning, example, signs, action) in matches.items():
    with st.expander(term):
        st.write(meaning)
        st.write("**Example:** " + example)
        st.write("**Warning signs:** " + signs)
        st.write("**What to do:** " + action)

st.caption("Beginner guidance. It does not cover every scam.")
