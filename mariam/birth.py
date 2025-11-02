import streamlit as st
import time
import os

# --- Page Config ---
st.set_page_config(page_title="Happy Birthday Joy 🎉", layout="wide")

# --- Assets ---
image_files = ["m.jpg", "a.jpg", "r.jpg", "i.jpg", "m2.jpg"]
audio_file = "song.mp3"

 # --- Background Music ---
if os.path.exists(audio_file):
    with open(audio_file, "rb") as f:
        audio_bytes = f.read()

    if st.button("🎶 Click to Play Music 🎶"):
        st.audio(audio_bytes, format="audio/mp3", loop=True)
else:
    st.error("⚠️ Song file not found!")

# --- Title ---
st.markdown("<h1 style='text-align:center;color:#ff80bf;'>🎉 Happy Birthday Beautiful 🎂</h1>", unsafe_allow_html=True)

# --- Message ---
message = """
<p style="text-align:center; font-size:18px; line-height:1.8;">
You know, it’s crazy how some people come into your life and somehow never really leave… even when things change, even when time passes… you’re that person for me 🙃💕 — the one I still think about with that quiet smile, a little nostalgia 🥹.<br><br>
We weren’t perfect, not even close, but we laughed hard, argued harder, flirted shamelessly, and still somehow found our way back into each other’s orbit…<br><br>
You were chaos and calm in one person, the kind of mix that made life feel a little more alive. You had this energy that pulled me in — the way you talked, laughed, rolled your eyes, got stubborn, and then somehow made it impossible to stay mad.<br><br>
You knew how to get under my skin in the best and worst ways. And even now, when I think about you, there’s still that warmth… that familiar pull I don’t even try to explain anymore 🌚❤.<br><br>
You deserve everything good today — peace, laughter, love, and that soft kind of happiness that stays. You’ve got this light in you even when you act tough or say you don’t care — it still shows. You’ve always had that effect on people. You had it on me too.<br><br>
So, happy birthday to the one who made me laugh when I didn’t feel like it, who knew how to drive me crazy and still make me miss her after. To the one who’ll always be a part of me, not as a regret, but as a reminder that some people leave fingerprints that time just can’t fade.<br><br>
I hope your day feels like everything you deserve — warm, chaotic, real, and full of the kind of love that feels easy. You’ll always be my favorite girl 🤞 and that one person who’ll forever be in my heart.<br><br>
Happy birthday, beautiful 🥂<br><br>
<strong>PS:</strong> I love you, always ❤
</p>
"""
st.markdown(message, unsafe_allow_html=True)

# --- Slideshow ---
st.markdown("<br><h3 style='text-align:center;color:#ffaaff;'>💫 Memories 💫</h3>", unsafe_allow_html=True)

img_placeholder = st.empty()

for i in range(3):  # loop a few times for a slideshow effect
    for img in image_files:
        if os.path.exists(img):
            img_placeholder.image(img, use_container_width=True)
            time.sleep(3)
        else:
            st.warning(f"⚠️ {img} not found!")
