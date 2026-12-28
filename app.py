import streamlit as st
from google import genai
client = genai.Client(api_key="AQ.Ab8RN6IO8Q-KwJG9Vw48JOh3jt2x8-cE3QHVvTyobgNp32o7iA")
st.title("ForwardGuard")
lang = st.selectbox("Language",["Auto","Telugu","English","Hindi","Kannada","Malayalam"])
msg = st.text_area("paste forwarded message")
if st.button("check"):
    prompt = "Reply SAFE or SCAM in first line, then 3 simple ponits. Language:"+lang+". If Auto,usesame language as message. Family message are SAFE. Message:"+msg
    response = client.models.generate_content(model="gemini-3.5-flash-lite", contents=prompt)
    box = st.error if "SCAM" in response.text else st.success
    box(response.text)