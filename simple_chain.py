import streamlit as st
from langchain_perplexity.chat_models import ChatPerplexity
from dotenv import load_dotenv
import os

st.header("🤖 Perplexity Chat Example")

load_dotenv()
api_key=os.getenv("PERPLEXITY_API_KEY")

quetion = st.text_input("Enter your question:")
if st.button("Get Answer"):
    model=ChatPerplexity(api_key=api_key)
    response = model.invoke(quetion)
    st.write(response.content)