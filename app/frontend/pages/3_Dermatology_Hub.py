"""
🏥  Dermatology Hub — curated articles and skincare guidance.
"""

import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../../..")))

import streamlit as st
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
    page_title="Dermatology Hub — DermAI",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded",
)
inject_css()

# ── Articles data ────────────────────────────────────────────────────────────────
ARTICLES = {
    "sun_protection": {
        "icon": "☀️",
        "title": "The Complete Guide to Sun Protection",
        "subtitle": "Shield your skin from UV damage every day",
        "tag": "Prevention",
        "read_time": "5 min",
        "sections": [
            {
                "heading": "Why Sun Protection Matters",
                "content": (
                    "Ultraviolet (UV) radiation from the sun is the leading cause of skin cancer and "
                    "premature aging. UVA rays penetrate deep into the dermis, causing long-term damage, "
                    "while UVB rays burn the skin's surface. Both contribute to DNA damage in skin cells."
                ),
            },
            {
                "heading": "Choosing the Right SPF",
                "content": (
                    "SPF (Sun Protection Factor) measures how well a sunscreen blocks UVB rays. "
                    "Dermatologists recommend SPF 30 or higher for daily use. Broad-spectrum formulas protect "
                    "against both UVA and UVB. For outdoor activities, water-resistant SPF 50+ is ideal."
                ),
            },
            {
                "heading": "Application Tips",
                "content": (
                    "Apply sunscreen 15–30 minutes before sun exposure. Use about 1 teaspoon (5 mL) for the face "
                    "and neck, and roughly 1 ounce (30 mL) for the entire body. Reapply every 2 hours, or "
                    "immediately after swimming or heavy sweating."
                ),
            },
            {
                "heading": "Beyond Sunscreen",
                "content": (
                    "Protective clothing (UPF-rated fabrics), wide-brimmed hats, UV-blocking sunglasses, "
                    "and seeking shade between 10 AM–4 PM complement sunscreen. A holistic approach dramatically "
                    "reduces your lifetime UV exposure."
                ),
            },
        ],
    },
    "skincare_routine": {
        "icon": "🧴",
        "title": "Building a Dermatologist-Approved Skincare Routine",
        "subtitle": "The right products, the right order",
        "tag": "Skincare",
        "read_time": "7 min",
        "sections": [
            {
                "heading": "Morning Routine",
                "content": (
                    "1. Gentle cleanser — removes overnight sebum without stripping skin. "
                    "2. Toner (optional) — balances pH and preps skin. "
                    "3. Antioxidant serum — Vitamin C (10–20%) protects against free radicals. "
                    "4. Moisturizer — locks in hydration. "
                    "5. Sunscreen SPF 30+ — the most important step."
                ),
            },
            {
                "heading": "Evening Routine",
                "content": (
                    "1. Oil cleanser or micellar water — dissolves sunscreen and makeup. "
                    "2. Water-based cleanser — double-cleanse to remove residue. "
                    "3. Treatment serum — retinol, niacinamide, or AHA/BHA depending on your concern. "
                    "4. Eye cream (optional). "
                    "5. Rich moisturizer or overnight mask to support skin repair."
                ),
            },
            {
                "heading": "Key Ingredients to Know",
                "content": (
                    "• Retinol / Retinoids: increase cell turnover, reduce fine lines and acne. "
                    "• Niacinamide (Vitamin B3): brightens, minimizes pores, controls sebum. "
                    "• Hyaluronic Acid: draws moisture into skin — best applied on damp skin. "
                    "• AHAs (Glycolic/Lactic): exfoliate surface cells, improve texture and tone. "
                    "• BHAs (Salicylic Acid): penetrate pores, ideal for acne-prone skin."
                ),
            },
            {
                "heading": "Patch Testing & Introducing New Products",
                "content": (
                    "Always patch-test a new product on your inner forearm for 48 hours before applying to "
                    "your face. Introduce one new product at a time, waiting 2 weeks before adding another. "
                    "This helps you identify reactions and find what works."
                ),
            },
        ],
    },
    "when_to_see_derm": {
        "icon": "👨‍⚕️",
        "title": "When Should You See a Dermatologist?",
        "subtitle": "Know the warning signs — don't delay",
        "tag": "Health",
        "read_time": "4 min",
        "sections": [
            {
                "heading": "The ABCDE Rule for Moles",
                "content": (
                    "Use the ABCDE checklist to evaluate moles for potential melanoma: "
                    "A – Asymmetry (one half doesn't match), "
                    "B – Border (irregular, ragged or blurred edges), "
                    "C – Color (multiple shades of brown, black, red, white or blue), "
                    "D – Diameter (larger than 6mm, about the size of a pencil eraser), "
                    "E – Evolving (any change in size, shape, color, or a new symptom like bleeding)."
                ),
            },
            {
                "heading": "Red-Flag Symptoms",
                "content": (
                    "See a dermatologist promptly if you notice: a sore that doesn't heal within 3 weeks, "
                    "a mole that bleeds or itches, sudden widespread rash, unexplained hair or nail changes, "
                    "skin darkening without sun exposure, or severe widespread peeling."
                ),
            },
            {
                "heading": "Annual Skin Check",
                "content": (
                    "Dermatologists recommend a full-body skin exam once a year, especially for people with "
                    "a personal or family history of skin cancer, fair skin, history of sunburns, or those "
                    "who use tanning beds. Early detection of skin cancer is the single biggest factor "
                    "in survival rates."
                ),
            },
            {
                "heading": "DermAI Is Not a Substitute",
                "content": (
                    "AI tools like DermAI can provide helpful educational context, but they do not replace "
                    "a dermatologist's trained eye, dermoscopy tools, or biopsy capability. If DermAI flags "
                    "Skin Cancer or Actinic Keratosis in your results, treat that as a prompt to book an "
                    "appointment — not a final diagnosis."
                ),
            },
        ],
    },
    "skin_type_guide": {
        "icon": "🧬",
        "title": "Understanding Your Skin Type",
        "subtitle": "Normal, oily, dry, combination, or sensitive?",
        "tag": "Education",
        "read_time": "6 min",
        "sections": [
            {
                "heading": "The Five Skin Types",
                "content": (
                    "• Normal: Balanced sebum, few imperfections, small pores. "
                    "• Oily: Excess sebum, enlarged pores, prone to blackheads and acne. "
                    "• Dry: Tight, flaky or rough texture, prone to irritation and fine lines. "
                    "• Combination: Oily T-zone (forehead, nose, chin) with normal or dry cheeks. "
                    "• Sensitive: Reacts easily to products or environment — redness, itching, burning."
                ),
            },
            {
                "heading": "How to Identify Your Type",
                "content": (
                    "Cleanse your face and wait 1 hour without applying any products. "
                    "If your skin feels tight, it's likely dry. If it looks shiny all over, oily. "
                    "If shiny only in the T-zone, combination. If it feels comfortable with no shine, normal. "
                    "If you notice redness or irritation, you may have sensitive skin."
                ),
            },
            {
                "heading": "Routine Adjustments by Type",
                "content": (
                    "Oily: Use gel or foam cleansers, oil-free moisturizers, and salicylic acid. "
                    "Dry: Use cream cleansers, rich moisturizers with ceramides, and avoid harsh actives. "
                    "Combination: Zone-treat — lightweight gel for T-zone, richer cream for cheeks. "
                    "Sensitive: Fragrance-free, minimal-ingredient products; avoid physical exfoliants."
                ),
            },
            {
                "heading": "Seasonal Changes",
                "content": (
                    "Your skin type isn't fixed forever. Cold, dry winters often increase dryness, while "
                    "hot humid summers can trigger oiliness. Adjust your cleanser and moisturizer as "
                    "seasons change, and pay attention to how your skin responds."
                ),
            },
        ],
    },
    "common_myths": {
        "icon": "🔍",
        "title": "5 Skincare Myths — Debunked by Dermatologists",
        "subtitle": "What science actually says",
        "tag": "Education",
        "read_time": "4 min",
        "sections": [
            {
                "heading": "Myth 1: More expensive = better",
                "content": (
                    "Price doesn't predict effectiveness. The same active ingredients (retinol, niacinamide, "
                    "hyaluronic acid) appear in both budget and luxury products. What matters is the "
                    "concentration, formulation stability, and whether it suits your skin type."
                ),
            },
            {
                "heading": "Myth 2: Natural = safe",
                "content": (
                    "Many natural ingredients — like lemon juice, essential oils, and cinnamon — can cause "
                    "severe irritation, photosensitivity, or allergic reactions. 'Natural' doesn't mean "
                    "hypoallergenic. Always check for skin-irritating botanicals."
                ),
            },
            {
                "heading": "Myth 3: Oily skin doesn't need moisturizer",
                "content": (
                    "Skipping moisturizer can make oily skin worse — the skin overproduces sebum to compensate "
                    "for dehydration. Lightweight, oil-free, non-comedogenic gel moisturizers are ideal for "
                    "oily and combination skin types."
                ),
            },
            {
                "heading": "Myth 4: You only need sunscreen on sunny days",
                "content": (
                    "UVA radiation penetrates clouds and glass. Up to 80% of UV rays reach your skin on "
                    "overcast days. Daily SPF — regardless of weather — is the single most impactful "
                    "anti-aging and cancer-prevention habit you can build."
                ),
            },
            {
                "heading": "Myth 5: Toothpaste clears pimples",
                "content": (
                    "Toothpaste contains fluoride, menthol, and detergents that can dry and severely "
                    "irritate skin, leading to chemical burns and post-inflammatory hyperpigmentation. "
                    "Benzoyl peroxide (2.5–5%) or salicylic acid are proven, safe alternatives."
                ),
            },
        ],
    },
}

