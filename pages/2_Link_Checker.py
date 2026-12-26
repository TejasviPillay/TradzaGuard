import ipaddress
import re
from difflib import SequenceMatcher
from urllib.parse import urlsplit

import streamlit as st

# Official domains. Check any new one carefully before adding it.
OFFICIAL = {
    "binance": {"binance.com"},
    "coinbase": {"coinbase.com"},
    "metamask": {"metamask.io"},
    "trustwallet": {"trustwallet.com"},
    "coingecko": {"coingecko.com"},
    "coindcx": {"coindcx.com"},
    "wazirx": {"wazirx.com"},
    "uniswap": {"uniswap.org"},
}
SHORTENERS = {"bit.ly", "tinyurl.com", "t.co", "goo.gl", "is.gd", "cutt.ly", "rb.gy"}
BAIT = ("airdrop", "giveaway", "claim", "bonus", "free", "verify", "reward")
TWO_PART = {"co.in", "co.uk", "com.au", "org.in", "net.in"}


def check_link(url):
    """Return (domain, warnings). Never opens the link. Raises ValueError if invalid."""
    url = url.strip()
    if not url or len(url) > 2000 or re.search(r"\s|\\", url):
        raise ValueError("invalid link")
    parts = urlsplit(url if "://" in url else "https://" + url)
    host = (parts.hostname or "").rstrip(".")
    if parts.scheme not in ("http", "https") or ("." not in host and ":" not in host):
        raise ValueError("invalid link")

    warnings = []
    if url.lower().startswith("http://"):
        warnings.append("Uses http, so the connection is not encrypted.")
    if "@" in parts.netloc:
        warnings.append("Has an @ sign, which can hide the real website.")
    try:
        ipaddress.ip_address(host)
        warnings.append("Uses a number (IP address) instead of a website name.")
        return host, warnings
    except ValueError:
        pass

    if not host.isascii() or "xn--" in host:
        warnings.append("Uses special characters that can imitate normal letters.")

    labels = host.split(".")
    size = 3 if ".".join(labels[-2:]) in TWO_PART else 2
    domain = ".".join(labels[-size:])

    if domain in SHORTENERS:
        warnings.append("Shortened link: you can't see where it really goes.")
    if len(labels) > size + 2:
        warnings.append("Has many dots, which can bury the real domain.")

    if not any(domain in domains for domains in OFFICIAL.values()):
        words = [w for w in re.split(r"[.-]", host) if w]
        joined = host.replace("-", "")
        for brand in OFFICIAL:
            lookalike = any(
                SequenceMatcher(None, w.translate(str.maketrans("013", "ole")), brand).ratio() >= 0.85
                for w in words
            )
            if brand in joined or lookalike:
                official = ", ".join(sorted(OFFICIAL[brand]))
                warnings.append(f"Looks like {brand}, but the official site is {official}.")
        if any(word in url.lower() for word in BAIT):
            warnings.append("Contains bait words such as claim, free or airdrop.")
    return domain, warnings


st.title("Website & Link Checker")
st.write("Paste a link. It is only read as text and never opened.")

link = st.text_input("Link", max_chars=2000)

if st.button("Check link"):
    try:
        domain, warnings = check_link(link)
    except ValueError:
        st.info("Enter a full website link, such as example.com")
    else:
        st.write("Real domain being checked:")
        st.code(domain, language=None)
        if warnings:
            st.warning(f"{len(warnings)} warning sign(s) found")
            for warning in warnings:
                st.write("- " + warning)
            st.write("**Next step:** don't open it or enter any password, OTP or seed phrase.")
        else:
            st.info("No warning signs found. This does not mean the website is safe.")

st.caption("Checks the link's text only, not the site's age, reputation or contents.")
