import streamlit as st
import sys, os

sys.path.append(os.path.join(os.path.dirname(__file__), "..", ".."))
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
    page_title="About & FAQ — DermAI",
    page_icon="ℹ️",
    layout="wide",
    initial_sidebar_state="expanded",
)
inject_css()

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown(
        """
        <div style='text-align:center; padding: 1rem 0 0.5rem 0;'>
            <span style='font-size:2.4rem;'>🔬</span>
            <h2 style='color:#00d4ff; margin:0.3rem 0 0 0; font-family:"Orbitron",sans-serif; font-size:1.1rem; letter-spacing:2px;'>DERMAI</h2>
            <p style='color:#6b7280; font-size:0.75rem; margin:0;'>AI-Powered Skin Analysis</p>
        </div>
        <hr style='border-color:#1f2937; margin: 0.8rem 0;'>
        """,
        unsafe_allow_html=True,
    )
    st.page_link("Home.py", label="🏠 Home")
    st.page_link("pages/1_Diagnosis.py", label="🔬 Diagnosis")
    st.page_link("pages/2_Encyclopedia.py", label="📖 Encyclopedia")
    st.page_link("pages/3_Dermatology_Hub.py", label="🏥 Dermatology Hub")
    st.page_link("pages/4_About_FAQ.py", label="ℹ️ About & FAQ")

