import streamlit as st
from similarity import find_best_match
from rag import get_policy_answer
import subprocess

# ---------- BFSI DOMAIN CHECK ----------
def is_bfsi_query(query):
    keywords = [
                    "loan","emi","interest","bank","account","card",
                    "upi","insurance","policy","payment","deposit",
                    "credit","debit","balance","statement","atm",
                    "miss","penalty","late","due","bounce","overdue"
]

    query = query.lower()
    return any(word in query for word in keywords)

# ---------- PAGE CONFIG ----------
st.set_page_config(page_title="BFSI AI Assistant", layout="centered")

st.markdown("<h1 style='text-align:center;'>📞 BFSI Call Center AI Assistant</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center;color:gray;'>Secure & Compliant Banking Support</p>", unsafe_allow_html=True)

# ---------- CHAT HISTORY ----------
if "chat" not in st.session_state:
    st.session_state.chat = []

# ---------- USER INPUT ----------
user_query = st.text_input("Enter your query")

# ---------- BUTTON ----------
if st.button("Ask"):

    if not is_bfsi_query(user_query):
        st.warning("I can only assist with banking, financial services, and insurance related queries.")

    else:
        with st.spinner("AI is typing..."):

            result = find_best_match(user_query)

            if result:
                response = result
            else:
                output = subprocess.run(
                    ["ollama", "run", "llama3", user_query],
                    capture_output=True,
                    text=True
                )
                response = output.stdout.strip()

                if "interest" in user_query or "emi" in user_query:
                    response = get_policy_answer(user_query)

            st.session_state.chat.append(("You", user_query))
            st.session_state.chat.append(("AI", response))

# ---------- DISPLAY CHAT ----------
for sender, msg in st.session_state.chat:
    if sender == "You":
        st.markdown(f"🧑 **You:** {msg}")
    else:
        st.markdown(f"🤖 **AI:** {msg}")

# ---------- CLEAR CHAT ----------
if st.button("Clear Chat"):
    st.session_state.chat = []

st.markdown("---")
st.markdown("<small>This assistant follows BFSI compliance rules.</small>", unsafe_allow_html=True)
