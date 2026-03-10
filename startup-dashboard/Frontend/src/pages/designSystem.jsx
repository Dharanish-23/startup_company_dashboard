// ─────────────────────────────────────────────────────────────
//  Global Design System  ·  startup-dashboard
// ─────────────────────────────────────────────────────────────
export const G = {
  darkGreen:   "#1f4d3a",
  forestGreen: "#2e5c47",
  emerald:     "#3d7456",
  jade:        "#4d8c65",
  mint:        "#66a182",
  sage:        "#80b69f",
  lightGreen:  "#a8d5ba",
  paleGreen:   "#c8e6d3",
  bg:          "#f4f8f5",
};

export const GRAD = [
  `linear-gradient(145deg,${G.darkGreen},${G.forestGreen})`,
  `linear-gradient(145deg,${G.forestGreen},${G.emerald})`,
  `linear-gradient(145deg,${G.emerald},${G.jade})`,
  `linear-gradient(145deg,${G.jade},${G.mint})`,
];

// ── Shared stat-card (compact, gradient, hover lift) ──────────
export function StatCard({ label, value, sub, icon, gradIndex = 0 }) {
  return (
    <div style={{
      background: GRAD[gradIndex % 4], borderRadius: 14, color:"#fff",
      position:"relative", overflow:"hidden",
      boxShadow:"0 2px 14px rgba(0,0,0,0.13)",
      transition:"transform .2s,box-shadow .2s", cursor:"default",
    }}
      onMouseEnter={e=>{ e.currentTarget.style.transform="translateY(-4px)"; e.currentTarget.style.boxShadow="0 7px 22px rgba(0,0,0,0.2)"; }}
      onMouseLeave={e=>{ e.currentTarget.style.transform="translateY(0)";   e.currentTarget.style.boxShadow="0 2px 14px rgba(0,0,0,0.13)"; }}
    >
      <div style={{ position:"absolute", top:-18, right:-18, width:68, height:68, borderRadius:"50%", background:"rgba(255,255,255,0.08)" }}/>
      <div style={{ padding:"13px 16px", position:"relative" }}>
        {/* row 1 */}
        <div style={{ display:"flex", justifyContent:"space-between", alignItems:"flex-start", marginBottom:8 }}>
          <span style={{ fontSize:"0.65rem", fontWeight:700, letterSpacing:0.6, textTransform:"uppercase", opacity:0.85, lineHeight:1.3, maxWidth:"66%" }}>
            {label}
          </span>
          {icon && (
            <div style={{ background:"rgba(255,255,255,0.18)", borderRadius:8, padding:"4px 5px", display:"flex", alignItems:"center", flexShrink:0 }}>
              {icon}
            </div>
          )}
        </div>
        {/* value */}
        <div style={{ fontSize:"1.75rem", fontWeight:800, lineHeight:1, letterSpacing:-0.5, marginBottom:8 }}>
          {value}
        </div>
        {/* sub */}
        <div style={{ fontSize:"0.7rem", opacity:0.82, whiteSpace:"nowrap", overflow:"hidden", textOverflow:"ellipsis" }}>
          {sub}
        </div>
      </div>
    </div>
  );
}

// ── White section card ────────────────────────────────────────
export const cardSx = {
  borderRadius: 3,
  boxShadow: "0 2px 10px rgba(0,0,0,0.06)",
  border: "1px solid rgba(0,0,0,0.05)",
};

// ── Table head row ────────────────────────────────────────────
export const thSx = {
  bgcolor: G.paleGreen,
  "& .MuiTableCell-head": {
    color: G.darkGreen, fontWeight: 700, fontSize: "0.78rem",
    letterSpacing: 0.3, py: 1.4,
    borderBottom: `2px solid ${G.lightGreen}`,
  },
};

