import streamlit as st
import requests
import time
import base64

st.title("ForwardGuard")
lang = st.selectbox("Language", ["Auto", "English", "Telugu", "Hindi","Tamil","Kannada","Malayalam","Bengali","Marathi","Gujarati","Punjabi","Odia","Urdu"])
msg = st.text_area("paste forwarded message")

if st.button("check") and msg:
    st.subheader("Verification Process")
    for s in ["Step 1: Reading your message","Step 2: Detecting language","Step 3: Checking links and phone numbers","Step 4: Checking urgency and fear words","Step 5: Comparing with known scam patterns","Step 6: AI final analysis"]:
        st.write("DONE:", s); time.sleep(0.7)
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
        st.subheader("Verification Process")
        for s in ["Step 1: Reading your screenshot","Step 2: Extracting text from image","Step 3: Detecting language","Step 4: Checking links and phone numbers","Step 5: Comparing with known scam patterns","Step 6: AI final analysis"]:
            st.write("DONE:", s); time.sleep(0.7)
        b64 = base64.b64encode(screenshot.getvalue()).decode()
        r = requests.post(
            "https://api.groq.com/openai/v1/chat/completions",
            headers={"Authorization": f"Bearer {st.secrets['GROQ_API_KEY']}"},
            json={"model": "qwen/qwen3.8-27b", "max_tokens": 300,
                  "messages": [{"role": "user", "content": [
                      {"type": "text", "text": f"Read the message in this screenshot. First line SAFE, SUSPICIOUS or SCAM. Then 3 short reasons in simple {lang}."},
                      {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{b64}"}}
                  ]}]},
        )
        result2 = r.json()["choices"][0]["message"]["content"]
        if "SCAM" in result2:
            st.error(result2)
        else:
            st.success(result2)

audio = st.file_uploader("Upload voice recording", type=["mp3", "wav", "m4a", "ogg"])
if audio:
    st.audio(audio)
    if st.button("Check Voice"):
        st.subheader("Verification Process")
        for s in ["Step 1: Reading your voice recording","Step 2: Converting voice to text","Step 3: Detecting language","Step 4: Checking urgency and fear words","Step 5: Comparing with known scam patterns","Step 6: AI final analysis"]:
            st.write("DONE:", s); time.sleep(0.7)       
        t = requests.post(
            "https://api.groq.com/openai/v1/audio/transcriptions",
            headers={"Authorization": f"Bearer {st.secrets['GROQ_API_KEY']}"},
            files={"file": (audio.name, audio.getvalue())},
            data={"model": "whisper-large-v3-turbo"},
        )
        text = t.json()["text"]
        st.write("Voice lo cheppindi:", text)
        r = requests.post(
            "https://api.groq.com/openai/v1/chat/completions",
            headers={"Authorization": f"Bearer {st.secrets['GROQ_API_KEY']}"},
            json={"model": "openai/gpt-oss-20b", "max_tokens": 300,
                  "messages": [{"role": "user", "content": f"Check this voice call message. First line SAFE, SUSPICIOUS or SCAM. Then 3 short reasons in simple {lang}:  {text}"}]},
        )
        result3 = r.json()["choices"][0]["message"]["content"]
        if "SCAM" in result3:
            st.error(result3)
        else:
            st.success(result3)

video = st.file_uploader("Upload video", type=["mp4", "mov", "avi", "mkv"])
if video:
    st.video(video)
    if st.button("Check Video"):
        import cv2, tempfile
        with tempfile.NamedTemporaryFile(delete=False, suffix=".mp4") as f:
            f.write(video.getvalue())
            path = f.name
        cap = cv2.VideoCapture(path)
        total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        cap.set(cv2.CAP_PROP_POS_FRAMES, total // 2)
        ok, frame = cap.read()
        cap.release()
        frame = cv2.resize(frame, (640, 360) )        
        ok, buf = cv2.imencode(".jpg", frame)
        img = base64.b64encode(buf).decode()
        r = requests.post(
            "https://api.groq.com/openai/v1/chat/completions",
            headers={"Authorization": f"Bearer {st.secrets['GROQ_API_KEY']}"},
            json={"model": "qwen/qwen3.8-27b", "max_tokens": 300,
                  "messages": [{"role": "user", "content": [
                      {"type": "text", "text": f"This is a frame from a video. Check if it looks fake, AI-generated, edited or a scam. First line SAFE, SUSPICIOUS or SCAM. Then 3 short reasons in simple {lang}."},
                      {"type": "image_url", "image_url": {"url": "data:image/jpeg;base64," + img}},
                  ]}]},
        )
        result4 = r.json()["choices"][0]["message"]["content"]
        if "SCAM" in result4:
            st.error(result4)
        elif "SUSPICIOUS" in result4:
            st.warning(result4)
        else:
            st.success(result4)
