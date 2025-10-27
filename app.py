from flask import Flask, render_template, request, jsonify
import google.generativeai as genai
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

app = Flask(__name__)

#  Home route
@app.route('/')
def index():
    return render_template('index.html')


#  AI Resume Generator route
@app.route('/generate', methods=['POST'])
def generate_resume():
    data = request.json
    name = data.get("name", "")
    skills = data.get("skills", "")
    experience = data.get("experience", "")

    # Load API key
    api_key = os.getenv("GEMINI_API_KEY")
    print("🔑 GEMINI_API_KEY loaded:", api_key)

    if not api_key:
        return jsonify({"error": "API key missing or not loaded from .env"}), 500

    # Configure Gemini API
    genai.configure(api_key=api_key)

    #  Updated model name (previous gemini-1.5-flash → models/gemini-2.5-flash)
    model = genai.GenerativeModel("models/gemini-2.5-flash")

    prompt = f"Create a polished, professional resume for {name}. Skills: {skills}. Experience: {experience}."

    try:
        response = model.generate_content(prompt)
        print(" API Response received.")

        # Safely extract text output
        ai_text = getattr(response, "text", None)
        if not ai_text and hasattr(response, "candidates"):
            try:
                ai_text = response.candidates[0].content.parts[0].text
            except Exception as e:
                print(" Error parsing response:", e)
                ai_text = str(response)

        return jsonify({"resume": ai_text or " No text returned from Gemini."})

    except Exception as e:
        print(" Error while generating resume:", e)
        return jsonify({"error": str(e)}), 500


#  Optional: Save resume to file
@app.route('/save', methods=['POST'])
def save_resume():
    data = request.json
    filename = f"{data['name']}_resume.txt"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(data['resume'])
    return jsonify({"status": "success", "message": f"Saved as {filename}"})


if __name__ == '__main__':
    app.run(debug=True)
