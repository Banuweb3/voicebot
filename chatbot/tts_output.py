# from gtts import gTTS
# from playsound import playsound
# import uuid
# import os

# def speak_text(text):
#     try:
#         filename = f"temp_{uuid.uuid4().hex}.mp3"
#         tts = gTTS(text)
#         tts.save(filename)
#         playsound(filename)
#         os.remove(filename)
#     except Exception as e:
#         print(f"🔊 Error in TTS: {e}")




# chatbot/tts_output.py

from gtts import gTTS
import os
import uuid

def text_to_speech(text, lang="en"):
    filename = f"temp_{uuid.uuid4().hex}.mp3"
    tts = gTTS(text=text, lang=lang)
    tts.save(filename)
    return filename
