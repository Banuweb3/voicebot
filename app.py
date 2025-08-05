# from chatbot.speech_input import get_voice_input
# from chatbot.groq_bot import get_groq_response
# from chatbot.tts_output import speak_text

# def main():
#     print("🧠 Voice Chatbot (say 'exit' to quit)\n")
#     while True:
#         user_input = get_voice_input()
#         if not user_input:
#             continue
#         if user_input.lower() in ["exit", "quit", "stop"]:
#             print("👋 Exiting chatbot.")
#             break
#         response = get_groq_response(user_input)
#         print(f"🤖 Bot: {response}")
#         speak_text(response)

# if __name__ == "__main__":
#     main()







# app.py








# import gradio as gr
# from chatbot.groq_bot import get_groq_response
# from chatbot.tts_output import text_to_speech

# def chat_with_voice(audio):
#     if audio is None:
#         return "Please speak something.", None

#     # Transcribe audio to text
#     text = audio["text"]
#     print(f"📝 User said: {text}")

#     # Get response from Groq
#     response = get_groq_response(text)
#     print(f"🤖 Bot: {response}")

#     # Convert response to audio
#     audio_file = text_to_speech(response)
#     return response, audio_file

# with gr.Blocks() as demo:
#     gr.Markdown("## 🎙️ Voice Chatbot using Groq + Gradio")
#     with gr.Row():
#         with gr.Column():
#             #mic_input = gr.Audio(source="microphone", type="filepath", label="🎤 Speak your question", interactive=True)
#             #mic_input = gr.Audio(source="microphone", type="filepath", label="🎤 Speak your question", interactive=True)
#             mic_input = gr.Audio(sources=["microphone"], type="filepath", streaming=True, label="🎤 Speak your question", interactive=True)

#             submit_btn = gr.Button("Ask")
#         with gr.Column():
#             output_text = gr.Textbox(label="🤖 Response")
#             output_audio = gr.Audio(label="🔊 Listen", type="filepath")

#     submit_btn.click(fn=chat_with_voice, inputs=[mic_input], outputs=[output_text, output_audio])

# demo.launch()









# import speech_recognition as sr
# import gradio as gr
# from chatbot.groq_bot import get_groq_response
# from chatbot.tts_output import text_to_speech

# def chat_with_voice(audio):
#     if not audio:
#         return "Please speak something.", None

#     # 🔁 Convert to WAV (PCM) using pydub
#     try:
#         temp_wav = f"temp_{uuid.uuid4()}.wav"
#         sound = AudioSegment.from_file(audio)
#         sound = sound.set_channels(1).set_frame_rate(16000)
#         sound.export(temp_wav, format="wav")
#     except Exception as e:
#         return f"Audio conversion failed: {e}", None

#     # Transcribe using speech_recognition
#     r = sr.Recognizer()
#     try:
#         with sr.AudioFile(audio) as source:
#             audio_data = r.record(source)
#             text = r.recognize_google(audio_data)
#             print(f"📝 You said: {text}")
#     except sr.UnknownValueError:
#         return "Sorry, could not understand the audio.", None
#     except Exception as e:
#         return f"Error processing audio: {e}", None

#     # Get response from Groq
#     response = get_groq_response(text)
#     print(f"🤖 Bot: {response}")

#     # Convert response to audio
#     audio_file = text_to_speech(response)
#     return response, audio_file

# # ✅ Gradio UI setup
# with gr.Blocks() as demo:
#     gr.Markdown("## 🎙️ Voice Chatbot using Groq + Gradio")
#     with gr.Row():
#         with gr.Column():
#             mic_input = gr.Audio(sources=["microphone"], type="filepath", streaming=True, label="🎤 Speak your question", interactive=True)
#             submit_btn = gr.Button("Ask")
#         with gr.Column():
#             output_text = gr.Textbox(label="🤖 Response")
#             output_audio = gr.Audio(label="🔊 Listen", type="filepath")

#     submit_btn.click(fn=chat_with_voice, inputs=[mic_input], outputs=[output_text, output_audio])

# # ✅ Run the app
# if __name__ == "__main__":
#     print("🚀 Launching Gradio app...")
#     demo.launch(share=True, debug=True)




import os
import uuid
import gradio as gr
import speech_recognition as sr
from pydub import AudioSegment
from dotenv import load_dotenv

from chatbot.groq_bot import get_groq_response
from chatbot.tts_output import text_to_speech

# 🔐 Load .env variables
load_dotenv()

def chat_with_voice(audio):
    if not audio:
        return "Please speak something.", None

    # 🔁 Convert to WAV (PCM) using pydub
    try:
        temp_wav = f"temp_{uuid.uuid4()}.wav"
        sound = AudioSegment.from_file(audio)
        sound = sound.set_channels(1).set_frame_rate(16000)
        sound.export(temp_wav, format="wav")
    except Exception as e:
        return f"Audio conversion failed: {e}", None

    # Transcribe using speech_recognition
    r = sr.Recognizer()
    try:
        with sr.AudioFile(temp_wav) as source:
            audio_data = r.record(source)
            text = r.recognize_google(audio_data)
            print(f"📝 You said: {text}")
    except sr.UnknownValueError:
        return "Sorry, could not understand the audio.", None
    except Exception as e:
        return f"Error processing audio: {e}", None
    finally:
        if os.path.exists(temp_wav):
            os.remove(temp_wav)

    # Get response from Groq
    response = get_groq_response(text)
    print(f"🤖 Bot: {response}")

    # Convert response to audio
    audio_file = text_to_speech(response)
    return response, audio_file

# ✅ Gradio UI setup
with gr.Blocks() as demo:
    gr.Markdown("## 🎙️ Voice Chatbot using Groq + Gradio")
    with gr.Row():
        with gr.Column():
            mic_input = gr.Audio(
                sources=["microphone"],
                type="filepath",
                streaming=True,
                label="🎤 Speak your question",
                interactive=True
            )
            submit_btn = gr.Button("Ask")
        with gr.Column():
            output_text = gr.Textbox(label="🤖 Response")
            output_audio = gr.Audio(label="🔊 Listen", type="filepath")

    submit_btn.click(fn=chat_with_voice, inputs=[mic_input], outputs=[output_text, output_audio])

# ✅ Run the app
if __name__ == "__main__":
    print("🚀 Launching Gradio app...")
    demo.launch(share=True, debug=True)
