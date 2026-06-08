import streamlit as st
import google.generativeai as gen
gen.configure(api_key = "api key")
model = gen.GenerativeModel("gemini-2.5-flash")
prompt = st.text_input("Answer any questions asked by the user")
a="imagine you are blog writter you need write a blog based on the user input with features title,headings and tone control"
if st.button("Submit"):
    res = model.generate_content(prompt+a)
    st.write(res.text)
