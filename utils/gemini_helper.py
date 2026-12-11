
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

# Load API key from .env
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found in .env file")

# Connect to Gemini
client = genai.Client(api_key=api_key)


def ask_gemini(document_text, question, language="English"):

    prompt = f"""
    Answer the question using only the given document.

    Respond in this language: {language}.

    If the answer is not in the document,
    clearly say that it is not available.

    Document:
    {document_text[:30000]}

    Question:
    {question}
    """

    response = client.models.generate_content(
       model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text
def transcribe_audio(audio_file):
    audio_bytes = audio_file.getvalue()

    prompt = """
    Transcribe the audio exactly.
    The speaker may use Telugu or English.
    Detect the spoken language automatically.
    Return only the transcribed words.
    Do not translate.
    """

    response = client.models.generate_content(
        model="gemini-3.8-flash",
        contents=[
            types.Part.from_bytes(
                data=audio_bytes,
                mime_type=audio_file.type or "audio/wav"
            ),
            prompt
        ]
    )

    return response.text.strip()