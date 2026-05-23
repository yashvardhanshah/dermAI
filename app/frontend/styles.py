import streamlit as st


def inject_global_styles():
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;600;800&family=DM+Sans:wght@300;400;500;600&display=swap');
        /* ── Base & Background ─────────────────────────────────────────── */
        html, body, [data-testid="stAppViewContainer"] {
            background-color: #0d1117 !important;
            color: #e5e7eb !important;
            font-family: 'DM Sans', sans-serif !important;
        }
        [data-testid="stSidebar"] {
            background-color: #0a0e17 !important;
            border-right: 1px solid #1f2937 !important;
        }
        [data-testid="stHeader"] { background-color: transparent !important; }
        .block-container { padding-top: 2rem !important; max-width: 1200px !important; }

        /* ── Hero Section ──────────────────────────────────────────────── */
        .hero-section {
            background: radial-gradient(ellipse at 20% 50%, #0a2440 0%, #0d1117 55%),
                        radial-gradient(ellipse at 80% 20%, #001a2e 0%, transparent 60%);
            border: 1px solid #1f2937;
            border-radius: 20px;
            padding: 4rem 3rem;
            text-align: center;
            position: relative;
            overflow: hidden;
            margin-bottom: 1rem;
        }
        .hero-section::before {
            content: '';
            position: absolute;
            top: -2px; left: -2px; right: -2px; bottom: -2px;
            background: linear-gradient(135deg, #00d4ff22, transparent 40%, #00d4ff11);
            border-radius: 21px;
            z-index: 0;
            pointer-events: none;
        }
        .hero-badge {
            display: inline-block;
            background: linear-gradient(90deg, #00d4ff22, #00d4ff11);
            border: 1px solid #00d4ff44;
            color: #00d4ff;
            font-size: 0.78rem;
            letter-spacing: 1.5px;
            padding: 0.3rem 1rem;
            border-radius: 100px;
            margin-bottom: 1.5rem;
            font-family: 'DM Sans', sans-serif;
        }
        .hero-title {
            font-family: 'Orbitron', sans-serif !important;
            font-size: clamp(2rem, 5vw, 3.4rem) !important;
            font-weight: 800 !important;
            color: #f9fafb !important;
            line-height: 1.15 !important;
            margin-bottom: 1rem !important;
        }
        .hero-title-accent {
            background: linear-gradient(90deg, #00d4ff, #60a5fa);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
        }
        .hero-subtitle {
            color: #9ca3af !important;
            font-size: 1.05rem !important;
            max-width: 600px !important;
            margin: 0 auto 2rem auto !important;
            line-height: 1.7 !important;
        }
        .hero-cta-row {
            display: flex;
            justify-content: center;
            gap: 1rem;
            flex-wrap: wrap;
        }
        .cta-btn-primary {
            background: linear-gradient(135deg, #00d4ff, #0ea5e9);
            color: #0d1117 !important;
            font-weight: 700;
            padding: 0.75rem 2rem;
            border-radius: 10px;
            text-decoration: none !important;
            font-size: 0.95rem;
            letter-spacing: 0.5px;
            transition: all 0.2s ease;
            display: inline-block;
        }
        .cta-btn-primary:hover { opacity: 0.88; transform: translateY(-2px); }
        .cta-btn-secondary {
            background: transparent;
            color: #00d4ff !important;
            font-weight: 600;
            padding: 0.75rem 2rem;
            border-radius: 10px;
            border: 1px solid #00d4ff55;
            text-decoration: none !important;
            font-size: 0.95rem;
            transition: all 0.2s ease;
            display: inline-block;
        }
        .cta-btn-secondary:hover { background: #00d4ff11; transform: translateY(-2px); }

        /* ── Stat Cards ────────────────────────────────────────────────── */
        .stat-card {
            background: linear-gradient(135deg, #111827, #0d1117);
            border: 1px solid #1f2937;
            border-radius: 14px;
            padding: 1.5rem 1rem;
            text-align: center;
            transition: border-color 0.2s;
        }
        .stat-card:hover { border-color: #00d4ff44; }
        .stat-icon { font-size: 1.6rem; margin-bottom: 0.5rem; }
        .stat-value {
            font-family: 'Orbitron', sans-serif;
            font-size: 1.4rem;
            font-weight: 800;
            color: #00d4ff;
            margin-bottom: 0.2rem;
        }
        .stat-label { color: #6b7280; font-size: 0.82rem; }

        /* ── Step Cards ────────────────────────────────────────────────── */
        .step-card {
            background: #111827;
            border: 1px solid #1f2937;
            border-radius: 14px;
            padding: 1.8rem 1.2rem;
            text-align: center;
            height: 100%;
            transition: border-color 0.2s, transform 0.2s;
        }
        .step-card:hover { border-color: #374151; transform: translateY(-4px); }
        .step-number {
            font-family: 'Orbitron', sans-serif;
            font-size: 0.7rem;
            color: #00d4ff;
            letter-spacing: 3px;
            margin-bottom: 0.8rem;
        }
        .step-icon { font-size: 2rem; margin-bottom: 0.8rem; }
        .step-title {
            color: #f9fafb !important;
            font-size: 0.95rem !important;
            font-weight: 600 !important;
            margin-bottom: 0.5rem !important;
        }
        .step-desc { color: #6b7280 !important; font-size: 0.83rem !important; line-height: 1.6 !important; }

        /* ── Feature Cards ─────────────────────────────────────────────── */
        .feature-card {
            background: #111827;
            border: 1px solid #1f2937;
            border-radius: 14px;
            padding: 1.6rem;
            margin-bottom: 1rem;
            transition: border-color 0.2s, transform 0.2s;
            cursor: pointer;
        }
        .feature-card:hover { border-color: #374151; transform: translateY(-3px); }

        /* ── Disease Tag Cloud ─────────────────────────────────────────── */
        .disease-tag-cloud {
            display: flex;
            flex-wrap: wrap;
            gap: 0.5rem;
            justify-content: center;
        }
        .disease-tag {
            background: #111827;
            border: 1px solid #1f2937;
            color: #9ca3af;
            padding: 0.35rem 0.85rem;
            border-radius: 100px;
            font-size: 0.8rem;
            white-space: nowrap;
        }

        /* ── Diagnosis Page ────────────────────────────────────────────── */
        .upload-zone {
            background: linear-gradient(135deg, #111827, #0d1117);
            border: 2px dashed #374151;
            border-radius: 16px;
            padding: 2.5rem;
            text-align: center;
            transition: border-color 0.2s;
        }
        .upload-zone:hover { border-color: #00d4ff44; }
        .result-card {
            background: #111827;
            border: 1px solid #1f2937;
            border-radius: 14px;
            padding: 1.4rem;
            margin-bottom: 1rem;
        }
        .result-top {
            border: 1px solid #00d4ff33;
            background: linear-gradient(135deg, #0a2440, #111827);
        }
        .confidence-bar-bg {
            background: #1f2937;
            border-radius: 100px;
            height: 8px;
            margin-top: 0.5rem;
            overflow: hidden;
        }
        .confidence-bar-fill {
            height: 100%;
            border-radius: 100px;
            background: linear-gradient(90deg, #00d4ff, #0ea5e9);
            transition: width 0.6s ease;
        }
        .warning-card {
            background: linear-gradient(135deg, #1a0a0a, #111827);
            border: 1px solid #dc262644;
            border-radius: 14px;
            padding: 1.2rem 1.5rem;
            margin-top: 1.5rem;
        }

        /* ── Encyclopedia ──────────────────────────────────────────────── */
        .disease-grid-card {
            background: #111827;
            border: 1px solid #1f2937;
            border-radius: 14px;
            padding: 1.4rem;
            margin-bottom: 0.8rem;
            cursor: pointer;
            transition: all 0.2s;
        }
        .disease-grid-card:hover { border-color: #a78bfa55; transform: translateY(-2px); }
        .disease-detail-section {
            background: #111827;
            border: 1px solid #1f2937;
            border-radius: 12px;
            padding: 1.2rem 1.5rem;
            margin-bottom: 1rem;
        }
        .section-header {
            color: #a78bfa;
            font-family: 'Orbitron', sans-serif;
            font-size: 0.75rem;
            letter-spacing: 2px;
            text-transform: uppercase;
            margin-bottom: 0.6rem;
        }

        /* ── Hub Cards ─────────────────────────────────────────────────── */
        .hub-card {
            background: #111827;
            border: 1px solid #1f2937;
            border-radius: 14px;
            padding: 1.8rem;
            margin-bottom: 1rem;
            transition: border-color 0.2s;
        }
        .hub-card:hover { border-color: #34d39944; }

        /* ── About/FAQ ─────────────────────────────────────────────────── */
        .faq-item {
            background: #111827;
            border: 1px solid #1f2937;
            border-radius: 12px;
            padding: 1.2rem 1.5rem;
            margin-bottom: 0.6rem;
        }
        .faq-q {
            color: #00d4ff;
            font-weight: 600;
            margin-bottom: 0.4rem;
            font-size: 0.95rem;
        }
        .faq-a { color: #9ca3af; font-size: 0.88rem; line-height: 1.6; }

        /* ── Streamlit Overrides ───────────────────────────────────────── */
        .stButton > button {
            background: linear-gradient(135deg, #00d4ff, #0ea5e9) !important;
            color: #0d1117 !important;
            font-weight: 700 !important;
            border: none !important;
            border-radius: 10px !important;
            padding: 0.6rem 1.5rem !important;
        }
        .stButton > button:hover { opacity: 0.88 !important; }
        [data-testid="stFileUploader"] {
            background: #111827 !important;
            border: 2px dashed #374151 !important;
            border-radius: 14px !important;
        }
        .stSelectbox > div { background: #111827 !important; border-color: #374151 !important; }
        .stProgress > div > div { background: linear-gradient(90deg, #00d4ff, #0ea5e9) !important; }
        div[data-testid="stExpander"] {
            background: #111827 !important;
            border: 1px solid #1f2937 !important;
            border-radius: 12px !important;
        }
        .streamlit-expanderHeader { color: #e5e7eb !important; }
        .stTabs [data-baseweb="tab"] { color: #9ca3af !important; }
        .stTabs [aria-selected="true"] { color: #00d4ff !important; border-bottom-color: #00d4ff !important; }
        hr { border-color: #1f2937 !important; }
        h1,h2,h3,h4,h5 { color: #f9fafb !important; }

        /* ── Footer ────────────────────────────────────────────────────── */
        .footer {
            text-align: center;
            padding: 2rem;
            border-top: 1px solid #1f2937;
            color: #6b7280;
            font-size: 0.85rem;
        }

        /* ── Sidebar nav links ─────────────────────────────────────────── */
        [data-testid="stSidebarNav"] { display: block; }
        </style>
        """,
        unsafe_allow_html=True,
    )


inject_css = inject_global_styles

def confidence_bar_html(confidence: float, color: str = "#00d4ff") -> str:
    """Returns an HTML confidence bar string for use with st.markdown."""
    percent = round(confidence * 100, 1)
    return f"""
    <div class="confidence-bar-bg">
        <div class="confidence-bar-fill" style="width:{percent}%; background: linear-gradient(90deg, {color}, #0ea5e9);"></div>
    </div>
    <div style="color:#6b7280; font-size:0.8rem; margin-top:0.3rem;">{percent}% confidence</div>
    """