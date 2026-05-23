"""
🔬  Diagnosis page — upload an image, get AI predictions.
"""
import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import io, requests
import streamlit as st
from PIL import Image

import importlib.util, os
_spec = importlib.util.spec_from_file_location(
    "styles",
    os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "styles.py"))
)
_styles = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_styles)
inject_css = _styles.inject_css
confidence_bar_html = _styles.confidence_bar_html

st.set_page_config(
    page_title="Diagnosis — DermAI",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded",
)
inject_css()

# ── Config ─────────────────────────────────────────────────────────────────────
API_URL = os.getenv("API_URL", "http://127.0.0.1:8000")

# ── Sidebar brand ───────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style="text-align:center;padding:1.5rem 0 1rem;">
        <div style="font-size:2rem;">🔬</div>
        <div style="font-family:'Syne',sans-serif;font-weight:800;font-size:1.2rem;color:#00d4ff;">DermAI</div>
    </div>
    <hr style="border-color:#30363d;margin:0 0 1rem;">
    <p style="font-size:0.8rem;color:#8b949e;padding:0 0.5rem;line-height:1.6;">
        Upload a clear, well-lit photo of the affected skin area for best results.
    </p>
    """, unsafe_allow_html=True)
    st.markdown("**📋 Tips for best results:**")
    tips = [
        "Use natural lighting",
        "Keep the camera steady",
        "Fill the frame with the affected area",
        "Avoid blurry or low-res images",
        "Remove makeup or coverings if possible",
    ]
    for tip in tips:
        st.markdown(f"<span style='color:#8b949e;font-size:0.85rem;'>• {tip}</span>", unsafe_allow_html=True)

# ── Header ──────────────────────────────────────────────────────────────────────
st.markdown("""
<div style="margin-bottom:2rem;">
  <div style="font-size:0.75rem;font-family:'Syne',sans-serif;font-weight:700;
              letter-spacing:0.15em;color:#00d4ff;text-transform:uppercase;margin-bottom:0.5rem;">
    AI Analysis
  </div>
  <h1 style="font-family:'Syne',sans-serif;font-weight:800;font-size:2.2rem;
             color:#e6edf3;margin:0 0 0.5rem;line-height:1.2;">
    Skin Diagnosis
  </h1>
  <p style="color:#8b949e;font-size:1rem;margin:0;">
    Upload a skin photo — our ResNet-34 model returns the top 3 most likely conditions.
  </p>