# ── Sidebar ──────────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style="text-align:center;padding:1.5rem 0 1rem;">
        <div style="font-size:2rem;">🏥</div>
        <div style="font-family:'Syne',sans-serif;font-weight:800;font-size:1.2rem;color:#00d4ff;">
            Dermatology Hub
        </div>
    </div>
    <hr style="border-color:#30363d;margin:0 0 1rem;">
    """, unsafe_allow_html=True)

    filter_tag = st.selectbox(
        "Filter by topic",
        ["All", "Prevention", "Skincare", "Health", "Education"],
    )
    st.markdown("<hr style='border-color:#30363d;'>", unsafe_allow_html=True)
    st.caption(f"{len(ARTICLES)} articles available")

# ── Header ───────────────────────────────────────────────────────────────────────
st.markdown("""
<div style="margin-bottom:2rem;">
  <div style="font-size:0.75rem;font-family:'Syne',sans-serif;font-weight:700;
              letter-spacing:0.15em;color:#00d4ff;text-transform:uppercase;margin-bottom:0.5rem;">
    Expert Guides
  </div>
  <h1 style="font-family:'Syne',sans-serif;font-weight:800;font-size:2.2rem;
             color:#e6edf3;margin:0 0 0.5rem;line-height:1.2;">
    Dermatology Hub
  </h1>
  <p style="color:#8b949e;font-size:1rem;margin:0;">
    Curated dermatology articles to help you understand, protect, and care for your skin.
  </p>
