import gtts
import tempfile


def generate_voice(text, language_code="en"):

    tts = gtts.gTTS(
        text=text,
        lang=language_code
    )

    temp_audio = tempfile.NamedTemporaryFile(
        delete=False,
        suffix=".mp3"
    )

    tts.save(temp_audio.name)

    return temp_audio.name