</div>
""", unsafe_allow_html=True)

# ── Layout: upload left, result right ──────────────────────────────────────────
left, right = st.columns([1, 1], gap="large")

with left:
    st.markdown("""
    <div style="font-family:'Syne',sans-serif;font-weight:600;font-size:0.9rem;
                color:#e6edf3;margin-bottom:0.8rem;letter-spacing:0.03em;">
        📤 Upload Image
    </div>
    """, unsafe_allow_html=True)

    uploaded = st.file_uploader(
        "Drop your image here",
        type=["jpg", "jpeg", "png", "webp"],
        label_visibility="collapsed",
    )

    if uploaded:
        img = Image.open(uploaded)
        st.image(img, caption=f"Uploaded: {uploaded.name}", use_column_width=True)
        st.markdown(f"""
        <div style="background:#161b22;border:1px solid #30363d;border-radius:8px;
                    padding:0.6rem 0.9rem;margin-top:0.5rem;font-size:0.8rem;color:#8b949e;">
            📄 {uploaded.name} &nbsp;|&nbsp;
            📐 {img.size[0]}×{img.size[1]} px &nbsp;|&nbsp;
            💾 {uploaded.size // 1024} KB
        </div>
        """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        analyze = st.button("🔬 Analyze Image", use_container_width=True)
    else:
        # Placeholder box
        st.markdown("""
        <div style="
            border:2px dashed #30363d;border-radius:16px;
            padding:3rem 1rem;text-align:center;color:#8b949e;
        ">
            <div style="font-size:3rem;margin-bottom:0.8rem;">🖼️</div>
            <div style="font-family:'Syne',sans-serif;font-weight:600;">No image uploaded yet</div>
            <div style="font-size:0.85rem;margin-top:0.4rem;">Supports JPG, PNG, WEBP</div>
        </div>
        """, unsafe_allow_html=True)
        analyze = False

with right:
    st.markdown("""
    <div style="font-family:'Syne',sans-serif;font-weight:600;font-size:0.9rem;
                color:#e6edf3;margin-bottom:0.8rem;letter-spacing:0.03em;">
        📊 Results
    </div>
    """, unsafe_allow_html=True)

    if uploaded and analyze:
        with st.spinner("Analyzing... running inference on 448×448 input..."):
            try:
                # Wait for model to be ready
                for i in range(6):
                    try:
                        health = requests.get(f"{API_URL}/health", timeout=5)
                        if health.json().get("model_loaded"):
                            break
                    except:
                        pass
                    if i < 5:
                        st.toast(f"Model warming up... ({i+1}/6)")
                        import time; time.sleep(5)
                
                uploaded.seek(0)
                files = {"file": (uploaded.name, uploaded, uploaded.type)}
                resp = requests.post(f"{API_URL}/predict", files=files, timeout=60)
                resp.raise_for_status()
                data = resp.json()

                top = data["top3"]

                # ── Primary result banner ──────────────────────────────
                primary = top[0]
                is_danger = primary["label"] in ("Skin Cancer", "Actinic Keratosis")
                banner_color = "#ff4560" if is_danger else "#00d4ff"
                bg_color = "rgba(255,69,96,0.08)" if is_danger else "rgba(0,212,255,0.08)"

                st.markdown(f"""
                <div style="
                    background:{bg_color};
                    border:1px solid {banner_color};
                    border-radius:16px;
                    padding:1.5rem;
                    margin-bottom:1.2rem;
                    text-align:center;
                ">
                    <div style="font-size:2rem;margin-bottom:0.4rem;">
                        {'🚨' if is_danger else '✅'}
                    </div>
                    <div style="font-family:'Syne',sans-serif;font-weight:800;
                                font-size:1.3rem;color:{banner_color};margin-bottom:0.3rem;">
                        {primary['friendly_name']}
                    </div>
                    <div style="font-size:0.85rem;color:#8b949e;">
                        Confidence: <strong style="color:{banner_color};">
                        {round(primary['confidence']*100,1)}%</strong>
                    </div>
                    {'<div style="margin-top:0.6rem;font-size:0.8rem;color:#ff4560;font-weight:600;">⚕️ Please consult a dermatologist immediately</div>' if is_danger else ''}
                </div>
                """, unsafe_allow_html=True)

                # ── Top-3 bars ─────────────────────────────────────────
                for pred in top:
                    pct = round(pred["confidence"] * 100, 1)
                    bar = confidence_bar_html(pred["confidence"])
                    st.markdown(f'<div style="margin-bottom:1rem;"><div style="display:flex;justify-content:space-between;margin-bottom:0.3rem;"><span style="color:#e6edf3;font-weight:600;font-size:0.9rem;">{pred["friendly_name"]}</span><span style="color:#00d4ff;font-weight:700;">{pct}%</span></div>{bar}</div>', unsafe_allow_html=True)

                # ── Link to encyclopedia ───────────────────────────────
                enc_slug = primary["label"].replace(" ", "_").replace("/", "_")
                st.markdown(f"""
                <div style="margin-top:1rem;">
                    <a href="/Encyclopedia?disease={enc_slug}" target="_self" style="
                        color:#00d4ff;font-family:'Syne',sans-serif;font-weight:600;
                        font-size:0.9rem;text-decoration:none;
                        border:1px solid #00d4ff;border-radius:8px;
                        padding:0.5rem 1rem;display:inline-block;
                    ">📖 Learn more about {primary['friendly_name']} →</a>
                </div>
                """, unsafe_allow_html=True)

            except requests.exceptions.ConnectionError:
                st.error("❌ Cannot connect to the backend API. Is FastAPI running?")
            except requests.exceptions.Timeout:
                st.error("⏱️ The request timed out. Try a smaller image.")
            except Exception as e:
                st.error(f"❌ An error occurred: {e}")

    elif not uploaded:
        st.markdown("""
        <div style="
            border:1px solid #30363d;border-radius:16px;
            padding:3rem 1rem;text-align:center;color:#8b949e;
            height:100%;
        ">
            <div style="font-size:3rem;margin-bottom:0.8rem;">📊</div>
            <div style="font-family:'Syne',sans-serif;font-weight:600;">
                Results will appear here
            </div>
            <div style="font-size:0.85rem;margin-top:0.4rem;">
                Upload an image and click Analyze
            </div>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div style="
            border:1px dashed #30363d;border-radius:16px;
            padding:3rem 1rem;text-align:center;color:#8b949e;
        ">
            <div style="font-size:3rem;margin-bottom:0.8rem;">⬆️</div>
            <div style="font-family:'Syne',sans-serif;font-weight:600;">
                Click "Analyze Image" to run inference
            </div>
        </div>
        """, unsafe_allow_html=True)

# ── Bottom disclaimer ───────────────────────────────────────────────────────────
st.markdown("<br>", unsafe_allow_html=True)
st.markdown("""
<div style="
    background:rgba(255,69,96,0.06);border:1px solid rgba(255,69,96,0.25);
    border-radius:10px;padding:0.8rem 1.2rem;
    display:flex;gap:0.6rem;align-items:flex-start;
">
  <span>⚠️</span>
  <span style="color:#8b949e;font-size:0.82rem;line-height:1.6;">
    <strong style="color:#ff4560;">Medical disclaimer:</strong>
    DermAI is for educational purposes only and should not replace a professional medical diagnosis.
    Consult a licensed dermatologist for any skin concerns.
  </span>
</div>
""", unsafe_allow_html=True)