import streamlit as st

# (question, options, correct answer, explanation)
QUESTIONS = [
    ("Support asks for your seed phrase to fix your wallet. What do you do?",
     ["Send it", "Refuse and stop chatting", "Send half of it"], "Refuse and stop chatting",
     "Anyone with the phrase controls the wallet."),
    ("A coin promises guaranteed 10x in a week. What is it?",
     ["A warning sign", "A safe deal", "Normal"], "A warning sign",
     "Nobody can guarantee profit."),
    ("You got a surprise airdrop link by DM. What do you do?",
     ["Connect your wallet", "Check the official website yourself", "Share it"],
     "Check the official website yourself", "DM links are often fake."),
    ("Which is the real domain in binance.com.verify-login.xyz?",
     ["binance.com", "verify-login.xyz", "com.verify"], "verify-login.xyz",
     "The real domain is at the end of the website name."),
    ("Someone offers to recover lost crypto for a fee. What do you do?",
     ["Pay quickly", "Don't pay", "Share your private key"], "Don't pay",
     "This is a common recovery scam."),
]

st.title("Safety Quiz")

with st.form("quiz"):
    answers = [st.radio(q, options, index=None) for q, options, _, _ in QUESTIONS]
    submitted = st.form_submit_button("Submit")

if submitted:
    score = sum(a == q[2] for a, q in zip(answers, QUESTIONS))
    st.subheader(f"You got {score} of {len(QUESTIONS)}")
    for answer, (question, _, correct, why) in zip(answers, QUESTIONS):
        show = st.success if answer == correct else st.error
        show(f"{question}\n\nAnswer: {correct}. {why}")
