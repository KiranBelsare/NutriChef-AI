"""
app.py — NutriChef AI | Premium Streamlit Web App
Run: streamlit run app.py
"""

import os
import streamlit as st
from rag_engine import NutriChefRAG
from recipes import RECIPES


# ── Load .env ─────────────────────────────────────────────────────────────────
def load_env():
    env_path = os.path.join(os.path.dirname(__file__), ".env")
    if os.path.exists(env_path):
        with open(env_path) as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith("#") and "=" in line:
                    k, v = line.split("=", 1)
                    os.environ.setdefault(k.strip(), v.strip())

load_env()

# ── Page Config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="NutriChef AI",
    page_icon="🍽️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Premium CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,700;0,900;1,700&family=DM+Sans:wght@300;400;500;600&family=DM+Mono:wght@400;500&display=swap');

:root {
    --cream:    #F5EFE6;
    --charcoal: #1C1917;
    --espresso: #2C1810;
    --saffron:  #E8871A;
    --mint:     #4A7C6F;
    --rose:     #C0614A;
}

html, body, [data-testid="stAppViewContainer"] {
    background: var(--charcoal) !important;
    font-family: 'DM Sans', sans-serif !important;
}
[data-testid="stAppViewContainer"] {
    background:
        radial-gradient(ellipse at 10% 0%,   rgba(232,135,26,0.10) 0%, transparent 50%),
        radial-gradient(ellipse at 90% 100%, rgba(74,124,111,0.08) 0%, transparent 50%),
        #1C1917 !important;
}

#MainMenu, footer, header { visibility: hidden; display: none; }
[data-testid="stDecoration"] { display: none; }
[data-testid="stTextInputRootElement"] button { display: none !important; }
.stDeployButton { display: none !important; }

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #2C1810 0%, #1C1208 100%) !important;
    border-right: 1px solid rgba(232,135,26,0.15) !important;
}
[data-testid="stSidebar"] * { color: var(--cream) !important; }
[data-testid="stSidebar"] .stTextInput input {
    background: rgba(255,255,255,0.07) !important;
    border: 1px solid rgba(232,135,26,0.3) !important;
    color: var(--cream) !important;
    border-radius: 10px !important;
    font-size: 0.85rem !important;
}

/* ── Global text ── */
h1,h2,h3,h4,h5,h6,p,li,span,label,div { color: var(--cream) !important; }

