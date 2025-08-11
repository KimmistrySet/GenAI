!pip install streamlit-chat
!pip install python-dotenv
!pip install google-generativeai
##Load environment variables

from dotenv import load_dotenv
load_dotenv()

import streamlit as st
import os
import google.generativeai as genai

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))


## function to load gemini pro model and get responses
def get_gemini_response(question):
  model=genai.GenerativeModel("gemini-pro")
  model.generate_content(question)
  response=model.generate_content(question)
  return response.text
                
## initialize streamlit app

st.set_page_config(page_title="Q&A Demo")

st.header("Gemini LLM Application")

input=st.text_input("Input: ",key="input")
submit=st.button("Ask the question")

##When submit is clicked
                
if submit:
  response=get_gemini_response(input)
  st.subheader("The Response Is")
  st.write(response)             
                              