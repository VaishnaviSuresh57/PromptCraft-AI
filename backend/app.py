
import os
import requests
from google import genai

from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
CORS(app)

CLOUDFLARE_ACCOUNT_ID = os.getenv("CLOUDFLARE_ACCOUNT_ID")
CLOUDFLARE_API_TOKEN = os.getenv("CLOUDFLARE_API_TOKEN")

MODEL_ID = "@cf/black-forest-labs/flux-1-schnell"
GEMINI_TEXT_MODEL = "gemini-3.5-flash-lite"
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

gemini_client = (
    genai.Client(api_key=GEMINI_API_KEY)
    if GEMINI_API_KEY
    else None
)
CLOUDFLARE_URL = (
    f"https://api.cloudflare.com/client/v4/accounts/"
    f"{CLOUDFLARE_ACCOUNT_ID}/ai/run/{MODEL_ID}"
)


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "status": "success",
        "message": "PromptCraft AI backend is running!",
        "image_model": MODEL_ID
    })


@app.route("/api/generate", methods=["POST"])
def generate_image():

    if not CLOUDFLARE_ACCOUNT_ID or not CLOUDFLARE_API_TOKEN:
        return jsonify({
            "status": "error",
            "error": "Cloudflare credentials are missing."
        }), 500

    data = request.get_json(silent=True) or {}
    prompt = data.get("prompt", "")

    if not isinstance(prompt, str):
        return jsonify({
            "status": "error",
            "error": "Prompt must be text."
        }), 400

    prompt = prompt.strip()

    if not prompt:
        return jsonify({
            "status": "error",
            "error": "Please enter an image prompt."
        }), 400

    if len(prompt) > 2048:
        return jsonify({
            "status": "error",
            "error": "Prompt must not exceed 2048 characters."
        }), 400

    headers = {
        "Authorization": f"Bearer {CLOUDFLARE_API_TOKEN}",
        "Content-Type": "application/json"
    }

    payload = {
        "prompt": prompt,
        "steps": 4
    }

    try:
        response = requests.post(
            CLOUDFLARE_URL,
            headers=headers,
            json=payload,
            timeout=180
        )

        result = response.json()

        if not response.ok or not result.get("success", False):
            app.logger.error(
                "Cloudflare API error: %s",
                result.get("errors", result)
            )

            return jsonify({
                "status": "error",
                "error": "Cloudflare image generation failed.",
                "details": result.get("errors", [])
            }), response.status_code if response.status_code >= 400 else 502

        image_base64 = result.get("result", {}).get("image")

        if not image_base64:
            return jsonify({
                "status": "error",
                "error": "No image was returned by the model."
            }), 502

        return jsonify({
            "status": "success",
            "image": image_base64,
            "mime_type": "image/jpeg",
            "prompt": prompt,
            "model": MODEL_ID
        })

    except requests.exceptions.Timeout:
        return jsonify({
            "status": "error",
            "error": "Image generation timed out. Please try again."
        }), 504

    except requests.exceptions.RequestException:
        app.logger.exception("Cloudflare connection error")

        return jsonify({
            "status": "error",
            "error": "Could not connect to Cloudflare."
        }), 502

    except ValueError:
        return jsonify({
            "status": "error",
            "error": "Invalid response received from Cloudflare."
        }), 502

    except Exception:
        app.logger.exception("Unexpected image generation error")

        return jsonify({
            "status": "error",
            "error": "An unexpected server error occurred."
        }), 500


@app.route("/api/enhance-prompt", methods=["POST"])
def enhance_prompt():

    if not gemini_client:
        return jsonify({
            "status": "error",
            "error": "Gemini API key is not configured."
        }), 500

    data = request.get_json(silent=True) or {}
    prompt = data.get("prompt", "")

    if not isinstance(prompt, str):
        return jsonify({
            "status": "error",
            "error": "Prompt must be text."
        }), 400

    prompt = prompt.strip()

    if not prompt:
        return jsonify({
            "status": "error",
            "error": "Please enter a prompt to enhance."
        }), 400

    if len(prompt) > 2048:
        return jsonify({
            "status": "error",
            "error": "Prompt must not exceed 2048 characters."
        }), 400

    instruction = f"""
You are an expert text-to-image prompt writer.

Improve the user's image prompt for a text-to-image diffusion model.

Rules:
1. Preserve the user's original subject and intention.
2. Preserve requested object counts. If the user says one dog,
   do not change it to multiple dogs.
3. Add useful details about environment, lighting, composition,
   colors, camera perspective and visual style.
4. Do not introduce unrelated objects or subjects.
5. Return only the improved image prompt.
6. Do not add explanations or quotation marks.

User prompt: {prompt}
"""

    try:
        response = gemini_client.models.generate_content(
            model=GEMINI_TEXT_MODEL,
            contents=instruction
        )

        enhanced_prompt = (response.text or "").strip()

        if not enhanced_prompt:
            return jsonify({
                "status": "error",
                "error": "Gemini returned an empty response."
            }), 502

        return jsonify({
            "status": "success",
            "original_prompt": prompt,
            "enhanced_prompt": enhanced_prompt
        })

    except Exception:
        app.logger.exception("Gemini prompt enhancement failed")

        return jsonify({
            "status": "error",
            "error": "Prompt enhancement failed. Please try again."
        }), 502

if __name__ == "__main__":
    app.run(debug=True, port=5050)