// ── Table body row ────────────────────────────────────────────
export const trSx = {
  transition: "background .14s",
  "&:hover": { bgcolor: "#f2f8f4" },
  "& .MuiTableCell-body": { py: 1.1, fontSize: "0.83rem" },
};

// ── Priority chip colour ──────────────────────────────────────
export const priorityColor = p => ({
  Critical:{ bg:"#fce4ec", color:"#b71c1c" },
  High:    { bg:"#fff3e0", color:"#e65100" },
  Medium:  { bg:"#e8f5e9", color:"#2e7d32" },
  Low:     { bg:"#e3f2fd", color:"#1565c0" },
}[p]||{ bg:"#f5f5f5", color:"#555" });

// ── Status chip colour ────────────────────────────────────────
export const statusColor = s => ({
  Active:          { bg:"#e8f5e9", color:"#2e7d32" },
  Completed:       { bg:"#e8f5e9", color:"#2e7d32" },
  Released:        { bg:"#e8f5e9", color:"#1b5e20" },
  "In Progress":   { bg:"#fff3e0", color:"#e65100" },
  "In Development":{ bg:"#fff3e0", color:"#e65100" },
  Planning:        { bg:"#e3f2fd", color:"#1565c0" },
  Planned:         { bg:"#e3f2fd", color:"#1565c0" },
  Pending:         { bg:"#fff3e0", color:"#e65100" },
  Inactive:        { bg:"#f5f5f5", color:"#757575" },
  Interested:      { bg:"#e8f5e9", color:"#2e7d32" },
  Committed:       { bg:"#e0f2f1", color:"#00695c" },
  Declined:        { bg:"#fce4ec", color:"#b71c1c" },
  Sent:            { bg:"#e8f5e9", color:"#2e7d32" },
  Scheduled:       { bg:"#e3f2fd", color:"#1565c0" },
}[s]||{ bg:"#f5f5f5", color:"#555" });

// ── Inline status/priority pill (no MUI) ─────────────────────
export function Pill({ label, colors }) {
  return (
    <span style={{
      background:colors.bg, color:colors.color,
      borderRadius:20, padding:"2px 10px",
      fontSize:"0.7rem", fontWeight:700, whiteSpace:"nowrap",
      display:"inline-block",
    }}>{label}</span>
  );
}

// ── Page header helper ────────────────────────────────────────
export function PageHeader({ icon, title, sub, action }) {
  return (
    <div style={{ display:"flex", justifyContent:"space-between", alignItems:"center", marginBottom:20 }}>
      <div>
        <div style={{ display:"flex", alignItems:"center", gap:8, marginBottom:2 }}>
          <span style={{ color: G.darkGreen, display:"flex" }}>{icon}</span>
          <span style={{ fontWeight:800, fontSize:"1.25rem", color: G.darkGreen }}>{title}</span>
        </div>
        <span style={{ fontSize:"0.82rem", color:"#888" }}>{sub}</span>
      </div>
      {action}
    </div>
  );
}

// ── Card section header ───────────────────────────────────────
export function SectionHeader({ title, badge, action }) {
  return (
    <div style={{ display:"flex", justifyContent:"space-between", alignItems:"center", marginBottom:14 }}>
      <span style={{ fontWeight:700, fontSize:"0.95rem", color: G.darkGreen }}>{title}</span>
      <div style={{ display:"flex", alignItems:"center", gap:8 }}>
        {badge}
        {action}
      </div>
    </div>
  );
}

// ── Styled add button ─────────────────────────────────────────
export const addBtnSx = {
  bgcolor: G.darkGreen, borderRadius: 2,
  textTransform: "none", fontWeight: 600,
  px: 2.5, boxShadow: "0 3px 10px rgba(31,77,58,0.3)",
  "&:hover": { bgcolor: G.forestGreen },
};

// ── Dialog title bar ──────────────────────────────────────────
export const dlgTitleSx = {
  bgcolor: G.darkGreen, color: "#fff", fontWeight: 700,
};
