"""
🏠  DermAI — Home page
Entry point: streamlit run app/frontend/Home.py
"""

import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))

import sys, os
sys.path.append(os.path.dirname(__file__))

import streamlit as st
from styles import inject_css

# ── Page config ────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="DermAI — Skin Disease Classifier",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded",
)

inject_css()

# ── Sidebar brand ───────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style="text-align:center;padding:1.5rem 0 1rem;">
        <div style="font-size:2.5rem;">🔬</div>
        <div style="font-family:'Syne',sans-serif;font-weight:800;font-size:1.3rem;
                    color:#00d4ff;letter-spacing:-0.02em;">DermAI</div>
        <div style="font-size:0.75rem;color:#8b949e;margin-top:2px;">
            Skin Disease Classifier
        </div>
    </div>
    <hr style="border-color:#30363d;margin:0 0 1rem;">
    """, unsafe_allow_html=True)

# ── Hero section ────────────────────────────────────────────────────────────────
st.markdown("""
<div style="
    background: linear-gradient(135deg, #0d1117 0%, #0a1929 50%, #0d1117 100%);
    border: 1px solid #30363d;
    border-radius: 24px;
    padding: 4rem 3rem;
    text-align: center;
    position: relative;
    overflow: hidden;
    margin-bottom: 2.5rem;
">
  <!-- Glow orb -->
  <div style="
    position:absolute;top:-60px;left:50%;transform:translateX(-50%);
    width:400px;height:200px;
    background:radial-gradient(ellipse, rgba(0,212,255,0.18) 0%, transparent 70%);
    pointer-events:none;
  "></div>

  <div style="font-size:0.75rem;font-family:'Syne',sans-serif;font-weight:700;
              letter-spacing:0.18em;color:#00d4ff;text-transform:uppercase;margin-bottom:1rem;">
    ✦ AI-Powered Dermatology ✦
  </div>

  <h1 style="font-family:'Syne',sans-serif;font-weight:800;font-size:clamp(2rem,5vw,3.5rem);
             line-height:1.1;color:#e6edf3;margin:0 0 1.2rem;">
    Detect Skin Conditions<br>
    <span style="color:#00d4ff;">Instantly</span> with Deep Learning
  </h1>

  <p style="font-size:1.1rem;color:#8b949e;max-width:580px;margin:0 auto 2.5rem;line-height:1.7;">
    Upload a photo, get a diagnosis in seconds. Powered by a ResNet-34 model trained on
    21 skin conditions — from acne to rare autoimmune disorders.
  </p>

  <div style="display:flex;gap:1rem;justify-content:center;flex-wrap:wrap;">
    <a href="/Diagnosis" target="_self" style="
        display:inline-block;
        background:linear-gradient(135deg,#00d4ff,#0099bb);
        color:#0d1117;font-family:'Syne',sans-serif;font-weight:700;
        padding:0.75rem 2rem;border-radius:12px;text-decoration:none;
        font-size:1rem;letter-spacing:0.03em;
        box-shadow:0 8px 24px rgba(0,212,255,0.3);
        transition:transform 0.2s;
    ">🔬 Analyze Your Skin</a>
    <a href="/Encyclopedia" target="_self" style="
        display:inline-block;
        background:transparent;
        color:#00d4ff;font-family:'Syne',sans-serif;font-weight:700;
        padding:0.75rem 2rem;border-radius:12px;text-decoration:none;
        font-size:1rem;letter-spacing:0.03em;
        border:1px solid #00d4ff;
    ">📖 Disease Encyclopedia</a>
  </div>
</div>
""", unsafe_allow_html=True)

# ── Stats row ───────────────────────────────────────────────────────────────────
c1, c2, c3, c4 = st.columns(4)
stats = [
    ("21", "Skin Conditions", "🧬"),
    ("448×448", "Model Input Size", "📐"),
    ("ResNet-34", "Architecture", "🤖"),
    ("Top-3", "Predictions", "🎯"),
]
for col, (val, label, icon) in zip([c1, c2, c3, c4], stats):
    col.markdown(f"""
    <div class="card" style="text-align:center;padding:1.2rem;">
        <div style="font-size:1.6rem;margin-bottom:0.4rem;">{icon}</div>
        <div style="font-family:'Syne',sans-serif;font-weight:800;font-size:1.4rem;
                    color:#00d4ff;">{val}</div>
        <div style="font-size:0.8rem;color:#8b949e;margin-top:2px;">{label}</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ── Feature cards ───────────────────────────────────────────────────────────────
st.markdown("""
<h2 style="font-family:'Syne',sans-serif;font-weight:700;font-size:1.6rem;
           color:#e6edf3;margin-bottom:1.5rem;">
  Everything you need
</h2>
""", unsafe_allow_html=True)

features = [
    {
        "icon": "🔬",
        "title": "Instant Diagnosis",
        "desc": "Upload any skin photo and receive AI-powered top-3 predictions with confidence scores in under 2 seconds.",
        "link": "/Diagnosis",
        "label": "Try it →",
    },
    {
        "icon": "📖",
        "title": "Disease Encyclopedia",
        "desc": "Detailed profiles for all 21 conditions — symptoms, causes, treatments, and when to see a doctor.",
        "link": "/Encyclopedia",
        "label": "Browse →",
    },
    {
        "icon": "🏥",
        "title": "Dermatology Hub",
        "desc": "Expert articles on sun protection, skincare routines, understanding your skin type, and more.",
        "link": "/Dermatology_Hub",
        "label": "Explore →",
    },
    {
        "icon": "ℹ️",
        "title": "About & FAQ",
        "desc": "Learn how the model was built, its accuracy, limitations, and answers to common questions.",
        "link": "/About_FAQ",
        "label": "Learn →",
    },
]

col1, col2 = st.columns(2)
for i, feat in enumerate(features):
    col = col1 if i % 2 == 0 else col2
    col.markdown(f"""
    <a href="{feat['link']}" target="_self" style="text-decoration:none;">
    <div class="card" style="margin-bottom:1rem;cursor:pointer;">
        <div style="font-size:2rem;margin-bottom:0.6rem;">{feat['icon']}</div>
        <div style="font-family:'Syne',sans-serif;font-weight:700;font-size:1.05rem;
                    color:#e6edf3;margin-bottom:0.5rem;">{feat['title']}</div>
        <p style="color:#8b949e;font-size:0.9rem;line-height:1.6;margin:0 0 0.8rem;">{feat['desc']}</p>
        <span style="color:#00d4ff;font-family:'Syne',sans-serif;font-weight:600;font-size:0.85rem;">
            {feat['label']}
        </span>
    </div>
    </a>
    """, unsafe_allow_html=True)

# ── Disclaimer ──────────────────────────────────────────────────────────────────
st.markdown("<br>", unsafe_allow_html=True)
st.markdown("""
<div style="
    background:rgba(255,69,96,0.08);
    border:1px solid rgba(255,69,96,0.3);
    border-radius:12px;
    padding:1rem 1.4rem;
    display:flex;gap:0.8rem;align-items:flex-start;
">
  <span style="font-size:1.2rem;">⚠️</span>
  <div>
    <strong style="color:#ff4560;font-family:'Syne',sans-serif;">Medical Disclaimer</strong>
    <p style="color:#8b949e;font-size:0.85rem;margin:0.2rem 0 0;line-height:1.6;">
      DermAI is an educational tool and <strong>not a substitute for professional medical advice</strong>.
      Always consult a qualified dermatologist for diagnosis and treatment. Results flagged as
      "Skin Cancer" or "Actinic Keratosis" should be evaluated by a doctor immediately.
    </p>
  </div>
</div>
""", unsafe_allow_html=True)