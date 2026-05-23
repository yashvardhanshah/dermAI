"""
📖  Disease Encyclopedia — browse all 21 skin conditions.
"""

import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../../..")))

import streamlit as st
import sys, os
sys.path.append(os.path.join(os.path.dirname(__file__), ".."))
import importlib.util, os
_spec = importlib.util.spec_from_file_location(
    "styles",
    os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "styles.py"))
)
_styles = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_styles)
inject_css = _styles.inject_css
confidence_bar_html = _styles.confidence_bar_html

# Pull disease data directly from the data module
import importlib.util
_spec2 = importlib.util.spec_from_file_location(
    "disease_info",
    os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "data", "disease_info.py"))
)
_disease_mod = importlib.util.module_from_spec(_spec2)
_spec2.loader.exec_module(_disease_mod)
DISEASE_INFO = _disease_mod.DISEASE_INFO

st.set_page_config(
    page_title="Encyclopedia — DermAI",
    page_icon="📖",
    layout="wide",
    initial_sidebar_state="expanded",
)
inject_css()

# ── Sidebar ─────────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style="text-align:center;padding:1.5rem 0 1rem;">
        <div style="font-size:2rem;">📖</div>
        <div style="font-family:'Syne',sans-serif;font-weight:800;font-size:1.2rem;color:#00d4ff;">
            Encyclopedia
        </div>
    </div>
    <hr style="border-color:#30363d;margin:0 0 1rem;">
    """, unsafe_allow_html=True)

    search = st.text_input("🔍 Search diseases", placeholder="e.g. acne, fungal...")
    category_filter = st.selectbox(
        "Filter by category",
        ["All", "Fungal", "Viral", "Bacterial", "Inflammatory", "Autoimmune",
         "Pre-cancerous / Cancerous", "Benign Growth", "Other"],
    )
    st.markdown("<hr style='border-color:#30363d;'>", unsafe_allow_html=True)
    st.markdown(f"<div style='color:#8b949e;font-size:0.8rem;'>{len(DISEASE_INFO)} conditions indexed</div>",
                unsafe_allow_html=True)

# ── Header ───────────────────────────────────────────────────────────────────────
st.markdown("""
<div style="margin-bottom:2rem;">
  <div style="font-size:0.75rem;font-family:'Syne',sans-serif;font-weight:700;
              letter-spacing:0.15em;color:#00d4ff;text-transform:uppercase;margin-bottom:0.5rem;">
    Knowledge Base
  </div>
  <h1 style="font-family:'Syne',sans-serif;font-weight:800;font-size:2.2rem;
             color:#e6edf3;margin:0 0 0.5rem;line-height:1.2;">
    Disease Encyclopedia
  </h1>
  <p style="color:#8b949e;font-size:1rem;margin:0;">
    Detailed profiles for all 21 skin conditions the model can detect.
    Click any card for full details.
  </p>
