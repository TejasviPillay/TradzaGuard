from difflib import SequenceMatcher

import streamlit as st


def clean(handle):
    handle = handle.strip().split("?")[0].rstrip("/")
    return handle.split("/")[-1].lstrip("@").lower()


st.title("Social Account Checker")
st.write("Copy the official handle from the project's own website, then compare.")

official = st.text_input("Official handle", max_chars=200)
found = st.text_input("Account you want to check", max_chars=200)
asks = st.checkbox("This account asked me to DM, pay or connect a wallet")

if st.button("Compare"):
    a, b = clean(official), clean(found)
    if not a or not b:
        st.info("Enter both handles.")
    elif a == b:
        st.info("The handles match. Also check that both are on the same app. Accounts can be hacked.")
    elif SequenceMatcher(None, a, b).ratio() >= 0.7:
        st.warning("Possible impersonation: the handles look alike but are not the same.")
    else:
        st.warning("The handles do not match.")
    if asks:
        st.error("Warning sign: don't pay, connect a wallet or share secrets.")

st.caption("Compares handle text only. It does not verify who owns an account.")
