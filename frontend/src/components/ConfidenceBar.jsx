export function ConfidenceBar({ value, poisonous }) {
  const color = poisonous ? "#ff4d4d" : "#4caf82";
  return (
    <div style={{ width: "100%", marginTop: 6 }}>
      <div style={{
        height: 6,
        borderRadius: 3,
        background: "rgba(255,255,255,0.08)",
        overflow: "hidden",
      }}>
        <div style={{
          height: "100%",
          width: `${value}%`,
          background: color,
          borderRadius: 3,
          transition: "width 1s cubic-bezier(0.4,0,0.2,1)",
          boxShadow: `0 0 8px ${color}88`,
        }} />
      </div>
    </div>
  );
}
