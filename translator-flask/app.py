from flask import Flask, render_template, request, send_file

from deep_translator import MyMemoryTranslator
from gtts import gTTS

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    translated = None
    lang = None
    if request.method == "POST":
        text = request.form.get("translate")
        lang = request.form.get("language")  # ISO code like 'hi', 'de', 'fr'
        
        if text and lang:
           
                try:
                    # Fallback: MyMemory works with 2-letter codes for most languages
                    translated = MyMemoryTranslator(source='en', target=lang).translate(text)
                except Exception as e:
                    translated = f"Translation failed: {e}"
                    
    return render_template("index.html", translated=translated, lang=lang)

# TTS route (unchanged)
@app.route("/tts/<lang>/<text>")
def tts(lang, text):
    tts = gTTS(text=text, lang=lang)
    filename = "output.mp3"
    tts.save(filename)
    return send_file(filename, as_attachment=False)

if __name__ == "__main__":
    app.run(debug=True)
