# PromptCraft AI 🎨

**Transform your ideas into stunning AI-generated images.**

PromptCraft AI is an AI-powered text-to-image generation web application that converts simple text prompts into images. It also uses AI-powered prompt enhancement to help users create more descriptive and detailed prompts.

## 🚀 Live Demo

[Try PromptCraft AI](https://prompt-craft-ai-opal.vercel.app/)

## ✨ Features

- **Text-to-Image Generation:** Generate images from text descriptions.
- **AI Prompt Enhancement:** Improve simple prompts using Gemini AI.
- **Image Preview:** View generated images directly in the application.
- **Download Images:** Download generated images.
- **Responsive UI:** Clean interface for desktop and mobile devices.

## 🛠️ Tech Stack

| Category | Technologies |
|---|---|
| Frontend | React, Vite, CSS |
| Backend | Python, Flask |
| Image Generation | Cloudflare Workers AI – FLUX.1 Schnell |
| Prompt Enhancement | Google Gemini API |
| Deployment | Vercel, Render |

## 🏗️ Project Architecture

- **Frontend:** React application deployed on Vercel.
- **Backend:** Flask REST API deployed on Render.
- **Image Generation:** Cloudflare Workers AI.
- **Prompt Enhancement:** Gemini API.

## 💻 Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/VaishnaviSuresh57/PromptCraft-AI.git
cd PromptCraft-AI
```

### 2. Backend Setup

```bash
cd backend
python -m venv venv
```

Activate the virtual environment:

**Windows:**
```powershell
.\venv\Scripts\Activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file inside the backend folder and configure your API credentials:

```env
GEMINI_API_KEY=your_gemini_api_key
CLOUDFLARE_ACCOUNT_ID=your_cloudflare_account_id
CLOUDFLARE_API_TOKEN=your_cloudflare_api_token
```

Start the backend:

```bash
python app.py
```

### 3. Frontend Setup

Open another terminal:

```bash
cd frontend
npm install
npm run dev
```

Open the local URL displayed by Vite in your browser.

## 🔐 Environment Variables

Keep API credentials private. Never upload `.env` files or expose API keys in frontend code or GitHub.

## 👩‍💻 Author

**Vaishnavi Suresh**

- GitHub: [VaishnaviSuresh57](https://github.com/VaishnaviSuresh57)
- Project Repository: [PromptCraft AI](https://github.com/VaishnaviSuresh57/PromptCraft-AI)

---

*Built with React, Flask and Generative AI.*