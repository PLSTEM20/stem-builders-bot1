import streamlit as st

st.set_page_config(page_title="STEM Builders Assistant", page_icon="🤖")
st.title("🤖 STEM Builders Assistant")
st.caption("Prototype Mode: Testing chat bubbles and memory!")

# 1. Create a memory notebook if it does not exist yet
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Hi! I am the STEM Builders Bot. How can I help?"}
    ]

# 2. Draw all past messages from the memory notebook
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# 3. Wait for the user to type a new message at the bottom
prompt = st.chat_input("Ask about STEM Builders classes...")

if prompt:
    # Save and show the user's message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.write(prompt)

    # Temporary placeholder reply (we add the real AI brain in Session 3!)
    reply = f"You asked: '{prompt}'. Next class I will get my AI brain to answer this!"

    # Save and show the bot's reply
    st.session_state.messages.append({"role": "assistant", "content": reply})
    with st.chat_message("assistant"):
        st.write(reply)