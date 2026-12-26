import re

import streamlit as st

MAX_CHARS = 5000

# (title, pattern, why it matters)
RULES = [
    ("Asks for a secret",
     r"\b(seed phrase|recovery phrase|secret phrase|private key|otp|password)\b",
     "Anyone with these may be able to take your money or account."),
    ("Promises profit",
     r"\b(guaranteed (returns?|profits?|income)|risk[- ]free|double your (money|crypto|investment)|\d+x (returns?|profits?))",
     "Nobody can honestly guarantee profit."),
    ("Creates urgency",
     r"\b(urgent(ly)?|act now|hurry|last chance|limited time|within \d+ (minutes?|hours?)|expires? (today|soon))\b",
     "Scammers rush you so you don't stop to check."),
    ("Asks you to send money first",
     r"\b(send \d[\d.,]* ?(btc|eth|usdt|bnb|sol)|(processing|withdrawal|unlock|recovery|activation) fee|deposit (first|now))",
     "Paying first to receive or recover money is a common trick."),
    ("Offers a giveaway",
     r"\b(free (airdrop|crypto|tokens?|bitcoin)|giveaway|you (have )?won|claim your (reward|prize|airdrop))\b",
     "Fake giveaways are used to get payments or wallet access."),
    ("Asks you to connect or verify a wallet",
     r"\b((connect|verify|validate|sync) (your )?wallet)\b",
     "A fake site can ask for permissions that drain your wallet."),
]

NEGATION = re.compile(r"\b(never|do not|don't|dont)\s+(share|send|give|enter|tell)\b[^.!?\n]*$", re.I)


def check_message(text):
    text = text[:MAX_CHARS].replace("\u2019", "'")
    findings = []
    for title, pattern, why in RULES:
        phrases = []
        for match in re.finditer(pattern, text, re.I):
            # Skip safety advice such as "never share your OTP"
            if title == "Asks for a secret" and NEGATION.search(text[:match.start()]):
                continue
            phrases.append(match.group(0))
        if phrases:
            findings.append((title, list(dict.fromkeys(phrases)), why))
    return findings


st.title("Scam Message Checker")
st.write("Paste a message, DM or email. Remove any personal details first.")

message = st.text_area("Message", max_chars=MAX_CHARS, height=180)

if st.button("Check message"):
    if not message.strip():
        st.info("Paste a message first.")
    else:
        findings = check_message(message)
        if findings:
            st.warning(f"{len(findings)} warning sign(s) found")
            for title, phrases, why in findings:
                st.subheader(title)
                st.text("Found: " + ", ".join(phrases))
                st.write(why)
            st.write("**Next step:** don't reply, pay or click links until you've checked with an official source.")
        else:
            st.info("No known warning signs found. This does not mean the message is safe.")

st.caption("Checks English wording only and can miss things. It is not proof either way.")
