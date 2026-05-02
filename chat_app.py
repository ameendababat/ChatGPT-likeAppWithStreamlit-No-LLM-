import streamlit as st
import random


st.set_page_config(page_title="Local Chat App", page_icon="💬", layout="wide")
st.title("💬 ChatGPT-Style Chat")

# Initialize session state for messages
if "messages" not in st.session_state:
    st.session_state.messages = []


# -------------------------------
# Mock Response Function (NO API CALLS or LLMs)
# -------------------------------
def generate_mock_response(user_input):
    user_input = user_input.lower()
    
    if "hello" in user_input:
        return "Hi there! 👋"
    elif "how are you" in user_input:
        return "I'm just a local Python function, but I'm doing great"
    elif "bye" in user_input:
        return "Goodbye! Have a great day!"
    elif "help" in user_input:
        return "Sure! You can ask me anything or just say hi!"
    elif "name" in user_input:
        return "I'm your local mock assistant 🤖"
    else:
        responses = [
            "Interesting! Tell me more.",
            "I see 👀",
            "Can you explain that differently?",
            "That's cool!",
            "Hmm... I'm thinking..."
        ]
        return random.choice(responses)    


# -------------------------------
# Display Chat History
# -------------------------------
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# -------------------------------
# Chat Input
# -------------------------------
user_input = st.chat_input("Type your message here...")

if user_input:
    # Add user message
    st.session_state.messages.append(
        {"role": "user",
        "content": user_input
    })
    

    # Display user message
    with st.chat_message("user"):
        st.markdown(user_input)
        
    # Generate response
    response = generate_mock_response(user_input)
    
    # Add assistant message
    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": response
        }
    )
    
    # Display assistant response
    with st.chat_message("assistant"):
        st.markdown(response)
