from flask import Flask, render_template, request, send_file # type: ignore
from deep_translator import GoogleTranslator # type: ignore
from gtts import gTTS # pyright: ignore[reportMissingImports]

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    translated = None
    lang = None
    if request.method == "POST":
        text = request.form.get("translate")
        lang = request.form.get("language")  # ISO code like 'hi', 'de', 'fr'
        try:
            translated = GoogleTranslator(source='auto', target=lang).translate(text)
        except Exception as e:
            translated = f"Translation failed: {e}"
    return render_template("index.html", translated=translated, lang=lang)

# ✅ New TTS route
@app.route("/tts/<lang>/<text>")
def tts(lang, text):
    tts = gTTS(text=text, lang=lang)
    filename = "output.mp3"
    tts.save(filename)
    return send_file(filename, as_attachment=False)

if __name__ == "__main__":
    app.run(debug=True)

