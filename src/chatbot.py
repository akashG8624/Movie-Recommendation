# import os 
# import json

# import streamlit as st
# import openai 


# working_dir = os.path.dirname(os.path.abspath(__file__))
# config_data  = json.load(open(f"{working_dir}/config.json"))

# openai.Api_Key = config_data['Openai_Api_Key']
# openai.api_key = openai.Api_Key

# st.set_page_config(
#     page_title="Chatbot",
#     page_icon=":🤖:",
#     layout="wide"
# ) 

# if "chat_history" not in st.session_state:
#     st.session_state.chat_history = []


# st.title("Chatbot 🤖")

# for message in st.session_state.chat_history:
#     with st.chat_message(message["role"]):
#       st.markdown(message["content"])

# user_prompt = st.chat_input("Ask me anything...")
# if user_prompt:
#    #Add user message to chat 
#    st.chat_message("user").markdown(user_prompt)
#    st.session_state.chat_history.append({"role": "user", "content": user_prompt})
   

# #    response = openai.ChatCompletion.create(
# #        model="gpt-3.5",
# #        messages=[{"role": "user", "content": user_prompt}] + st.session_state.chat_history,
# #    )
#    messages = st.session_state.chat_history + [{"role": "user", "content": user_prompt}]
#    response = openai.ChatCompletion.create(
#     model="gpt-3.5-turbo",
#     messages=messages
# )


#    st.chat_message("assistant").markdown(response.choices[0].message.content)
#    st.session_state.chat_history.append({"role": "assistant", "content": response.choices[0].message.content})
import os
import json
import streamlit as st
from openai import OpenAI

 # Optional: to catch quota errors specifically

# 📁 Load config
working_dir = os.path.dirname(os.path.abspath(__file__))
with open(f"{working_dir}/config.json", "r") as f:
    config_data = json.load(f)

# 🔑 Setup OpenAI client
client = OpenAI(api_key=config_data["Openai_Api_Key"])

# ⚙️ Streamlit page config
st.set_page_config(
    page_title="Chatbot",
    page_icon="🤖",
    layout="wide"
)

# 🧠 Session state for chat history
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# 🏷️ App title
st.title("Chatbot 🤖")
st.markdown("👋 Hello! I'm your AI assistant. Ask me anything.")

# 💬 Display previous messages
for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# 📥 Chat input
user_prompt = st.chat_input("Ask me anything...")
if user_prompt:
    # 🧾 Add user message to chat history
    st.chat_message("user").markdown(user_prompt)
    st.session_state.chat_history.append({"role": "user", "content": user_prompt})

    try:
        # 🔁 Make API call to OpenAI
        messages = st.session_state.chat_history
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=messages
        )

        # 📤 Display assistant response
        assistant_reply = response.choices[0].message.content
        st.chat_message("assistant").markdown(assistant_reply)
        st.session_state.chat_history.append({"role": "assistant", "content": assistant_reply})

    except :
        # ⚠️ Handle quota exceeded
        error_msg = (
            "🚫 You've exceeded your OpenAI quota. "
            "[Check your usage dashboard](https://platform.openai.com/account/usage) "
            "or update your billing plan to continue."
        )
        st.chat_message("assistant").markdown(error_msg)
        st.session_state.chat_history.append({"role": "assistant", "content": error_msg})