</div>
""", unsafe_allow_html=True)

# ── Category map (for filtering) ────────────────────────────────────────────────
CATEGORY_MAP = {
    "Acne": "Inflammatory",
    "Rosacea": "Inflammatory",
    "Tinea": "Fungal",
    "Candidiasis": "Fungal",
    "Warts": "Viral",
    "Eczema": "Inflammatory",
    "Psoriasis": "Inflammatory",
    "Normal Skin": "Other",
    "Skin Cancer": "Pre-cancerous / Cancerous",
    "Actinic Keratosis": "Pre-cancerous / Cancerous",
    "Benign Tumors": "Benign Growth",
    "Bullous Disorders": "Autoimmune",
    "Drug Eruptions": "Other",
    "Infestations & Bites": "Other",
    "Lichen Disorders": "Inflammatory",
    "Lupus-Related Skin Conditions": "Autoimmune",
    "Moles (Nevi)": "Benign Growth",
    "Seborrheic Keratoses": "Benign Growth",
    "Vascular Tumors": "Benign Growth",
    "Vasculitis": "Autoimmune",
    "Vitiligo": "Autoimmune",
}

SEVERITY_COLORS = {
    "Low": "#06d6a0",
    "Moderate": "#ffd166",
    "High": "#ff4560",
    "Varies": "#4dabf7",
}

# ── Check for URL query param (from Diagnosis page deep-link) ───────────────────
params = st.query_params
selected_from_url = params.get("disease", None)
if selected_from_url:
    selected_from_url = selected_from_url.replace("_", " ")

# ── Session state for selected disease ──────────────────────────────────────────
if "selected_disease" not in st.session_state:
    st.session_state.selected_disease = selected_from_url

# ── Filter diseases ──────────────────────────────────────────────────────────────
def passes_filter(key: str) -> bool:
    if search and search.lower() not in key.lower() and \
       search.lower() not in DISEASE_INFO[key].get("friendly_name", "").lower():
        return False
    if category_filter != "All" and CATEGORY_MAP.get(key, "Other") != category_filter:
        return False
    return True

filtered_keys = [k for k in DISEASE_INFO if passes_filter(k)]

# ── Detail view ──────────────────────────────────────────────────────────────────
def show_detail(key: str):
    info = DISEASE_INFO[key]
    sev = info.get("severity", "Varies")
    sev_color = SEVERITY_COLORS.get(sev, "#4dabf7")
    cat = CATEGORY_MAP.get(key, "Other")

    if st.button("← Back to all diseases", key="back_btn"):
        st.session_state.selected_disease = None
        st.rerun()

    st.markdown(f"""
    <div style="background:#161b22;border:1px solid #30363d;border-radius:20px;
                padding:2rem;margin-bottom:1.5rem;">
        <div style="display:flex;gap:1rem;align-items:flex-start;flex-wrap:wrap;margin-bottom:1rem;">
            <div>
                <div style="display:flex;gap:0.5rem;margin-bottom:0.6rem;flex-wrap:wrap;">
                    <span class="badge badge-cyan">{cat}</span>
                    <span class="badge" style="background:rgba(255,255,255,0.05);
                           color:{sev_color};border:1px solid {sev_color};">
                        ⚡ {sev} severity
                    </span>
                </div>
                <h2 style="font-family:'Syne',sans-serif;font-weight:800;font-size:1.8rem;
                           color:#e6edf3;margin:0 0 0.3rem;">{key}</h2>
                <div style="font-size:1rem;color:#8b949e;">{info.get('friendly_name','')}</div>
            </div>
        </div>
        <p style="color:#c9d1d9;font-size:0.95rem;line-height:1.7;margin:0;">
            {info.get('description','')}
        </p>
    </div>
    """, unsafe_allow_html=True)

    tab1, tab2, tab3, tab4 = st.tabs(["🩺 Symptoms", "🔬 Causes", "💊 Treatment", "👨‍⚕️ When to See a Doctor"])

    with tab1:
        symptoms = info.get("symptoms", [])
        for s in symptoms:
            st.markdown(f"""
            <div style="display:flex;gap:0.6rem;align-items:flex-start;
                        margin-bottom:0.5rem;">
                <span style="color:#00d4ff;margin-top:2px;">▸</span>
                <span style="color:#c9d1d9;font-size:0.9rem;">{s}</span>
            </div>
            """, unsafe_allow_html=True)

    with tab2:
        causes = info.get("causes", [])
        for c in causes:
            st.markdown(f"""
            <div style="display:flex;gap:0.6rem;align-items:flex-start;margin-bottom:0.5rem;">
                <span style="color:#ffd166;margin-top:2px;">▸</span>
                <span style="color:#c9d1d9;font-size:0.9rem;">{c}</span>
            </div>
            """, unsafe_allow_html=True)

    with tab3:
        treatments = info.get("treatments", [])
        for t in treatments:
            st.markdown(f"""
            <div style="display:flex;gap:0.6rem;align-items:flex-start;margin-bottom:0.5rem;">
                <span style="color:#06d6a0;margin-top:2px;">▸</span>
                <span style="color:#c9d1d9;font-size:0.9rem;">{t}</span>
            </div>
            """, unsafe_allow_html=True)

    with tab4:
        urgency = info.get("when_to_see_doctor", "")
        is_urgent = key in ("Skin Cancer", "Actinic Keratosis")
        bg = "rgba(255,69,96,0.08)" if is_urgent else "rgba(0,212,255,0.06)"
        border = "#ff4560" if is_urgent else "#30363d"
        urgent_html = '<div style="color:#ff4560;font-weight:700;margin-bottom:0.5rem;">🚨 Urgent Medical Attention Recommended</div>' if is_urgent else ""
        st.html(f"""
        <div style="background:{bg};border:1px solid {border};border-radius:12px;padding:1.2rem;">
            {urgent_html}
            <div style="color:#c9d1d9;font-size:0.9rem;line-height:1.7;">{urgency}</div>
        </div>
        """)

# ── Grid view ─────────────────────────────────────────────────────────────────────
def show_grid():
    if not filtered_keys:
        st.warning("No diseases match your search/filter.")
        return

    # 3-column grid
    cols = st.columns(3, gap="medium")
    for idx, key in enumerate(filtered_keys):
        info = DISEASE_INFO[key]
        sev = info.get("severity", "Varies")
        sev_color = SEVERITY_COLORS.get(sev, "#4dabf7")
        cat = CATEGORY_MAP.get(key, "Other")
        is_danger = key in ("Skin Cancer", "Actinic Keratosis")
        border_color = "#ff4560" if is_danger else "#30363d"
        icon = info.get("icon", "🔬")

        col = cols[idx % 3]
        with col:
            # Invisible button overlay trick: use markdown card + actual button below
            st.markdown(f"""
            <div style="background:#161b22;border:1px solid {border_color};
                        border-radius:14px;padding:1.2rem;margin-bottom:0.5rem;
                        transition:border-color 0.2s;">
                <div style="font-size:1.8rem;margin-bottom:0.5rem;">{icon}</div>
                <div style="font-family:'Syne',sans-serif;font-weight:700;font-size:0.95rem;
                            color:#e6edf3;margin-bottom:0.3rem;line-height:1.3;">{key}</div>
                <div style="font-size:0.78rem;color:#8b949e;margin-bottom:0.7rem;
                            line-height:1.4;">{info.get('friendly_name','')}</div>
                <div style="display:flex;gap:0.4rem;flex-wrap:wrap;">
                    <span class="badge badge-cyan" style="font-size:0.65rem;">{cat}</span>
                    <span class="badge" style="font-size:0.65rem;background:rgba(255,255,255,0.04);
                           color:{sev_color};border:1px solid {sev_color};">{sev}</span>
                </div>
            </div>
            """, unsafe_allow_html=True)

            if st.button(f"View Details", key=f"card_{key}", use_container_width=True):
                st.session_state.selected_disease = key
                st.rerun()

# ── Render ────────────────────────────────────────────────────────────────────────
if st.session_state.selected_disease and st.session_state.selected_disease in DISEASE_INFO:
    show_detail(st.session_state.selected_disease)
else:
    show_grid()