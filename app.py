import streamlit as st
import requests
import base64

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

screenshot = st.file_uploader("Upload screenshot", type=["png", "jpg", "jpeg"])
if screenshot:
    st.image(screenshot, width=300)
    if st.button("Check Screenshot"):
        b64 = base64.b64encode(screenshot.getvalue()).decode()
        r = requests.post(
            "https://api.groq.com/openai/v1/chat/completions",
            headers={"Authorization": f"Bearer {st.secrets['GROQ_API_KEY']}"},
            json={"model": "qwen/qwen3.8-27b", "max_tokens": 300,
                  "messages": [{"role": "user", "content": [
                      {"type": "text", "text": "Read the message in this screenshot. First line SAFE, SUSPICIOUS or SCAM. Then 3 short reasons in simple English."},
                      {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{b64}"}}
                  ]}]},
        )
        result2 = r.json()["choices"][0]["message"]["content"]
        if "SCAM" in result2:
            st.error(result2)
        else:
            st.success(result2)
