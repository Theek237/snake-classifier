import { useState, useCallback } from "react";
import "./App.css";
import { UploadZone } from "./components/UploadZone";
import { ResultsPanel } from "./components/ResultsPanel";

const API_URL = "http://localhost:8000";

export default function App() {
  const [image, setImage]       = useState(null);
  const [preview, setPreview]   = useState(null);
  const [result, setResult]     = useState(null);
  const [loading, setLoading]   = useState(false);
  const [error, setError]       = useState(null);
  const [dragging, setDragging] = useState(false);

  const handleFile = useCallback((file) => {
    if (!file || !file.type.startsWith("image/")) return;
    setImage(file);
    setResult(null);
    setError(null);
    const reader = new FileReader();
    reader.onload = (e) => setPreview(e.target.result);
    reader.readAsDataURL(file);
  }, []);

  const handleDrop = useCallback((e) => {
    e.preventDefault();
    setDragging(false);
    handleFile(e.dataTransfer.files[0]);
  }, [handleFile]);

  const handlePredict = async () => {
    if (!image) return;
    setLoading(true);
    setError(null);
    setResult(null);
    try {
      const form = new FormData();
      form.append("file", image);
      const res = await fetch(`${API_URL}/predict`, { method: "POST", body: form });
      if (!res.ok) {
        const err = await res.json();
        throw new Error(err.detail || "Prediction failed");
      }
      setResult(await res.json());
    } catch (e) {
      setError(e.message);
    } finally {
      setLoading(false);
    }
  };

  const handleReset = () => {
    setImage(null);
    setPreview(null);
    setResult(null);
    setError(null);
  };

  return (
    <div className="app-root">
      <div className="app-container">

        {/* Header */}
        <header className="app-header">
          <div className="eyebrow">AI Species Identification</div>
          <h1>Snake Classifier</h1>
          <p>Upload a photo of a snake to identify the species and determine if it is venomous.</p>
        </header>

        {/* Two-column layout */}
        <div className="app-layout">

          {/* Left panel — upload */}
          <div className="panel">
            <UploadZone
              preview={preview}
              dragging={dragging}
              onFile={handleFile}
              onDrop={handleDrop}
              onDragOver={(e) => { e.preventDefault(); setDragging(true); }}
              onDragLeave={() => setDragging(false)}
            />

            <button
              className="predict-btn"
              onClick={handlePredict}
              disabled={!image || loading}
              style={{
                background: image && !loading
                  ? "linear-gradient(135deg, #4caf82, #2d8f63)"
                  : "rgba(255,255,255,0.06)",
                color: image && !loading ? "#0e1210" : "rgba(240,237,232,0.3)",
                boxShadow: image && !loading ? "0 4px 20px rgba(76,175,130,0.25)" : "none",
              }}
            >
              {loading ? (
                <><div className="spinner" />Identifying species...</>
              ) : (
                "Identify Snake →"
              )}
            </button>

            {error && (
              <div className="error-box fade-up">⚠ {error}</div>
            )}
          </div>

          {/* Right panel — results */}
          <div className={`panel${!result ? " results-col--empty" : ""}`}>
            <ResultsPanel result={result} onReset={handleReset} />
          </div>

        </div>

        <footer className="app-footer">
          135 species · EfficientNetB2 · 61% top-1 accuracy<br />
          Not a substitute for professional identification
        </footer>

      </div>
    </div>
  );
}