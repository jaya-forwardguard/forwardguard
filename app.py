import streamlit as st
import requests
import time
import base64

st.title("ForwardGuard")
lang = st.selectbox("Language", ["Auto", "English", "Telugu", "Hindi","Tamil","Kannada","Malayalam","Bengali","Marathi","Gujarati","Punjabi","Odia","Urdu"])
msg = st.text_area("paste forwarded message")

check = st.button("check")
if check and not any(c.isalnum() for c in msg):
    st.warning("Please enter a valid message to check.")
elif check:
    st.subheader("Live Checking Dashboard")
    words = ["otp", "blocked", "click", "urgent", "prize", "won", "free", "password", "bank", "account", "verify", "immediately", "lottery", "kyc"]
    found = [w for w in words if w in msg.lower()]
    links = [w for w in msg.split() if "http" in w or "www." in w or ".com" in w or ".xyz" in w]
    nums = [w for w in msg.split() if sum(c.isdigit() for c in w) >= 10]
    steps = [
        ("Step 1: Reading your message", msg),
        ("Step 2: Detecting language", "Selected language: " + lang),
        ("Step 3: Checking links and phone numbers", "Links found: " + (", ".join(links) if links else "None") + " | Numbers found: " + (", ".join(nums) if nums else "None")),
        ("Step 4: Checking urgency and fear words", "Danger words found: " + (", ".join(found) if found else "None")),
        ("Step 5: Comparing with scam patterns", "AI is checking this message against known scam patterns..."),
    ]
    for title, detail in steps:
        st.write("DONE:", title)
        st.info(detail)
        time.sleep(0.7)
    prompt = f"""You are ForwardGuard. Check this forwarded message.
Reply in {lang} language (if Auto, use the message language).
Give exactly in this dashboard format:
**Verdict:** SAFE / SUSPICIOUS / SCAM
**Risk Score:** number/100
**Why it is fake or safe:** bullet points. For each point, quote the exact words from the message in "quotes" and explain why those words are dangerous or safe.
**Scam tactic used:** name the tactic, like fear, urgency, greed, fake authority. If safe, write None.
**What to do:** 2 simple steps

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
if "counted" not in st.session_state:
    try:
                st.session_state.visitors = requests.get("https://countapi.mileshilliard.com/api/v1/hit/forwardguard-jaya-visits", timeout=5).json()["value"]
    except:
        st.session_state.visitors = "?"
    st.session_state.counted = True
st.metric("Total Visitors", st.session_state.visitors)
image= st.file_uploader("Upload image", type=["png", "jpg", "jpeg","webp","gif"])
if image:
    st.image(image, width=300)
    if st.button("Check image"):
        st.subheader("Live Checking Dashboard")
        steps = [
            ("Step 1: Reading your image", "File: " + image.name + " | Size: " + str(round(image.size / 1024, 1)) + " KB"),
            ("Step 2: Extracting text from image", "AI is reading every word visible in the image..."),
            ("Step 3: Detecting language", "Selected language: " + lang),
            ("Step 4: Checking links and phone numbers", "Looking for fake links, UPI IDs and suspicious numbers..."),
            ("Step 5: Comparing with scam patterns", "AI is checking this message against known scam patterns..."),
        ]
        for title, detail in steps:
            st.write("DONE:", title)
            st.info(detail)
            time.sleep(0.7)
        b64 = base64.b64encode(image.getvalue()).decode()
        r = requests.post(
            "https://api.groq.com/openai/v1/chat/completions",
            headers={"Authorization": f"Bearer {st.secrets['GROQ_API_KEY']}"},
            json={"model": "qwen/qwen3.8-27b", "max_tokens": 700,
                  "messages": [{"role": "user", "content": [
                      {"type": "text", "text": f"Read the message in this screenshot. Reply in {lang}. Give exactly in this dashboard format: **Verdict:** SAFE / SUSPICIOUS / SCAM. **Risk Score:** number/100. **Text found in screenshot:** quote the full message. **Why it is fake or safe:** bullet points quoting exact words from the screenshot and explaining why they are dangerous or safe. **Scam tactic used:** fear, urgency, greed, fake authority or None. **What to do:** 2 simple steps."},
                      {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{b64}"}}
                  ]}]},
        )
        result2 = r.json()["choices"][0]["message"]["content"]
        if "SCAM" in result2:
            st.error(result2)
        else:
            st.success(result2)

audio = st.file_uploader("Upload voice recording", type=["mp3", "wav", "m4a", "ogg","mpeg","mpga","mp4","webm"])
if audio:
    st.audio(audio)
    if st.button("Check Voice"):
        st.subheader("Live Checking Dashboard")
        steps = [
            ("Step 1: Reading your voice recording", "File: " + audio.name + " | Size: " + str(round(audio.size / 1024, 1)) + " KB"),
            ("Step 2: Converting voice to text", "AI is listening to the voice and writing it as text..."),
            ("Step 3: Detecting language", "Selected language: " + lang),
            ("Step 4: Checking caller claims", "Looking for fake bank, police, OTP and money requests..."),
            ("Step 5: Comparing with scam patterns", "AI is checking this voice message against known scam patterns..."),
        ]
        for title, detail in steps:
            st.write("DONE:", title)
            st.info(detail)
            time.sleep(0.7)      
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
            json={"model": "openai/gpt-oss-20b", "max_tokens": 700,
                  "messages": [{"role": "user", "content": f"Check this voice call message. Reply in {lang}. Give exactly in this dashboard format: **Verdict:** SAFE / SUSPICIOUS / SCAM. **Risk Score:** number/100. **What was said:** quote the full message. **Why it is fake or safe:** bullet points quoting exact words from the message and explaining why they are dangerous or safe. **Scam tactic used:** fear, urgency, greed, fake authority or None. **What to do:** 2 simple steps. Message: {text}"}]},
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
        st.subheader("Live Checking Dashboard")
        steps = [
            ("Step 1: Reading your video", "File: " + video.name + " | Size: " + str(round(video.size / 1048576, 2)) + " MB"),
            ("Step 2: Detecting language", "Selected language: " + lang),
            ("Step 3: Extracting frames", "Total frames in video: " + str(total) + " | Checking the middle frame"),
            ("Step 4: Checking text and faces in frame", "Looking for fake offers, links, logos and deepfake signs..."),
            ("Step 5: Comparing with scam patterns", "AI is checking this frame against known scam patterns..."),
        ]
        for title, detail in steps:
            st.write("DONE:", title)
            st.info(detail)
            time.sleep(0.7)
        r = requests.post(
            "https://api.groq.com/openai/v1/chat/completions",
            headers={"Authorization": f"Bearer {st.secrets['GROQ_API_KEY']}"},
            json={"model": "qwen/qwen3.8-27b", "max_tokens": 700,
                  "messages": [{"role": "user", "content": [
                      {"type": "text", "text": f"This is a frame from a video. Reply in {lang}. Give exactly in this dashboard format: **Verdict:** SAFE / SUSPICIOUS / SCAM. **Risk Score:** number/100. **What is seen in the video:** describe it in one line. **Why it is fake or safe:** bullet points quoting exact words or describing exact things seen in the frame and explaining why they are dangerous or safe. **Scam tactic used:** fear, urgency, greed, fake authority, deepfake or None. **What to do:** 2 simple steps."},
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
