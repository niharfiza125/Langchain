from langchain_google_genai import ChatGoogleGenerativeAI
import streamlit as st
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model='gemini-3.1-flash-lite')

st.header('Research Tool')

user_input = st.text_input('Enter your prompt')

if st.button('Submit'):
    result = model.invoke(user_input)
    
    if isinstance(result.content, list):
        text = ''.join(block.get('text', '') for block in result.content if isinstance(block, dict))
    else:
        text = result.content
    
    st.markdown(text)  # use markdown instead of text to render the **bold** headers properly