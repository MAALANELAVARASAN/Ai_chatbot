import streamlit as st
import requests

st.set_page_config(page_title='AI FAQ Chatbot')

st.title('AI FAQ Chatbot')

if 'messages' not in st.session_state:
    st.session_state.messages = []


selected_domain = st.selectbox(
    'Choose Domain',
    ['college', 'hr', 'customer', 'product']
)


user_input = st.chat_input('Ask your question...')


if user_input:

    st.session_state.messages.append({
        'role': 'user',
        'content': user_input
    })

    response = requests.post(
        'http://127.0.0.1:8000/chat',
        json={
            'message': user_input,
            'domain': selected_domain
        }
    )

    bot_response = response.json()['response']

    st.session_state.messages.append({
        'role': 'assistant',
        'content': bot_response
    })


for message in st.session_state.messages:

    with st.chat_message(message['role']):
        st.write(message['content'])