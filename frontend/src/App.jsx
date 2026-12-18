
import { useState } from "react";
import "./App.css";

const API_URL = "https://promptcraft-ai-djpq.onrender.com";
function App() {
  const [prompt, setPrompt] = useState("");
  const [image, setImage] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [enhancing, setEnhancing] = useState(false);
  const enhancePrompt = async () => {
  if (!prompt.trim()) {
    setError("Please enter a prompt first.");
    return;
  }

  setEnhancing(true);
  setError("");

  try {
    const response = await fetch(`${API_URL}/api/enhance-prompt`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ prompt: prompt.trim() }),
    });

    const data = await response.json();

    if (!response.ok || data.status !== "success") {
      throw new Error(data.error || "Prompt enhancement failed.");
    }

    setPrompt(data.enhanced_prompt);
  } catch (err) {
    setError(err.message || "Unable to enhance prompt.");
  } finally {
    setEnhancing(false);
  }
};
  const generateImage = async () => {
    if (!prompt.trim()) {
      setError("Please describe the image you want to create.");
      return;
    }

    setLoading(true);
    setError("");
    setImage("");

    try {
      const response = await fetch(`${API_URL}/api/generate`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ prompt: prompt.trim() }),
      });

      const data = await response.json();

      if (!response.ok || data.status !== "success") {
        throw new Error(data.error || "Image generation failed.");
      }

      setImage(`data:${data.mime_type};base64,${data.image}`);
    } catch (err) {
      setError(err.message || "Unable to connect to the server.");
    } finally {
      setLoading(false);
    }
  };

  const downloadImage = () => {
    if (!image) return;

    const link = document.createElement("a");
    link.href = image;
    link.download = "promptcraft-image.jpg";
    link.click();
  };

  return (
    <div className="app">
      <header className="navbar">
        <a className="brand" href="/">
          <span className="brand-mark">P</span>
          <span>PromptCraft<span className="brand-ai"> AI</span></span>
        </a>

        <span className="nav-label">AI Image Studio</span>
      </header>

      <main className="main-content">
        <section className="intro">
          <p className="eyebrow">YOUR CREATIVE SPACE</p>
          <h1>Imagine it. <span>Create it.</span></h1>
          <p className="subtitle">
            Turn your words into visuals. Describe your idea and let
            your imagination take shape.
          </p>
        </section>

        <section className="workspace">
          <div className="prompt-panel">
            <div className="section-heading">
              <label htmlFor="prompt">Describe your image</label>
              <span>TEXT TO IMAGE</span>
            </div>

            <textarea
              id="prompt"
              value={prompt}
              onChange={(e) => setPrompt(e.target.value)}
              placeholder="A peaceful Japanese garden with a wooden bridge, cherry blossoms and a small pond..."
              maxLength={2048}
            />

           <div className="prompt-footer">
  <span>{prompt.length}/2048</span>

  <div className="prompt-actions">
    <button
      className="enhance-button"
      onClick={enhancePrompt}
      disabled={enhancing || loading}
    >
      {enhancing ? "Enhancing..." : "✦ Enhance"}
    </button>

    <button
      className="generate-button"
      onClick={generateImage}
      disabled={loading || enhancing}
    >
      {loading ? "Creating..." : "Generate image"}
      {!loading && <span>↗</span>}
    </button>
  </div>
</div>

            {error && <p className="error-message">{error}</p>}
          </div>

          <div className="result-panel">
            <div className="result-heading">
              <h2>Your creation</h2>
              {image && <span className="ready-label">READY</span>}
            </div>

            <div className={`image-area ${image ? "has-image" : ""}`}>
              {loading ? (
                <div className="loading-state">
                  <div className="loader"></div>
                  <h3>Creating your image</h3>
                  <p>Give your idea a moment to come to life.</p>
                </div>
              ) : image ? (
                <img src={image} alt="AI generated artwork" />
              ) : (
                <div className="empty-state">
                  <div className="empty-icon">✳</div>
                  <h3>Your canvas is waiting</h3>
                  <p>Your generated image will appear here.</p>
                </div>
              )}
            </div>

            {image && (
              <button className="download-button" onClick={downloadImage}>
                Download image ↓
              </button>
            )}
          </div>
        </section>

        <footer className="footer">
          <span>PromptCraft AI</span>
          <span>Made for imagination.</span>
        </footer>
      </main>
    </div>
  );
}

export default App;
