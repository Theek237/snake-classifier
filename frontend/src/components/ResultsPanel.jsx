import { PredictionCard } from "./PredictionCard";

export function ResultsPanel({ result, onReset }) {
  if (!result) {
    return (
      <div className="results-empty">
        <div style={{ fontSize: 52, opacity: 0.1, marginBottom: 16 }}>🔬</div>
        <div style={{
          fontSize: 12,
          color: "rgba(240,237,232,0.2)",
          fontFamily: "'DM Mono', monospace",
          letterSpacing: "0.1em",
          textTransform: "uppercase",
        }}>
          Results will appear here
        </div>
      </div>
    );
  }

  const isVenomous = result.top_prediction?.poisonous;

  return (
    <div className="fade-up">
      {/* Warning banner */}
      <div style={{
        padding: "14px 18px",
        borderRadius: 12,
        marginBottom: 18,
        background: isVenomous ? "rgba(255,77,77,0.12)" : "rgba(76,175,130,0.12)",
        border: `1.5px solid ${isVenomous ? "rgba(255,77,77,0.3)" : "rgba(76,175,130,0.3)"}`,
        fontSize: 14,
        fontWeight: 600,
        color: isVenomous ? "#ff6b6b" : "#4caf82",
        lineHeight: 1.5,
      }}>
        {result.warning}
      </div>

      <div style={{
        fontSize: 11,
        letterSpacing: "0.15em",
        textTransform: "uppercase",
        color: "rgba(240,237,232,0.35)",
        fontFamily: "'DM Mono', monospace",
        marginBottom: 10,
      }}>
        Top Predictions
      </div>

      {result.all_predictions.map((pred, i) => (
        <PredictionCard key={i} pred={pred} index={i} />
      ))}

      <button
        className="reset-btn"
        onClick={onReset}
      >
        Try another image
      </button>
    </div>
  );
}
