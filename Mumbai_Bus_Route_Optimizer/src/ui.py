"""Shared Streamlit UI helpers: theme CSS, cards, cached data loading, stop pickers."""
from __future__ import annotations

import html

import streamlit as st

from . import config
from .data_loader import DatasetError
from .pipeline import load_processed, processed_is_fresh, run_pipeline
from .route_planner import Network

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@500;600;700&family=Inter:wght@400;500;600&display=swap');
:root { --navy:#070f1f; --panel:#0f1d36; --panel2:#132545; --line:#1e3a66; --cyan:#22d3ee;
        --blue:#3b82f6; --muted:#94a3b8; --text:#e2e8f0; }
html, body, [class*="css"], .stMarkdown, p, li, label { font-family: 'Inter', system-ui, sans-serif; }
h1, h2, h3, h4 { font-family: 'Space Grotesk', 'Inter', sans-serif !important; letter-spacing:-0.01em; }
.stApp { background: radial-gradient(1200px 600px at 85% -10%, rgba(34,211,238,0.10), transparent 60%),
                     radial-gradient(900px 500px at -10% 10%, rgba(59,130,246,0.10), transparent 60%), var(--navy); }
section[data-testid="stSidebar"] { background: linear-gradient(180deg,#0b1730 0%,#081226 100%);
                                    border-right:1px solid var(--line); }
.block-container { padding-top: 2.2rem; max-width: 1400px; }
.rr-hero { padding: 26px 30px; border-radius: 18px; border:1px solid var(--line);
           background: linear-gradient(135deg, rgba(34,211,238,0.12), rgba(59,130,246,0.08) 45%, rgba(15,29,54,0.6));
           margin-bottom: 18px; position:relative; overflow:hidden; }
.rr-hero:after { content:""; position:absolute; right:-60px; top:-60px; width:240px; height:240px; border-radius:50%;
                 background: radial-gradient(circle, rgba(34,211,238,0.25), transparent 70%); }
.rr-hero .eyebrow { color: var(--cyan); font-size: 12px; letter-spacing: .18em; text-transform: uppercase; font-weight:600; }
.rr-hero h1 { margin: 6px 0 6px 0; font-size: 34px; color: #f8fafc; }
.rr-hero p { color: var(--muted); margin:0; font-size: 15px; max-width: 900px; }
.rr-card { background: linear-gradient(180deg, var(--panel2), var(--panel)); border:1px solid var(--line);
           border-radius: 14px; padding: 16px 18px; height: 100%; transition: transform .18s ease, border-color .18s ease; }
.rr-card:hover { transform: translateY(-2px); border-color: rgba(34,211,238,0.55); }
.rr-card .k { color: var(--muted); font-size: 12px; text-transform: uppercase; letter-spacing: .08em; }
.rr-card .v { color: #f8fafc; font-size: 28px; font-weight: 700; font-family:'Space Grotesk',sans-serif; margin-top:4px; }
.rr-card .s { color: var(--cyan); font-size: 12px; margin-top: 2px; }
.rr-pill { display:inline-block; padding: 3px 10px; border-radius: 999px; font-size: 12px; font-weight:600;
           border:1px solid var(--line); background: rgba(34,211,238,0.08); color: var(--cyan); margin: 2px 4px 2px 0; }
.rr-pill.ok { color:#34d399; background: rgba(52,211,153,0.10); border-color: rgba(52,211,153,0.35); }
.rr-pill.warn { color:#fbbf24; background: rgba(251,191,36,0.10); border-color: rgba(251,191,36,0.35); }
.rr-pill.bad { color:#f87171; background: rgba(248,113,113,0.10); border-color: rgba(248,113,113,0.35); }
.rr-note { border-left: 3px solid var(--cyan); background: rgba(34,211,238,0.06); padding: 10px 14px;
           border-radius: 0 10px 10px 0; color: #cbd5e1; font-size: 14px; margin: 8px 0 14px 0; }
.rr-leg { display:flex; gap:14px; align-items:flex-start; padding: 10px 0; border-bottom: 1px dashed var(--line); }
.rr-leg .dot { width: 34px; height: 34px; border-radius: 10px; display:flex; align-items:center; justify-content:center;
               font-weight:700; font-size: 13px; color:#04111f; flex-shrink:0; }
.rr-leg .t { color:#f1f5f9; font-weight:600; }
.rr-leg .m { color: var(--muted); font-size: 13px; }
.rr-step { background: var(--panel); border:1px solid var(--line); border-radius: 12px; padding: 12px 14px; }
.rr-queue span { display:inline-block; background: #0b2a3f; border:1px solid #155e75; color:#a5f3fc; border-radius:8px;
                 padding: 2px 8px; margin: 2px; font-size: 12px; }
div[data-testid="stMetric"] { background: linear-gradient(180deg, var(--panel2), var(--panel)); border:1px solid var(--line);
                              border-radius: 12px; padding: 10px 14px; }
div[data-testid="stMetricValue"] { font-family: 'Space Grotesk', sans-serif; }
.stTabs [data-baseweb="tab-list"] { gap: 6px; }
.stTabs [data-baseweb="tab"] { background: var(--panel); border-radius: 10px 10px 0 0; padding: 8px 14px; }
.stButton > button, .stLinkButton > a { border-radius: 10px; border: 1px solid var(--line); transition: all .15s ease; }
.stButton > button:hover { border-color: var(--cyan); color: var(--cyan); }
.rr-brand { font-family:'Space Grotesk',sans-serif; font-size: 22px; font-weight:700; color:#f8fafc; }
.rr-brand b { color: var(--cyan); }
.rr-sub { color: var(--muted); font-size: 12px; margin-top:-4px; }
</style>
"""


def inject_css():
    st.markdown(CSS, unsafe_allow_html=True)


def hero(eyebrow: str, title: str, subtitle: str):
    st.markdown(
        f"<div class='rr-hero'><div class='eyebrow'>{html.escape(eyebrow)}</div>"
        f"<h1>{html.escape(title)}</h1><p>{subtitle}</p></div>", unsafe_allow_html=True)


def card(label: str, value, sub: str = ""):
    v = "Not available in dataset" if value is None else value
    size = " style='font-size:16px'" if value is None else ""
    st.markdown(f"<div class='rr-card'><div class='k'>{html.escape(label)}</div>"
                f"<div class='v'{size}>{v}</div><div class='s'>{sub}</div></div>", unsafe_allow_html=True)


def note(text: str):
    st.markdown(f"<div class='rr-note'>{text}</div>", unsafe_allow_html=True)


def pill(text: str, kind: str = ""):
    return f"<span class='rr-pill {kind}'>{html.escape(text)}</span>"


def fmt(v, digits=2, suffix=""):
    if v is None:
        return "—"
    if isinstance(v, float):
        return f"{v:,.{digits}f}{suffix}"
    if isinstance(v, int):
        return f"{v:,}{suffix}"
    return f"{v}{suffix}"


# ------------------------------------------------------------------ data access
@st.cache_resource(show_spinner=False)
def _load_network_cached(fingerprint: str) -> Network:
    return Network(load_processed())


def get_network() -> Network:
    """Load (and if necessary build) the processed network exactly once."""
    try:
        if not processed_is_fresh():
            with st.status("Processing datasets for the first time (about 30 s)…", expanded=True) as box:
                run_pipeline(log=lambda m: box.write(m))
                box.update(label="Datasets processed and cached.", state="complete")
            _load_network_cached.clear()
    except DatasetError as exc:
        st.error(f"**Dataset problem:** {exc}")
        st.info("Place the GTFS ZIP in `data/gtfs/` and the OpenCity KML in `data/opencity/`, "
                "then reload the page. See README → *Dataset placement*.")
        st.stop()
    meta_fp = (config.PROCESSED_DIR / "meta.json").stat().st_mtime
    return _load_network_cached(str(meta_fp))


# ------------------------------------------------------------------ stop pickers
def stop_picker(net: Network, key: str, label: str, default_name: str | None = None) -> list[str]:
    """Select a stop group (all same-name bays within 300 m) or one exact stop."""
    labels = net.groups["label"].tolist()
    ids = net.groups["group_id"].tolist()
    state_key = f"sel_{key}"
    if state_key not in st.session_state:
        idx = 0
        if default_name:
            hits = net.groups.index[net.groups["name"].str.lower() == default_name.lower()]
            if len(hits):
                idx = int(hits[0])
        st.session_state[state_key] = ids[idx]
    cur = st.session_state[state_key]
    cur_idx = ids.index(cur) if cur in ids else 0
    choice = st.selectbox(label, range(len(labels)), index=cur_idx, format_func=lambda i: labels[i],
                          key=f"box_{key}", help="Type to search. Stops with the same name within 300 m "
                                                 "(e.g. both sides of a road) form one group.")
    st.session_state[state_key] = ids[choice]
    stop_ids = net.group_stops(ids[choice])
    if len(stop_ids) > 1:
        opts = ["All bays in this group (multi-source search)"] + stop_ids
        def _fmt(x):
            if x == opts[0]:
                return x
            r = net.stop_index.loc[x]
            return f"{x} · routes {r.route_names or '—'}"
        exact = st.selectbox(f"{label} — specific bay", opts, key=f"bay_{key}", format_func=_fmt)
        if exact != opts[0]:
            return [exact]
    return stop_ids


def set_group(key: str, group_id: str):
    st.session_state[f"sel_{key}"] = group_id
    for k in (f"box_{key}", f"bay_{key}"):
        st.session_state.pop(k, None)


def sidebar_settings() -> dict:
    """Global graph options shared by all pages (stored in session_state)."""
    with st.sidebar:
        st.markdown("---")
        st.markdown("**Graph options**")
        walk = st.toggle("Walking transfers", key="opt_walk", value=st.session_state.get("opt_walk", False),
                         help="Adds explicit, labelled walking edges between nearby stops. OFF = only "
                              "connections that appear in GTFS trip sequences.")
        radius = config.WALK_DEFAULT_RADIUS_M
        cross = True
        if walk:
            radius = st.slider("Max walk (m)", 50, config.WALK_MAX_RADIUS_M,
                               st.session_state.get("opt_radius", config.WALK_DEFAULT_RADIUS_M), 25, key="opt_radius")
            cross = st.checkbox("Only between different operators", value=st.session_state.get("opt_cross", True),
                                key="opt_cross", help="Recommended: walking is used only to change between "
                                                      "BEST / TMT / NMMT / KDMT / VVMT networks.")
    return {"walk": walk, "radius_m": radius, "cross_operator_only": cross}


def render_legs(net, plan):
    """Journey-style list of bus legs for a plan."""
    if not plan.legs:
        return
    rows = []
    for i, lg in enumerate(plan.legs, start=1):
        if lg.kind == "walk":
            dot = "<div class='dot' style='background:#94a3b8'>🚶</div>"
            title = f"Walk {lg.dist_km * 1000:.0f} m (labelled walking-transfer edge)"
        else:
            labels = list(dict.fromkeys(net.route_label(r) for r in lg.route_ids))
            op = lg.route_ids[0].split("_")[0]
            color = config.OPERATOR_COLORS.get(op, "#22d3ee")
            dot = f"<div class='dot' style='background:{color}'>{i}</div>"
            alt = f" <span class='m'>(also: {', '.join(labels[1:4])})</span>" if len(labels) > 1 else ""
            title = f"Bus {html.escape(labels[0])}{alt}"
        meta = f"{html.escape(net.name(lg.start))} → {html.escape(net.name(lg.end))} · {len(lg.stops) - 1} edge(s)"
        if lg.dist_km is not None:
            meta += f" · {lg.dist_km:.2f} km"
        if lg.time_min is not None:
            meta += f" · ~{lg.time_min:.0f} min scheduled"
        if lg.kind == "bus":
            meta += f"<br><span style='font-size:12px'>{html.escape(net.route_long(lg.route_ids[0]))}</span>"
        rows.append(f"<div class='rr-leg'>{dot}<div><div class='t'>{title}</div><div class='m'>{meta}</div></div></div>")
    st.markdown("".join(rows), unsafe_allow_html=True)
