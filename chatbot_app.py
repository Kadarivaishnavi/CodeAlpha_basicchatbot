import streamlit as st

# --- Helper: generate chatbot responses ---
def chatbot_response(user_input: str) -> str:
    text = user_input.strip().lower()
    if not text:
        return ""
    if text in ["hi", "hello", "hey"]:
        return "Hi there! 👋"
    elif text in ["how are you", "how are you doing", "how r you"]:
        return "I'm fine, thanks! How about you?"
    elif text in ["what is your name", "who are you"]:
        return "I'm a simple rule-based chatbot built using Streamlit 🤖"
    elif text in ["bye", "goodbye", "exit", "see you"]:
        return "Goodbye! Have a great day 😊"
    else:
        return "Sorry, I didn’t understand that. Try saying 'hello' or 'bye'!"

# --- App UI and state setup ---
st.set_page_config(page_title=" Chatbot 🤖", page_icon="💬")
st.title("🤖 Chatbot")
st.write("Type something below and press Enter or click Send.")

if "chat_history" not in st.session_state:
    # chat_history is a list of dicts: {"sender": "user"/"bot", "message": "..."}
    st.session_state.chat_history = []

# Input area inside a form so Submit behaves nicely and input clears on send
with st.form("chat_form", clear_on_submit=True):
    user_input = st.text_input("You:", "")
    send = st.form_submit_button("Send")

# Handle new message
if send and user_input:
    user_msg = user_input.strip()
    bot_msg = chatbot_response(user_msg)
    st.session_state.chat_history.append({"sender": "user", "message": user_msg})
    st.session_state.chat_history.append({"sender": "bot", "message": bot_msg})

# Display chat history
for item in st.session_state.chat_history:
    if item["sender"] == "user":
        st.markdown(f"**🧑‍💻 You:** {item['message']}")
    else:
        st.markdown(f"**🤖 Bot:** {item['message']}")
