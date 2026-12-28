import streamlit as st
import requests

st.title("ForwardGuard")
lang = st.selectbox("Language", ["Auto", "English", "Telugu", "Hindi"])
msg = st.text_area("paste forwarded message")

if st.button("check") and msg:
    prompt = f"""You are ForwardGuard. Check this forwarded message.
Reply in {lang} language (if Auto, use the message language).
Give: 1) Verdict: SAFE / SUSPICIOUS / SCAM
2) Why, in 2-3 simple lines
3) What to do

Message: {msg}"""
    r = requests.post(
        "https://api.groq.com/openai/v1/chat/completions",
        headers={"Authorization": f"Bearer {st.secrets['GROQ_API_KEY']}"},
        json={"model": "openai/gpt-oss-20b",
              "messages": [{"role": "user", "content": prompt}]},
    )
        result = r.json()["choices"][0]["message"]["content"]
    if "SCAM" in result.upper():
        st.error(result)
    elif "SUSPICIOUS" in result.upper():
        st.warning(result)
    else:
        st.success(result)
