import { ConfidenceBar } from "./ConfidenceBar";

export function PredictionCard({ pred, index }) {
  const isTop = index === 0;
  const poison = pred.poisonous;

  return (
    <div style={{
      padding: isTop ? "22px 24px" : "14px 20px",
      borderRadius: 14,
      background: isTop
        ? poison ? "rgba(255,77,77,0.10)" : "rgba(76,175,130,0.10)"
        : "rgba(255,255,255,0.04)",
      border: isTop
        ? `1.5px solid ${poison ? "rgba(255,77,77,0.35)" : "rgba(76,175,130,0.35)"}`
        : "1.5px solid rgba(255,255,255,0.07)",
      marginBottom: 10,
    }}>
      <div style={{ display: "flex", justifyContent: "space-between", alignItems: "flex-start" }}>
        <div style={{ flex: 1 }}>
          <div style={{ display: "flex", alignItems: "center", gap: 8, marginBottom: 4 }}>
            {isTop && (
              <span style={{
                fontSize: 10,
                fontWeight: 700,
                letterSpacing: "0.12em",
                color: poison ? "#ff4d4d" : "#4caf82",
                textTransform: "uppercase",
                background: poison ? "rgba(255,77,77,0.15)" : "rgba(76,175,130,0.15)",
                padding: "2px 8px",
                borderRadius: 20,
              }}>Top Match</span>
            )}
          </div>
          <div style={{
            fontSize: isTop ? 20 : 15,
            fontWeight: isTop ? 700 : 500,
            color: "#f0ede8",
            fontFamily: "'DM Sans', sans-serif",
            lineHeight: 1.3,
            marginBottom: 2,
          }}>
            {pred.common_name}
          </div>
          <div style={{
            fontSize: isTop ? 13 : 11,
            color: "rgba(240,237,232,0.45)",
            fontFamily: "'Playfair Display', Georgia, serif",
            fontStyle: "italic",
            marginTop: 2,
            marginBottom: 4,
          }}>
            {pred.binomial}
          </div>
          <div style={{
            fontSize: 11,
            color: "rgba(240,237,232,0.4)",
            fontFamily: "'DM Mono', monospace",
            letterSpacing: "0.05em",
          }}>
            Class ID: {pred.class_name}
          </div>
        </div>

        <div style={{ textAlign: "right", minWidth: 80 }}>
          <div style={{
            fontSize: isTop ? 26 : 18,
            fontWeight: 800,
            color: poison ? "#ff4d4d" : "#4caf82",
            fontFamily: "'DM Mono', monospace",
            lineHeight: 1,
          }}>
            {pred.confidence.toFixed(1)}%
          </div>
          <div style={{
            fontSize: 11,
            marginTop: 4,
            color: poison ? "#ff4d4d" : "#4caf82",
            fontWeight: 600,
          }}>
            {poison ? "☠ VENOMOUS" : "✓ SAFE"}
          </div>
        </div>
      </div>

      <ConfidenceBar value={pred.confidence} poisonous={poison} />
    </div>
  );
}
