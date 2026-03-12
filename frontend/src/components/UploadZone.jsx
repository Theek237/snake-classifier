import { useRef } from "react";

export function UploadZone({ preview, dragging, onFile, onDrop, onDragOver, onDragLeave }) {
  const fileRef = useRef();

  return (
    <>
      <div
        className={`upload-zone${dragging ? " dragging" : ""}`}
        onDrop={onDrop}
        onDragOver={onDragOver}
        onDragLeave={onDragLeave}
        onClick={() => fileRef.current.click()}
        style={{
          border: `2px dashed ${dragging ? "rgba(76,175,130,0.6)" : "rgba(255,255,255,0.12)"}`,
          borderRadius: 16,
          padding: preview ? 0 : "44px 20px",
          textAlign: "center",
          background: dragging ? "rgba(76,175,130,0.05)" : "rgba(255,255,255,0.02)",
          overflow: "hidden",
          position: "relative",
          minHeight: preview ? "auto" : 220,
          display: "flex",
          alignItems: "center",
          justifyContent: "center",
        }}
      >
        {preview ? (
          <div style={{ position: "relative", width: "100%" }}>
            <img
              src={preview}
              alt="preview"
              style={{
                width: "100%",
                maxHeight: 340,
                objectFit: "cover",
                borderRadius: 14,
                display: "block",
              }}
            />
            <div style={{
              position: "absolute",
              bottom: 10,
              right: 10,
              background: "rgba(14,18,16,0.85)",
              backdropFilter: "blur(8px)",
              border: "1px solid rgba(255,255,255,0.12)",
              borderRadius: 8,
              padding: "5px 10px",
              fontSize: 11,
              color: "rgba(240,237,232,0.7)",
              fontFamily: "'DM Mono', monospace",
            }}>
              Click to change
            </div>
          </div>
        ) : (
          <div>
            <div style={{ fontSize: 48, marginBottom: 14, opacity: 0.3 }}>🐍</div>
            <div style={{ fontSize: 15, color: "rgba(240,237,232,0.6)", marginBottom: 6 }}>
              Drop image here or click to upload
            </div>
            <div style={{
              fontSize: 12,
              color: "rgba(240,237,232,0.3)",
              fontFamily: "'DM Mono', monospace",
            }}>
              JPG · PNG · WEBP · max 10MB
            </div>
          </div>
        )}
        <input
          ref={fileRef}
          type="file"
          accept="image/*"
          style={{ display: "none" }}
          onChange={(e) => onFile(e.target.files[0])}
        />
      </div>
    </>
  );
}
