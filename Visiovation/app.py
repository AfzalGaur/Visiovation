from flask import Flask, request, jsonify, send_file
import google.generativeai as genai
from gtts import gTTS
import io

app = Flask(__name__)


GEMINI_API_KEY = "AIzaSyAF91Zt7ZzND-Ml7yjTUyG5agl5h1oU5R0"
genai.configure(api_key=GEMINI_API_KEY)

# Use the latest multimodal model for image understanding
MODEL_NAME = "models/gemini-2.5-flash"

@app.route('/')
def home():
    return "✅ ESP32 Vision Assistant Backend Running"

@app.route('/upload', methods=['POST'])
def upload():
    try:
        image_bytes = request.data
        if not image_bytes:
            return jsonify({"error": "No image data received"}), 400

        print(f"📸 Image received — size: {len(image_bytes)} bytes")

        # 🧠 Generate image description
        model = genai.GenerativeModel(MODEL_NAME)
        prompt = (
            "Describe this image clearly and briefly so that a visually impaired person can understand what is happening."
        )

        response = model.generate_content(
            [prompt, {"mime_type": "image/jpeg", "data": image_bytes}]
        )

        if not hasattr(response, "text") or not response.text:
            print("⚠️ No description returned from Gemini. Full response:")
            print(response)
            return jsonify({"error": "Gemini returned no description"}), 500

        description = response.text.strip()
        print("📷 Gemini Description:", description)

        # 🧹 Clean up text for TTS
        description = description.encode("utf-8", "ignore").decode("utf-8")

        # 🎤 Convert description to speech
        tts = gTTS(description, lang="en")
        mp3_file = io.BytesIO()
        tts.write_to_fp(mp3_file)
        mp3_file.seek(0)

        print("✅ MP3 generated successfully.")
        return send_file(
            mp3_file,
            mimetype="audio/mpeg",
            as_attachment=True,
            download_name="output.mp3"
        )

    except Exception as e:
        print("❌ ERROR:", e)
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
