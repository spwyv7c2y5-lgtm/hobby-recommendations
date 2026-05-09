import streamlit as st

# ---- Page config ----
st.set_page_config(page_title="Recommender Chat", page_icon="💬", layout="wide")

# ---- Session state ----
if "messages" not in st.session_state:
    st.session_state.messages = []

# ---- Title ----
st.title("Chat Recommender")

# ---- Display chat history ----
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# ---- Input box ----
user_input = st.chat_input("Ask for recommendations...")

# ---- Handle input ----
if user_input:
    # Save user message
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    # Display user message
    with st.chat_message("user"):
        st.markdown(user_input)

    # ---- Placeholder response logic ----
    # Replace this with your recommender later
    def generate_response(text):
        return f"You asked: '{text}'. (Plug your recommender here)"

    response = generate_response(user_input)

    # Save assistant response
    st.session_state.messages.append({
        "role": "assistant",
 
       "content": response
    })

    # Display assistant response
    with st.chat_message("assistant"):
        st.markdown(response)
