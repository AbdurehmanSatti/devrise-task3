import streamlit as st
from datetime import datetime
from chatbot import get_bot_response

st.set_page_config(page_title="TechNest Support Bot", layout="centered")

# --- Custom styling ---
st.markdown("""
<style>
.stChatMessage { padding: 10px; border-radius: 12px; }
.timestamp { font-size: 11px; color: gray; margin-top: -8px; }
</style>
""", unsafe_allow_html=True)

# --- Session state setup ---
if "messages" not in st.session_state:
    st.session_state.messages = []

# --- Sidebar ---
with st.sidebar:
    st.header("TechNest")
    st.write("Customer support assistant")
    st.markdown("---")
    st.metric("Messages this session", len(st.session_state.messages))
    st.markdown("---")
    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()
    st.markdown("---")
    st.caption("Try asking about:")
    st.caption("Store hours, order tracking, returns, shipping, payment methods")

# --- Main title ---
st.title("TechNest Customer Support")
st.caption("Ask about orders, returns, shipping, store hours, or anything else.")

# --- Quick reply buttons ---
quick_replies = ["Store Hours", "Track My Order", "Return Policy", "Shipping Cost"]
cols = st.columns(len(quick_replies))
quick_click = None
for col, label in zip(cols, quick_replies):
    if col.button(label):
        quick_click = label

# --- Show conversation history ---
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        st.markdown(f"<div class='timestamp'>{message['time']}</div>", unsafe_allow_html=True)

# --- Handle input (typed or quick-reply button) ---
user_input = st.chat_input("Type your message here...")
final_input = user_input or quick_click

if final_input:
    now = datetime.now().strftime("%I:%M %p")

    with st.chat_message("user"):
        st.markdown(final_input)
        st.markdown(f"<div class='timestamp'>{now}</div>", unsafe_allow_html=True)
    st.session_state.messages.append({"role": "user", "content": final_input, "time": now})

    with st.chat_message("assistant"):
        with st.spinner("Typing..."):
            bot_reply = get_bot_response(final_input)
        st.markdown(bot_reply)