# ── Page Header ───────────────────────────────────────────────────────────────
st.markdown(
    """
    <div style='margin-bottom:2rem;'>
        <div style='color:#f59e0b; font-family:"Orbitron",sans-serif; font-size:0.7rem; letter-spacing:3px; margin-bottom:0.5rem;'>ℹ️ ABOUT & FAQ</div>
        <h1 style='font-family:"Orbitron",sans-serif; font-size:2rem; font-weight:800; margin:0; color:#f9fafb;'>About DermAI</h1>
        <p style='color:#6b7280; margin-top:0.5rem;'>How it works, what to expect, and everything else you need to know.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

tab1, tab2, tab3 = st.tabs(["🤖 About the Model", "❓ FAQ", "⚖️ Disclaimer & Ethics"])

# ── TAB 1: About the Model ────────────────────────────────────────────────────
with tab1:
    st.markdown("<div style='height:0.5rem'></div>", unsafe_allow_html=True)

    col1, col2 = st.columns([3, 2])

    with col1:
        st.markdown(
            """
            <div class="faq-item" style="margin-bottom:1.2rem;">
                <div class="faq-q" style="color:#f59e0b; font-size:1rem; margin-bottom:0.6rem;">🧠 The Model</div>
                <div class="faq-a">
                    DermAI uses a <strong style='color:#e5e7eb;'>ResNet34</strong> convolutional neural network fine-tuned
                    using the <strong style='color:#e5e7eb;'>fastai</strong> deep learning library. The model was trained
                    with <strong style='color:#e5e7eb;'>progressive resizing</strong> — starting at 224×224 and scaling
                    up to <strong style='color:#e5e7eb;'>448×448 pixels</strong> — a technique that improves both
                    training speed and final accuracy.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown(
            """
            <div class="faq-item" style="margin-bottom:1.2rem;">
                <div class="faq-q" style="color:#f59e0b; font-size:1rem; margin-bottom:0.6rem;">📊 What It Classifies</div>
                <div class="faq-a">
                    The model classifies skin images into <strong style='color:#e5e7eb;'>21 categories</strong> spanning
                    common conditions like acne, eczema, psoriasis, and vitiligo, as well as more serious conditions
                    like skin cancer, actinic keratosis, and lupus-related rashes. A "Normal Skin" class is included
                    so healthy skin is also recognized.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown(
            """
            <div class="faq-item" style="margin-bottom:1.2rem;">
                <div class="faq-q" style="color:#f59e0b; font-size:1rem; margin-bottom:0.6rem;">⚙️ Inference Pipeline</div>
                <div class="faq-a">
                    When you upload an image:<br><br>
                    1. The image is sent to a <strong style='color:#e5e7eb;'>FastAPI backend</strong> via a POST request.<br>
                    2. It is resized to <strong style='color:#e5e7eb;'>448×448</strong> and normalized using fastai transforms.<br>
                    3. The ResNet34 model runs forward pass inference.<br>
                    4. The top-3 predictions with their confidence percentages are returned.<br>
                    5. The Streamlit frontend renders the results with confidence bars.
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown(
            """
            <div class="faq-item">
                <div class="faq-q" style="color:#f59e0b; font-size:1rem; margin-bottom:0.6rem;">🚀 Tech Stack</div>
                <div class="faq-a">
                    <table style='width:100%; border-collapse:collapse; font-size:0.85rem;'>
                        <tr style='border-bottom:1px solid #1f2937;'>
                            <td style='padding:0.4rem 0; color:#00d4ff; font-weight:600; width:40%;'>Backend</td>
                            <td style='padding:0.4rem 0; color:#9ca3af;'>FastAPI (Python)</td>
                        </tr>
                        <tr style='border-bottom:1px solid #1f2937;'>
                            <td style='padding:0.4rem 0; color:#00d4ff; font-weight:600;'>Frontend</td>
                            <td style='padding:0.4rem 0; color:#9ca3af;'>Streamlit</td>
                        </tr>
                        <tr style='border-bottom:1px solid #1f2937;'>
                            <td style='padding:0.4rem 0; color:#00d4ff; font-weight:600;'>Model Framework</td>
                            <td style='padding:0.4rem 0; color:#9ca3af;'>fastai + PyTorch</td>
                        </tr>
                        <tr style='border-bottom:1px solid #1f2937;'>
                            <td style='padding:0.4rem 0; color:#00d4ff; font-weight:600;'>Architecture</td>
                            <td style='padding:0.4rem 0; color:#9ca3af;'>ResNet34 (fine-tuned)</td>
                        </tr>
                        <tr style='border-bottom:1px solid #1f2937;'>
                            <td style='padding:0.4rem 0; color:#00d4ff; font-weight:600;'>Input Size</td>
                            <td style='padding:0.4rem 0; color:#9ca3af;'>448 × 448 pixels</td>
                        </tr>
                        <tr>
                            <td style='padding:0.4rem 0; color:#00d4ff; font-weight:600;'>Deployment</td>
                            <td style='padding:0.4rem 0; color:#9ca3af;'>Hugging Face Spaces (Docker)</td>
                        </tr>
                    </table>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col2:
        st.markdown(
            """
            <div style='background: linear-gradient(135deg, #111827, #0d1117);
                        border: 1px solid #1f2937; border-radius:16px; padding:1.8rem; text-align:center; margin-bottom:1rem;'>
                <div style='font-size:3rem; margin-bottom:0.8rem;'>🧬</div>
                <div style='font-family:"Orbitron",sans-serif; font-size:0.7rem; color:#f59e0b; letter-spacing:2px; margin-bottom:1rem;'>MODEL SPECS</div>
                <div style='display:flex; flex-direction:column; gap:0.8rem;'>
                    <div style='background:#0d1117; border:1px solid #1f2937; border-radius:8px; padding:0.8rem;'>
                        <div style='color:#00d4ff; font-family:"Orbitron",sans-serif; font-size:1.2rem; font-weight:800;'>21</div>
                        <div style='color:#6b7280; font-size:0.78rem;'>Disease Classes</div>
                    </div>
                    <div style='background:#0d1117; border:1px solid #1f2937; border-radius:8px; padding:0.8rem;'>
                        <div style='color:#00d4ff; font-family:"Orbitron",sans-serif; font-size:1.2rem; font-weight:800;'>448²</div>
                        <div style='color:#6b7280; font-size:0.78rem;'>Input Resolution</div>
                    </div>
                    <div style='background:#0d1117; border:1px solid #1f2937; border-radius:8px; padding:0.8rem;'>
                        <div style='color:#00d4ff; font-family:"Orbitron",sans-serif; font-size:1.2rem; font-weight:800;'>Top-3</div>
                        <div style='color:#6b7280; font-size:0.78rem;'>Predictions Returned</div>
                    </div>
                    <div style='background:#0d1117; border:1px solid #1f2937; border-radius:8px; padding:0.8rem;'>
                        <div style='color:#34d399; font-family:"Orbitron",sans-serif; font-size:0.9rem; font-weight:800;'>ResNet34</div>
                        <div style='color:#6b7280; font-size:0.78rem;'>Architecture</div>
                    </div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        # API endpoints reference
        st.markdown(
            """
            <div style='background:#111827; border:1px solid #1f2937; border-radius:14px; padding:1.5rem;'>
                <div style='color:#00d4ff; font-family:"Orbitron",sans-serif; font-size:0.7rem; letter-spacing:2px; margin-bottom:1rem;'>API ENDPOINTS</div>
                <div style='font-family:monospace; font-size:0.8rem; color:#6b7280; line-height:2;'>
                    <span style='color:#34d399;'>POST</span> /predict<br>
                    <span style='color:#60a5fa;'>GET&nbsp;</span> /diseases<br>
                    <span style='color:#60a5fa;'>GET&nbsp;</span> /disease/{name}<br>
                    <span style='color:#60a5fa;'>GET&nbsp;</span> /health
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

# ── TAB 2: FAQ ────────────────────────────────────────────────────────────────
with tab2:
    st.markdown("<div style='height:0.5rem'></div>", unsafe_allow_html=True)

    faqs = [
        (
            "Is DermAI a substitute for seeing a doctor?",
            "Absolutely not. DermAI is an educational tool built to demonstrate the capabilities of deep learning in dermatology. It is NOT a medical device, NOT FDA-approved, and NOT a substitute for professional medical advice. Always consult a licensed dermatologist for any skin concern.",
        ),
        (
            "What image types work best?",
            "Use clear, well-lit, close-up photos of the affected skin area. JPG and PNG formats are supported. Avoid blurry images, images with heavy shadows, or images where the skin condition is obscured by hair or clothing. The model performs best on images similar to clinical dermatology photographs.",
        ),
        (
            "Why does the model give Top-3 results instead of one answer?",
            "Many skin conditions look visually similar, especially to non-experts and even AI. Returning the top 3 predictions with confidence scores gives a more honest picture of the model's uncertainty and helps you and your doctor consider possibilities rather than anchor on a single diagnosis.",
        ),
        (
            "How was the model trained?",
            "The model is a ResNet34 pre-trained on ImageNet and fine-tuned on a labeled skin disease dataset using the fastai library. Progressive resizing was used — training started at 224×224 pixels and was scaled up to 448×448 — a technique that improves accuracy on fine-grained visual tasks.",
        ),
        (
            "What does the confidence percentage mean?",
            "The confidence score is the model's softmax probability for each class, expressed as a percentage. A 90% confidence means the model is highly certain. A 35% confidence means the top result is only marginally ahead of others — treat low-confidence results with extra skepticism.",
        ),
        (
            "My image was misclassified — what should I do?",
            "AI models make mistakes, especially on edge cases, poor lighting, or conditions that fall outside their training distribution. If the result seems wrong, try a clearer image. Most importantly, always seek a real dermatologist's opinion for any medical concern.",
        ),
        (
            "Is my image stored or used for anything?",
            "No. Images uploaded to DermAI are processed in memory for inference only and are not stored, logged, or used for model retraining. Your data is private.",
        ),
        (
            "What skin tones does the model work on?",
            "The model was trained on a dataset that attempts to cover diverse skin tones, but like most dermatology AI, performance may vary across different skin tones. This is an active area of research in the medical AI community. Results may be less reliable for darker skin tones.",
        ),
        (
            "Can I use this on a photo of someone else's skin?",
            "Yes, but always with their consent. Never use this tool to diagnose others without their knowledge or to make medical decisions for someone else.",
        ),
        (
            "Which conditions are flagged as urgent?",
            "The results page highlights Skin Cancer and Actinic Keratosis with a red urgent-care warning, urging immediate dermatologist consultation. These conditions are time-sensitive and require professional evaluation regardless of the model's confidence.",
        ),
    ]

    for q, a in faqs:
        st.markdown(
            f"""
            <div class="faq-item">
                <div class="faq-q">Q: {q}</div>
                <div class="faq-a">{a}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

# ── TAB 3: Disclaimer & Ethics ────────────────────────────────────────────────
with tab3:
    st.markdown("<div style='height:0.5rem'></div>", unsafe_allow_html=True)

    st.markdown(
        """
        <div style='background:linear-gradient(135deg,#1a0a0a,#111827); border:1px solid #dc262644;
                    border-radius:14px; padding:1.5rem; margin-bottom:1.5rem;'>
            <div style='color:#f87171; font-family:"Orbitron",sans-serif; font-size:0.8rem; letter-spacing:2px; margin-bottom:0.8rem;'>
                ⚠️ MEDICAL DISCLAIMER
            </div>
            <p style='color:#fca5a5; font-size:0.92rem; line-height:1.8; margin:0;'>
                <strong>DermAI is NOT a medical device.</strong> The information, predictions, and content provided by this
                application are for <strong>educational and informational purposes only</strong>. They do not constitute
                medical advice, diagnosis, or treatment recommendations. The developers make no warranties about the accuracy,
                completeness, or reliability of any predictions. <strong>Always seek the advice of a qualified healthcare
                provider</strong> with any questions you may have regarding a medical condition.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    ethics_points = [
        (
            "🤖 AI Limitations",
            "Deep learning models are not infallible. They can be confidently wrong. Performance degrades on out-of-distribution images, poor lighting, mixed conditions, or conditions underrepresented in training data.",
        ),
        (
            "🌍 Skin Tone Bias",
            "Most dermatology training datasets are biased toward lighter skin tones. This model may perform less accurately on darker skin tones. We acknowledge this limitation and encourage interpretation with caution.",
        ),
        (
            "🔒 Privacy",
            "No images are stored or transmitted beyond the inference call. We do not collect, store, or sell any user data. Uploaded images are processed in memory only.",
        ),
        (
            "📋 Intended Use",
            "This tool is intended for educational exploration, research prototyping, and demonstrating AI capability in dermatology. It is NOT intended for clinical use or for making actual medical decisions.",
        ),
        (
            "🚨 Urgent Cases",
            "If you suspect a serious condition — especially skin cancer or a rapidly spreading rash — do not rely on this tool. Seek emergency or urgent dermatology care immediately.",
        ),
        (
            "📜 Open Source Spirit",
            "This project was built to demonstrate how deep learning can be applied to medical imaging. The model, code, and architecture are intended to be educational and inspire responsible AI development in healthcare.",
        ),
    ]

    for icon_title, body in ethics_points:
        st.markdown(
            f"""
            <div class="faq-item" style="margin-bottom:0.8rem;">
                <div class="faq-q" style="color:#f59e0b;">{icon_title}</div>
                <div class="faq-a">{body}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

# ── Footer ────────────────────────────────────────────────────────────────────
st.markdown("<div style='height:3rem'></div>", unsafe_allow_html=True)
st.markdown(
    """
    <div class="footer">
        <p>Built with ❤️ using <strong style='color:#00d4ff;'>FastAPI</strong> + <strong style='color:#00d4ff;'>Streamlit</strong> + <strong style='color:#00d4ff;'>fastai</strong></p>
        <p style='font-size:0.75rem; color:#4b5563;'>⚠️ For educational purposes only. Not a substitute for professional medical advice.</p>
    </div>
    """,
    unsafe_allow_html=True,
)