/* ── Hero ── */
.hero {
    background: linear-gradient(135deg, #3D2010 0%, #2C1810 40%, #1C1917 100%);
    border: 1px solid rgba(232,135,26,0.22);
    border-radius: 28px;
    padding: 52px 60px;
    margin-bottom: 28px;
    position: relative;
    overflow: hidden;
}
.hero::before {
    content: '';
    position: absolute; inset: 0;
    background: radial-gradient(ellipse at 15% 50%, rgba(232,135,26,0.08) 0%, transparent 60%);
    pointer-events: none;
}
.hero-eyebrow {
    font-family: 'DM Mono', monospace;
    font-size: 0.72rem;
    text-transform: uppercase;
    letter-spacing: 3px;
    color: var(--saffron) !important;
    margin-bottom: 14px;
    display: flex; align-items: center; gap: 10px;
}
.hero-eyebrow::before { content:''; width:28px; height:2px; background:var(--saffron); display:inline-block; }
.hero-title {
    font-family: 'Playfair Display', serif !important;
    font-size: 3.6rem;
    font-weight: 900;
    color: var(--cream) !important;
    line-height: 1.05;
    margin: 0 0 12px 0;
}
.hero-title em { color: var(--saffron) !important; font-style: italic; }
.hero-sub {
    font-size: 1.05rem;
    color: rgba(245,239,230,0.55) !important;
    font-weight: 300;
    max-width: 520px;
    line-height: 1.65;
}
.hero-emoji {
    position: absolute;
    right: 60px; top: 50%;
    transform: translateY(-50%);
    font-size: 110px;
    opacity: 0.12;
    line-height: 1;
}

/* ── Stats strip ── */
.stats-strip {
    display: flex;
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(232,135,26,0.13);
    border-radius: 18px;
    overflow: hidden;
    margin-bottom: 32px;
}
.stat-box {
    flex: 1; padding: 22px 20px; text-align: center;
    border-right: 1px solid rgba(232,135,26,0.08);
}
.stat-box:last-child { border-right: none; }
.stat-num {
    font-family: 'Playfair Display', serif;
    font-size: 2.1rem; font-weight: 700;
    color: var(--saffron) !important;
    line-height: 1; display: block;
}
.stat-lbl {
    font-size: 0.68rem; text-transform: uppercase;
    letter-spacing: 1.5px;
    color: rgba(245,239,230,0.4) !important;
    margin-top: 5px;
    font-family: 'DM Mono', monospace; display: block;
}

/* ── Input panel ── */
.input-panel {
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(232,135,26,0.16);
    border-radius: 22px;
    padding: 36px;
    margin-bottom: 20px;
}
.panel-heading {
    font-family: 'DM Mono', monospace;
    font-size: 0.68rem; text-transform: uppercase;
    letter-spacing: 2.5px;
    color: var(--saffron) !important;
    margin-bottom: 18px;
    display: flex; align-items: center; gap: 10px;
}
.panel-heading::after { content:''; flex:1; height:1px; background:rgba(232,135,26,0.18); }

/* ── Inputs ── */
.stTextArea textarea {
    background: rgba(255,255,255,0.05) !important;
    border: 1px solid rgba(232,135,26,0.22) !important;
    border-radius: 14px !important;
    color: var(--cream) !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 0.95rem !important;
    line-height: 1.6 !important;
}
.stTextArea textarea:focus {
    border-color: var(--saffron) !important;
    box-shadow: 0 0 0 3px rgba(232,135,26,0.08) !important;
}
.stTextInput input {
    background: rgba(255,255,255,0.05) !important;
    border: 1px solid rgba(232,135,26,0.22) !important;
    border-radius: 12px !important;
    color: var(--cream) !important;
    font-family: 'DM Sans', sans-serif !important;
}
.stTextInput input:focus {
    border-color: var(--saffron) !important;
    box-shadow: 0 0 0 3px rgba(232,135,26,0.08) !important;
}
.stSelectbox > div > div {
    background: rgba(255,255,255,0.05) !important;
    border: 1px solid rgba(232,135,26,0.22) !important;
    border-radius: 12px !important;
}

/* ── Buttons ── */
.stButton > button[kind="primary"] {
    background: linear-gradient(135deg, #E8871A 0%, #C0700F 100%) !important;
    color: #fff !important; border: none !important;
    border-radius: 14px !important;
    font-family: 'DM Sans', sans-serif !important;
    font-weight: 600 !important; font-size: 1rem !important;
    padding: 14px 32px !important;
    box-shadow: 0 6px 28px rgba(232,135,26,0.35) !important;
    transition: all 0.25s !important;
}
.stButton > button[kind="primary"]:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 10px 36px rgba(232,135,26,0.45) !important;
}
.stButton > button {
    background: rgba(255,255,255,0.05) !important;
    color: rgba(245,239,230,0.8) !important;
    border: 1px solid rgba(232,135,26,0.18) !important;
    border-radius: 10px !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 0.82rem !important;
    transition: all 0.2s !important;
}
.stButton > button:hover {
    background: rgba(232,135,26,0.1) !important;
    border-color: var(--saffron) !important;
    color: var(--saffron) !important;
}

/* ── Section title ── */
.sec-title {
    font-family: 'Playfair Display', serif;
    font-size: 1.9rem; font-weight: 700;
    color: var(--cream) !important;
    display: flex; align-items: center; gap: 14px;
    margin: 36px 0 24px;
}
.sec-title::after {
    content: ''; flex: 1; height: 1px;
    background: linear-gradient(90deg, rgba(232,135,26,0.3), transparent);
}

/* ── AI response box ── */
.ai-box {
    background: linear-gradient(135deg, rgba(74,124,111,0.07), rgba(232,135,26,0.04));
    border: 1px solid rgba(74,124,111,0.22);
    border-left: 4px solid var(--mint);
    border-radius: 18px;
    padding: 30px 36px;
    margin: 4px 0 32px;
    font-size: 0.97rem; line-height: 1.8;
    color: rgba(245,239,230,0.88) !important;
}
.ai-label {
    font-family: 'DM Mono', monospace;
    font-size: 0.68rem; text-transform: uppercase;
    letter-spacing: 2px; color: var(--mint) !important;
    margin-bottom: 14px;
    display: flex; align-items: center; gap: 8px;
}
.ai-label::before { content: '◆'; font-size: 8px; }

/* ── Recipe card ── */
.rcard {
    background: linear-gradient(145deg, rgba(44,24,16,0.55), rgba(28,25,23,0.75));
    border: 1px solid rgba(232,135,26,0.16);
    border-radius: 22px; overflow: hidden;
    margin-bottom: 28px;
    transition: border-color 0.3s, box-shadow 0.3s, transform 0.3s;
}
.rcard:hover {
    border-color: rgba(232,135,26,0.38);
    box-shadow: 0 20px 60px rgba(0,0,0,0.35);
    transform: translateY(-3px);
}
.rcard-top {
    padding: 26px 30px 18px;
    border-bottom: 1px solid rgba(232,135,26,0.08);
}
.rcard-name {
    font-family: 'Playfair Display', serif;
    font-size: 1.6rem; font-weight: 700;
    color: var(--cream) !important;
    margin: 0 0 6px; line-height: 1.2;
}
.rcard-meta {
    font-family: 'DM Mono', monospace;
    font-size: 0.75rem;
    color: rgba(245,239,230,0.45) !important;
    letter-spacing: 0.5px;
}
.rcard-body { padding: 20px 30px 26px; }

/* ── Nutrition grid ── */
.n-grid { display: flex; gap: 10px; flex-wrap: wrap; margin: 16px 0; }
.n-cell {
    display: flex; flex-direction: column; align-items: center;
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(255,255,255,0.07);
    border-radius: 14px; padding: 12px 20px; min-width: 84px;
    transition: transform 0.2s, border-color 0.2s;
}
.n-cell:hover { transform: translateY(-2px); border-color: rgba(232,135,26,0.28); }
.n-val { font-family: 'Playfair Display', serif; font-size: 1.4rem; font-weight: 700; line-height: 1; }
.n-lbl { font-size: 0.62rem; text-transform: uppercase; letter-spacing: 1px; margin-top: 4px; font-family: 'DM Mono', monospace; opacity: 0.55; }
.c-cal  .n-val { color: #FF8C69 !important; }
.c-pro  .n-val { color: #4ECDC4 !important; }
.c-fat  .n-val { color: #FFE66D !important; }
.c-carb .n-val { color: #A8E6CF !important; }

/* ── Tags ── */
.tags { display: flex; flex-wrap: wrap; gap: 6px; margin: 10px 0; }
.tag {
    background: rgba(232,135,26,0.09); border: 1px solid rgba(232,135,26,0.18);
    color: rgba(232,135,26,0.8) !important;
    border-radius: 100px; padding: 3px 11px;
    font-size: 0.7rem; letter-spacing: 0.5px; font-family: 'DM Mono', monospace;
}
.tag-h { background: rgba(74,124,111,0.1); border-color: rgba(74,124,111,0.25); color: #7EC8BB !important; }

/* ── Ingredient check ── */
.have    { font-size: 0.88rem; color: #7EC8BB !important; margin: 4px 0; }
.missing { font-size: 0.85rem; color: rgba(245,239,230,0.38) !important; margin: 4px 0; }

/* ── Healthy badge ── */
.hbadge-yes {
    display: inline-block; background: rgba(74,124,111,0.15);
    border: 1px solid rgba(74,124,111,0.3); color: #7EC8BB !important;
    border-radius: 100px; padding: 3px 12px; font-size: 0.75rem;
    font-family: 'DM Mono', monospace; letter-spacing: 0.5px;
}
.hbadge-no {
    display: inline-block; background: rgba(192,97,74,0.12);
    border: 1px solid rgba(192,97,74,0.28); color: #E8947A !important;
    border-radius: 100px; padding: 3px 12px; font-size: 0.75rem;
    font-family: 'DM Mono', monospace; letter-spacing: 0.5px;
}

/* ── Misc ── */
.stSuccess { background: rgba(74,124,111,0.1) !important; border-color: rgba(74,124,111,0.3) !important; }
.stInfo    { background: rgba(232,135,26,0.07) !important; border-color: rgba(232,135,26,0.22) !important; }
.stWarning { background: rgba(192,97,74,0.08) !important; border-color: rgba(192,97,74,0.25) !important; }
[data-testid="stDataFrame"] { border: 1px solid rgba(232,135,26,0.14) !important; border-radius: 16px !important; overflow: hidden !important; }
.streamlit-expanderHeader {
    background: rgba(255,255,255,0.03) !important;
    border: 1px solid rgba(232,135,26,0.13) !important;
    border-radius: 10px !important; color: var(--cream) !important;
    font-family: 'DM Sans', sans-serif !important; font-size: 0.88rem !important;
}
::-webkit-scrollbar { width: 5px; }
::-webkit-scrollbar-track { background: transparent; }
::-webkit-scrollbar-thumb { background: rgba(232,135,26,0.25); border-radius: 3px; }
</style>
""", unsafe_allow_html=True)


# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style='padding:8px 0 20px;'>
        <div style='font-family:"Playfair Display",serif;font-size:1.5rem;font-weight:900;color:#F5EFE6;line-height:1;'>NutriChef</div>
        <div style='font-family:"DM Mono",monospace;font-size:0.65rem;letter-spacing:2px;text-transform:uppercase;color:rgba(232,135,26,0.7);margin-top:4px;'>AI Kitchen Assistant</div>
    </div>
    """, unsafe_allow_html=True)

    api_key = st.text_input(
        "OpenRouter API Key",
        type="password",
        value=os.environ.get("OPENROUTER_API_KEY", ""),
        placeholder="sk-or-...",
    )

    st.markdown("---")

    _veg   = sum(1 for r in RECIPES if "vegetarian" in r["tags"])
    _quick = sum(1 for r in RECIPES if r["time_minutes"] <= 15)
    _hlth  = sum(1 for r in RECIPES if r["healthy"])
    _total = len(RECIPES)

    sidebar_stats = f"""
    <div style='margin-bottom:16px;'>
        <div style='font-family:DM Mono,monospace;font-size:0.65rem;text-transform:uppercase;
                    letter-spacing:2px;color:rgba(232,135,26,0.7);margin-bottom:12px;'>Knowledge Base</div>
        <div style='display:grid;grid-template-columns:1fr 1fr;gap:10px;'>
            <div style='background:rgba(255,255,255,0.04);border:1px solid rgba(232,135,26,0.12);
                        border-radius:12px;padding:14px;text-align:center;'>
                <div style='font-family:Playfair Display,serif;font-size:1.6rem;font-weight:700;color:#E8871A;'>{_total}</div>
                <div style='font-size:0.65rem;opacity:0.5;text-transform:uppercase;letter-spacing:1px;
                            font-family:DM Mono,monospace;margin-top:2px;'>Recipes</div>
            </div>
            <div style='background:rgba(255,255,255,0.04);border:1px solid rgba(232,135,26,0.12);
                        border-radius:12px;padding:14px;text-align:center;'>
                <div style='font-family:Playfair Display,serif;font-size:1.6rem;font-weight:700;color:#4ECDC4;'>{_hlth}</div>
                <div style='font-size:0.65rem;opacity:0.5;text-transform:uppercase;letter-spacing:1px;
                            font-family:DM Mono,monospace;margin-top:2px;'>Healthy</div>
            </div>
            <div style='background:rgba(255,255,255,0.04);border:1px solid rgba(232,135,26,0.12);
                        border-radius:12px;padding:14px;text-align:center;'>
                <div style='font-family:Playfair Display,serif;font-size:1.6rem;font-weight:700;color:#A8E6CF;'>{_veg}</div>
                <div style='font-size:0.65rem;opacity:0.5;text-transform:uppercase;letter-spacing:1px;
                            font-family:DM Mono,monospace;margin-top:2px;'>Veg</div>
            </div>
            <div style='background:rgba(255,255,255,0.04);border:1px solid rgba(232,135,26,0.12);
                        border-radius:12px;padding:14px;text-align:center;'>
                <div style='font-family:Playfair Display,serif;font-size:1.6rem;font-weight:700;color:#FF8C69;'>{_quick}</div>
                <div style='font-size:0.65rem;opacity:0.5;text-transform:uppercase;letter-spacing:1px;
                            font-family:DM Mono,monospace;margin-top:2px;'>Quick</div>
            </div>
        </div>
    </div>
    """
    st.markdown(sidebar_stats, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("""
    <div style='font-family:"DM Mono",monospace;font-size:0.65rem;text-transform:uppercase;letter-spacing:2px;color:rgba(232,135,26,0.7);margin-bottom:12px;'>RAG Pipeline</div>
    <div style='font-size:0.82rem;color:rgba(245,239,230,0.6);line-height:2.2;'>
    1 — Recipes embedded into FAISS<br>
    2 — Your inputs → query vector<br>
    3 — ANN search → top 3 recipes<br>
    4 — Context injected into prompt<br>
    5 — OpenRouter LLM generates response
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("""
    <div style='font-size:0.75rem;color:rgba(245,239,230,0.35);font-family:"DM Mono",monospace;line-height:1.8;'>
    FAISS · sentence-transformers<br>
    OpenRouter · openrouter/free<br>
    Streamlit · Python 3.10+
    </div>
    """, unsafe_allow_html=True)


# ── Auth Check ────────────────────────────────────────────────────────────────
if not api_key or not api_key.strip().startswith("sk-or-"):
    st.markdown("""
    <div class='hero'>
        <div class='hero-eyebrow'>ALTA Fellowship · Final Major Project</div>
        <div class='hero-title'>Your Personal<br><em>Indian Kitchen</em><br>Assistant</div>
        <div class='hero-sub'>Tell NutriChef what ingredients you have, how much time you have, and your health goal — get AI-powered recipe recommendations with full nutrition data.</div>
        <div class='hero-emoji'>🍽️</div>
    </div>
    """, unsafe_allow_html=True)
    st.info("👈 Enter your OpenRouter API key in the sidebar to get started.")
    st.stop()


# ── Load Engine ───────────────────────────────────────────────────────────────
@st.cache_resource(show_spinner="🔄 Loading NutriChef AI — building FAISS recipe index...")
def get_engine(key):
    engine = NutriChefRAG(key)
    engine.ingest(RECIPES)
    return engine

engine = get_engine(api_key.strip())


# ── Hero ──────────────────────────────────────────────────────────────────────
veg_c   = sum(1 for r in RECIPES if "vegetarian" in r["tags"])
quick_c = sum(1 for r in RECIPES if r["time_minutes"] <= 15)
healthy = sum(1 for r in RECIPES if r["healthy"])

st.markdown("""
<div class='hero'>
    <div class='hero-eyebrow'>ALTA Fellowship · Final Major Project · RAG-Powered</div>
    <div class='hero-title'>NutriChef <em>AI</em></div>
    <div class='hero-sub'>Tell it what's in your kitchen. Get personalised Indian recipes with calories, protein, fat and carb breakdowns — grounded in real recipe data, not hallucinated guesswork.</div>
    <div class='hero-emoji'>🍽️</div>
</div>
""", unsafe_allow_html=True)

st.markdown(f"""
<div class='stats-strip'>
    <div class='stat-box'><span class='stat-num'>{len(RECIPES)}</span><span class='stat-lbl'>Recipes Indexed</span></div>
    <div class='stat-box'><span class='stat-num'>{engine.index.ntotal}</span><span class='stat-lbl'>FAISS Vectors</span></div>
    <div class='stat-box'><span class='stat-num'>{healthy}</span><span class='stat-lbl'>Healthy Choices</span></div>
    <div class='stat-box'><span class='stat-num'>{quick_c}</span><span class='stat-lbl'>Under 15 Mins</span></div>
    <div class='stat-box'><span class='stat-num'>3</span><span class='stat-lbl'>Chunks Retrieved</span></div>
</div>
""", unsafe_allow_html=True)


# ── Input Panel ───────────────────────────────────────────────────────────────
st.markdown("<div style='font-family:DM Mono,monospace;font-size:0.68rem;text-transform:uppercase;letter-spacing:2.5px;color:#E8871A;margin:0 0 14px 0;border-bottom:1px solid rgba(232,135,26,0.18);padding-bottom:10px;'>What&#39;s in your kitchen?</div>", unsafe_allow_html=True)

col1, col2 = st.columns([3, 2])
with col1:
    ingredients_input = st.text_area(
        "Ingredients",
        placeholder="e.g.  eggs, onion, tomato, paneer, bread, milk, banana, dal...",
        height=110,
        label_visibility="collapsed",
    )
with col2:
    time_limit = st.select_slider(
        "Time available",
        options=[5, 10, 15, 20, 25, 30, 45, 60],
        value=20,
        format_func=lambda x: f"⏱  {x} minutes",
    )
    goal = st.selectbox(
        "Your goal",
        options=[
            "🥗  Healthy & Nutritious",
            "💪  High Protein",
            "⚖️  Weight Loss / Low Calorie",
            "⚡  Quick & Easy",
            "🛋️  Comfort Food / Indulgent",
            "🏃  High Energy / Pre-Workout",
            "🌿  Light Meal / Easy to Digest",
        ],
    )

extra = st.text_input(
    "Any extra preferences? (optional)",
    placeholder="e.g.  no spice, vegetarian only, avoid dairy, gluten-free...",
)


# ── Quick Examples ─────────────────────────────────────────────────────────────
st.markdown("""
<div style='margin:4px 0 8px;font-size:0.72rem;opacity:0.45;font-family:"DM Mono",monospace;
letter-spacing:1.5px;text-transform:uppercase;'>Try an example</div>
""", unsafe_allow_html=True)

ex_cols = st.columns(4)
examples = [
    ("🥚  Eggs + Bread",   "eggs, bread, butter, onion, tomato"),
    ("🫘  Dal + Rice",      "toor dal, rice, onion, tomato, garlic, ginger"),
    ("🍌  Banana Smoothie", "banana, milk, oats, peanut butter, honey"),
    ("🧀  Paneer Special",  "paneer, onion, tomato, capsicum, spices, oil"),
]
for i, (label, ing) in enumerate(examples):
    if ex_cols[i].button(label, use_container_width=True):
        st.session_state["ex_ing"] = ing

if "ex_ing" in st.session_state:
    ingredients_input = st.session_state["ex_ing"]

st.markdown("<div style='margin-top:20px;'>", unsafe_allow_html=True)
go = st.button("🍳  Find My Recipes", type="primary", use_container_width=True)
st.markdown("</div>", unsafe_allow_html=True)


# ── Results ───────────────────────────────────────────────────────────────────
if go:
    if not ingredients_input.strip():
        st.warning("Please enter at least one ingredient!")
        st.stop()

    ingredients = [i.strip().lower() for i in ingredients_input.split(",") if i.strip()]

    with st.spinner("Searching FAISS index and generating personalised recommendations..."):
        result = engine.generate(
            ingredients=ingredients,
            time_limit=time_limit,
            goal=goal,
            extra=extra,
        )

    # ── AI Response ──────────────────────────────────────────────────────────
    st.markdown("<div class='sec-title'>🤖 NutriChef Says</div>", unsafe_allow_html=True)
    st.markdown("<p style='font-family:DM Mono,monospace;font-size:0.68rem;text-transform:uppercase;letter-spacing:2px;color:#4A7C6F;margin-bottom:8px;'>◆ &nbsp;AI Response — grounded in recipe knowledge base · openrouter/free</p>", unsafe_allow_html=True)
    st.markdown(result['ai_response'])

    # ── Recipe Cards ─────────────────────────────────────────────────────────
    st.markdown("<div class='sec-title'>📋 Matched Recipes</div>", unsafe_allow_html=True)

    for recipe in result["recipes"]:
        img_q   = recipe["image_query"].replace(" ", "%20")
        # Map each recipe to a specific reliable Unsplash photo ID
        food_images = {
            "masala omelette":              "https://images.unsplash.com/photo-1510693206972-df098062cb71?w=600&h=400&fit=crop",
            "dal tadka":                    "https://images.unsplash.com/photo-1546833999-b9f581a1996d?w=600&h=400&fit=crop",
            "paneer bhurji":                "https://images.unsplash.com/photo-1631452180539-96aca7d48617?w=600&h=400&fit=crop",
            "aloo poha":                    "https://images.unsplash.com/photo-1585937421612-70a008356fbe?w=600&h=400&fit=crop",
            "egg fried rice":               "https://images.unsplash.com/photo-1603133872878-684f208fb84b?w=600&h=400&fit=crop",
            "banana oats protein smoothie": "https://images.unsplash.com/photo-1553530666-ba11a7da3888?w=600&h=400&fit=crop",
            "rajma chawal":                 "https://images.unsplash.com/photo-1546833999-b9f581a1996d?w=600&h=400&fit=crop",
            "bread upma":                   "https://images.unsplash.com/photo-1585937421612-70a008356fbe?w=600&h=400&fit=crop",
            "moong dal chilla":             "https://images.unsplash.com/photo-1574894709920-11b28e7367e3?w=600&h=400&fit=crop",
            "loaded masala maggi":          "https://images.unsplash.com/photo-1569718212165-3a8278d5f624?w=600&h=400&fit=crop",
            "curd rice":                    "https://images.unsplash.com/photo-1585937421612-70a008356fbe?w=600&h=400&fit=crop",
            "peanut butter banana toast":   "https://images.unsplash.com/photo-1484723091739-30a097e8f929?w=600&h=400&fit=crop",
            "vegetable khichdi":            "https://images.unsplash.com/photo-1546833999-b9f581a1996d?w=600&h=400&fit=crop",
            "sprouts salad":                "https://images.unsplash.com/photo-1512621776951-a57141f2eefd?w=600&h=400&fit=crop",
            "cheesy tomato pasta":          "https://images.unsplash.com/photo-1555949258-eb67b1ef0ceb?w=600&h=400&fit=crop",
            "2-ingredient banana pancakes": "https://images.unsplash.com/photo-1528207776546-365bb710ee93?w=600&h=400&fit=crop",
            "jeera aloo":                   "https://images.unsplash.com/photo-1567188040759-fb8a883dc6d6?w=600&h=400&fit=crop",
            "overnight oats":               "https://images.unsplash.com/photo-1517673408773-b05707ee12e1?w=600&h=400&fit=crop",
            "simple chicken curry":         "https://images.unsplash.com/photo-1565557623262-b51c2513a641?w=600&h=400&fit=crop",
            "protein yogurt bowl":          "https://images.unsplash.com/photo-1488477181946-6428a0291777?w=600&h=400&fit=crop",
            "homemade tomato soup":         "https://images.unsplash.com/photo-1547592166-23ac45744acd?w=600&h=400&fit=crop",
            "mixed veg paratha":            "https://images.unsplash.com/photo-1574894709920-11b28e7367e3?w=600&h=400&fit=crop",
        }
        img_url = food_images.get(recipe['name'].lower(),
            "https://images.unsplash.com/photo-1546069901-ba9599a7e63c?w=600&h=400&fit=crop")

        hbadge = "<span class='hbadge-yes'>💚 Healthy</span>" if recipe["healthy"] else "<span class='hbadge-no'>🍟 Indulgent</span>"

        tags_html = "".join(
            f"<span class='tag tag-h'>{t}</span>"
            if t in ["healthy", "high protein", "low fat", "weight loss", "no cook"]
            else f"<span class='tag'>{t}</span>"
            for t in recipe["tags"]
        )

        user_set   = set(ingredients)
        recipe_set = set(recipe["ingredients"])
        have    = sorted(user_set & recipe_set)
        missing = sorted(recipe_set - user_set)

        have_html    = f"<div class='have'>✓ You have: {', '.join(have)}</div>" if have else ""
        missing_html = f"<div class='missing'>◦ May also need: {', '.join(missing)}</div>" if missing else ""

        st.markdown(f"""
        <div class='rcard'>
            <div style='display:grid;grid-template-columns:280px 1fr;'>
                <img src='{img_url}'
                     style='width:100%;height:100%;object-fit:cover;min-height:230px;display:block;'
                     onerror="this.parentElement.style.gridTemplateColumns='1fr';this.style.display='none';" />
                <div>
                    <div class='rcard-top'>
                        <div style='display:flex;align-items:flex-start;justify-content:space-between;gap:12px;flex-wrap:wrap;'>
                            <div class='rcard-name'>{recipe['name']}</div>
                            {hbadge}
                        </div>
                        <div class='rcard-meta'>⏱ {recipe['time_minutes']} min &nbsp;·&nbsp; 👥 {recipe['servings']} serving(s)</div>
                    </div>
                    <div class='rcard-body'>
                        <div class='n-grid'>
                            <div class='n-cell c-cal'><span class='n-val'>{recipe['calories']}</span><span class='n-lbl'>kcal</span></div>
                            <div class='n-cell c-pro'><span class='n-val'>{recipe['protein_g']}g</span><span class='n-lbl'>protein</span></div>
                            <div class='n-cell c-fat'><span class='n-val'>{recipe['fat_g']}g</span><span class='n-lbl'>fat</span></div>
                            <div class='n-cell c-carb'><span class='n-val'>{recipe['carbs_g']}g</span><span class='n-lbl'>carbs</span></div>
                        </div>
                        <div class='tags'>{tags_html}</div>
                        {have_html}
                        {missing_html}
                    </div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        with st.expander(f"📖 Full Recipe — {recipe['name']}"):
            st.text(recipe["content"].strip())

    # ── Nutrition Comparison ─────────────────────────────────────────────────
    st.markdown("<div class='sec-title'>📊 Nutrition Comparison</div>", unsafe_allow_html=True)

    import pandas as pd
    df = pd.DataFrame([{
        "Recipe":      r["name"],
        "Calories":    r["calories"],
        "Protein (g)": r["protein_g"],
        "Fat (g)":     r["fat_g"],
        "Carbs (g)":   r["carbs_g"],
        "Time (min)":  r["time_minutes"],
        "Healthy":     "Yes" if r["healthy"] else "No",
    } for r in result["recipes"]])

    st.dataframe(df, use_container_width=True, hide_index=True)
    st.bar_chart(
        df.set_index("Recipe")[["Calories", "Protein (g)", "Carbs (g)", "Fat (g)"]],
        color=["#FF8C69", "#4ECDC4", "#A8E6CF", "#FFE66D"],
    )

    # Save history
    if "history" not in st.session_state:
        st.session_state.history = []
    st.session_state.history.append({
        "ingredients": ingredients,
        "goal":    goal,
        "time":    time_limit,
        "recipes": [r["name"] for r in result["recipes"]],
    })


# ── History ───────────────────────────────────────────────────────────────────
if "history" in st.session_state and st.session_state.history:
    with st.expander("🕐 Recent Searches"):
        for i, h in enumerate(reversed(st.session_state.history[-5:]), 1):
            ing_str = ", ".join(h["ingredients"][:3]) + ("..." if len(h["ingredients"]) > 3 else "")
            goal_str = h["goal"].split("  ")[-1]
            rec_str  = ", ".join(h["recipes"])
            st.markdown(
                f"<span style='font-family:\"DM Mono\",monospace;font-size:0.78rem;'>"
                f"<span style='opacity:0.4;'>{i}.</span> "
                f"<b style='color:#F5EFE6;'>{ing_str}</b> "
                f"<span style='opacity:0.4;'>·</span> {goal_str} "
                f"<span style='opacity:0.4;'>·</span> {h['time']}min "
                f"<span style='opacity:0.4;'>→</span> "
                f"<span style='color:#E8871A;'>{rec_str}</span></span>",
                unsafe_allow_html=True,
            )