</div>
""", unsafe_allow_html=True)

# ── Session state ─────────────────────────────────────────────────────────────────
if "hub_article" not in st.session_state:
    st.session_state.hub_article = None

# ── Article detail view ───────────────────────────────────────────────────────────
def show_article(key: str):
    art = ARTICLES[key]
    if st.button("← Back to all articles", key="back_hub"):
        st.session_state.hub_article = None
        st.rerun()

    st.markdown(f"""
    <div style="background:#161b22;border:1px solid #30363d;border-radius:20px;
                padding:2rem;margin-bottom:1.5rem;">
        <div style="margin-bottom:0.8rem;">
            <span class="badge badge-cyan">{art['tag']}</span>
            <span style="font-size:0.75rem;color:#8b949e;margin-left:0.8rem;">
                ⏱ {art['read_time']} read
            </span>
        </div>
        <h2 style="font-family:'Syne',sans-serif;font-weight:800;font-size:1.8rem;
                   color:#e6edf3;margin:0 0 0.4rem;line-height:1.2;">
            {art['icon']} {art['title']}
        </h2>
        <p style="color:#8b949e;font-size:1rem;margin:0;">{art['subtitle']}</p>
    </div>
    """, unsafe_allow_html=True)

    for section in art["sections"]:
        st.markdown(f"""
        <div style="background:#161b22;border:1px solid #30363d;border-left:3px solid #00d4ff;
                    border-radius:0 12px 12px 0;padding:1.2rem 1.5rem;margin-bottom:1rem;">
            <div style="font-family:'Syne',sans-serif;font-weight:700;font-size:1rem;
                        color:#e6edf3;margin-bottom:0.6rem;">{section['heading']}</div>
            <p style="color:#c9d1d9;font-size:0.9rem;line-height:1.8;margin:0;">
                {section['content']}
            </p>
        </div>
        """, unsafe_allow_html=True)

# ── Grid view ─────────────────────────────────────────────────────────────────────
def show_grid():
    filtered = {k: v for k, v in ARTICLES.items()
                if filter_tag == "All" or v["tag"] == filter_tag}

    if not filtered:
        st.info("No articles match the selected filter.")
        return

    cols = st.columns(2, gap="large")
    for idx, (key, art) in enumerate(filtered.items()):
        col = cols[idx % 2]
        with col:
            st.markdown(f"""
            <div style="background:#161b22;border:1px solid #30363d;border-radius:16px;
                        padding:1.5rem;margin-bottom:0.5rem;">
                <div style="font-size:2rem;margin-bottom:0.7rem;">{art['icon']}</div>
                <div style="margin-bottom:0.5rem;">
                    <span class="badge badge-cyan" style="font-size:0.65rem;">{art['tag']}</span>
                    <span style="font-size:0.72rem;color:#8b949e;margin-left:0.6rem;">
                        ⏱ {art['read_time']}
                    </span>
                </div>
                <div style="font-family:'Syne',sans-serif;font-weight:700;font-size:1rem;
                            color:#e6edf3;margin-bottom:0.3rem;line-height:1.3;">
                    {art['title']}
                </div>
                <div style="font-size:0.82rem;color:#8b949e;margin-bottom:1rem;">
                    {art['subtitle']}
                </div>
            </div>
            """, unsafe_allow_html=True)

            if st.button(f"Read article", key=f"hub_{key}", use_container_width=True):
                st.session_state.hub_article = key
                st.rerun()

# ── Render ────────────────────────────────────────────────────────────────────────
if st.session_state.hub_article and st.session_state.hub_article in ARTICLES:
    show_article(st.session_state.hub_article)
else:
    show_grid()

    # ── Quick-tip banner ───────────────────────────────────────────────────────
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("""
    <div style="background:linear-gradient(135deg,rgba(0,212,255,0.08),rgba(0,153,187,0.05));
                border:1px solid rgba(0,212,255,0.25);border-radius:16px;padding:1.5rem 2rem;">
        <div style="font-family:'Syne',sans-serif;font-weight:700;font-size:1rem;
                    color:#00d4ff;margin-bottom:0.8rem;">💡 Quick Daily Tips</div>
        <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:0.8rem;">
            <div style="color:#c9d1d9;font-size:0.85rem;">☀️ Apply SPF 30+ every morning</div>
            <div style="color:#c9d1d9;font-size:0.85rem;">💧 Drink 8 glasses of water daily</div>
            <div style="color:#c9d1d9;font-size:0.85rem;">😴 Get 7-9 hours of sleep</div>
            <div style="color:#c9d1d9;font-size:0.85rem;">🚭 Avoid smoking — it accelerates skin aging</div>
            <div style="color:#c9d1d9;font-size:0.85rem;">🥗 Eat antioxidant-rich foods</div>
            <div style="color:#c9d1d9;font-size:0.85rem;">🧼 Cleanse twice daily, gently</div>
        </div>
    </div>
    """, unsafe_allow_html=True)