DISEASE_INFO = {
    "Acne": {
        "friendly_name": "Acne / Pimples",
        "category": "Inflammatory",
        "severity": "mild",
        "icon": "💊",
        "color": "#f59e0b",
        "description": (
            "Acne is one of the most common skin conditions worldwide, affecting the hair follicles "
            "and oil glands. It occurs when pores become clogged with oil, dead skin cells, and bacteria, "
            "resulting in pimples, blackheads, whiteheads, and sometimes cysts."
        ),
        "symptoms": [
            "Whiteheads and blackheads on face, chest, or back",
            "Red, tender bumps (papules)",
            "Pus-filled pimples (pustules)",
            "Large, painful lumps under the skin (nodules or cysts)",
            "Oily skin and possible scarring after healing",
        ],
        "causes": [
            "Excess sebum (oil) production from sebaceous glands",
            "Clogged hair follicles due to dead skin cells",
            "Bacterial growth (Cutibacterium acnes)",
            "Hormonal changes during puberty, menstruation, or pregnancy",
            "Certain medications and high-glycemic diets",
        ],
        "treatments": [
            "Topical retinoids (tretinoin, adapalene) to unclog pores",
            "Benzoyl peroxide or salicylic acid cleansers",
            "Oral antibiotics for moderate-to-severe cases",
            "Hormonal therapies (birth control pills, spironolactone) for women",
            "Isotretinoin (Accutane) for severe or cystic acne",
        ],
        "when_to_see_doctor": (
            "See a dermatologist if over-the-counter treatments haven't worked after 2–3 months, "
            "if acne is leaving scars, if it's severely affecting your self-esteem, or if you have "
            "large painful cysts."
        ),
        "contagious": False,
        "affected_population": "Predominantly teenagers and young adults; can affect any age",
    },
    "Rosacea": {
        "friendly_name": "Rosacea (Facial Redness/Pustules)",
        "category": "Inflammatory",
        "severity": "mild",
        "icon": "🔴",
        "color": "#ef4444",
        "description": (
            "Rosacea is a chronic inflammatory skin condition that primarily affects the face, causing "
            "persistent redness, visible blood vessels, and sometimes acne-like breakouts. It tends to "
            "flare up and subside in cycles and can worsen without treatment."
        ),
        "symptoms": [
            "Persistent facial redness, especially on cheeks and nose",
            "Visible broken blood vessels (telangiectasia)",
            "Acne-like bumps and pustules",
            "Burning or stinging sensation on the face",
            "Eye irritation (ocular rosacea) in some cases",
            "Thickened skin on the nose (rhinophyma) in severe cases",
        ],
        "causes": [
            "Genetic predisposition (common in fair-skinned individuals)",
            "Immune system overreaction",
            "Demodex mites on skin",
            "Triggers: sun, heat, spicy food, alcohol, stress, exercise",
            "H. pylori bacteria (possible association)",
        ],
        "treatments": [
            "Topical metronidazole, azelaic acid, or ivermectin",
            "Oral antibiotics (doxycycline) for flare control",
            "Laser or light therapy to reduce redness and vessels",
            "Sun protection (SPF 30+) daily",
            "Identifying and avoiding personal triggers",
        ],
        "when_to_see_doctor": (
            "Consult a dermatologist if you notice persistent facial redness, recurring flares, "
            "or eye symptoms. Early treatment prevents worsening and skin thickening."
        ),
        "contagious": False,
        "affected_population": "Most common in adults aged 30–60, especially fair-skinned women",
    },
    "Tinea": {
        "friendly_name": "Tinea / Ringworm (Fungal Infection)",
        "category": "Fungal Infection",
        "severity": "mild",
        "icon": "🍄",
        "color": "#84cc16",
        "description": (
            "Tinea is a group of fungal infections caused by dermatophytes — fungi that feed on keratin "
            "in skin, hair, and nails. Despite the name 'ringworm,' it is not caused by a worm. "
            "It appears as a ring-shaped, scaly rash and is highly contagious."
        ),
        "symptoms": [
            "Ring-shaped, red, scaly rash with a clear center",
            "Itching and burning at the site",
            "Blisters or cracked skin at the edges of the ring",
            "Hair loss if scalp is affected (tinea capitis)",
            "Thickened, discolored nails (tinea unguium)",
        ],
        "causes": [
            "Dermatophyte fungi (Trichophyton, Microsporum, Epidermophyton)",
            "Direct skin-to-skin contact with an infected person or animal",
            "Contact with contaminated surfaces (towels, gym floors)",
            "Warm, moist environments that promote fungal growth",
        ],
        "treatments": [
            "Antifungal creams: clotrimazole, miconazole, terbinafine (OTC)",
            "Oral antifungals (griseofulvin, terbinafine) for scalp or nail infections",
            "Keep affected area clean and dry",
            "Avoid sharing towels, clothing, or personal items",
            "Wash bedding and clothing frequently during treatment",
        ],
        "when_to_see_doctor": (
            "See a doctor if the rash doesn't improve after 2 weeks of OTC treatment, "
            "if it covers a large area, affects the scalp or nails, or if you're immunocompromised."
        ),
        "contagious": True,
        "affected_population": "Anyone; more common in children, athletes, and pet owners",
    },
    "Candidiasis": {
        "friendly_name": "Candidiasis (Fungal Infection)",
        "category": "Fungal Infection",
        "severity": "mild",
        "icon": "🧫",
        "color": "#a3e635",
        "description": (
            "Candidiasis is a fungal infection caused by Candida yeast, which normally lives on the skin "
            "and inside the body. When overgrowth occurs — often in warm, moist areas — it causes "
            "uncomfortable rashes, itching, and discharge."
        ),
        "symptoms": [
            "Red, itchy rash in skin folds (groin, armpits, under breasts)",
            "White, cottage-cheese-like patches in mouth (oral thrush)",
            "Vaginal itching, burning, and discharge",
            "Cracked, sore corners of the mouth (angular cheilitis)",
            "Thickened, discolored nails in nail infections",
        ],
        "causes": [
            "Overgrowth of Candida albicans yeast",
            "Antibiotic use disrupting normal flora",
            "Diabetes, obesity, or immunosuppression",
            "Prolonged moisture or sweating in skin folds",
            "Hormonal changes during pregnancy",
        ],
        "treatments": [
            "Topical antifungals: clotrimazole, miconazole cream",
            "Oral fluconazole for systemic or severe infections",
            "Keep skin folds clean and dry",
            "Antifungal powders for prevention in at-risk areas",
            "Probiotics to restore healthy flora after antibiotic use",
        ],
        "when_to_see_doctor": (
            "See a doctor if symptoms don't clear with OTC treatment in 1–2 weeks, "
            "if infections recur frequently, or if you're diabetic or immunocompromised."
        ),
        "contagious": False,
        "affected_population": "Anyone; higher risk with diabetes, obesity, or immunosuppression",
    },
    "Warts": {
        "friendly_name": "Warts (Viral Infection)",
        "category": "Viral Infection",
        "severity": "mild",
        "icon": "🦠",
        "color": "#78716c",
        "description": (
            "Warts are small, rough skin growths caused by human papillomavirus (HPV). They can appear "
            "anywhere on the body, are generally harmless, and often resolve on their own — but can "
            "spread to other parts of the body or to other people."
        ),
        "symptoms": [
            "Rough, grainy skin bumps (common warts on hands)",
            "Flat, smooth warts (flat warts on face or legs)",
            "Painful, hardened bumps on the soles of feet (plantar warts)",
            "Soft, cauliflower-like growths in genital areas",
            "Black dots (clotted blood vessels) visible inside warts",
        ],
        "causes": [
            "Human papillomavirus (HPV) — over 100 strains",
            "Direct contact with a wart or contaminated surface",
            "Cuts or breaks in the skin allowing HPV entry",
            "Weakened immune system increasing susceptibility",
        ],
        "treatments": [
            "Salicylic acid (OTC peeling treatment over weeks)",
            "Cryotherapy (liquid nitrogen freezing) by a doctor",
            "Electrocautery or laser removal",
            "Immunotherapy to stimulate immune response against HPV",
            "Most common warts resolve on their own within 2 years",
        ],
        "when_to_see_doctor": (
            "See a doctor if warts are painful, multiplying rapidly, in the genital area, "
            "or if you're unsure whether the growth is a wart."
        ),
        "contagious": True,
        "affected_population": "Very common; affects people of all ages, especially children",
    },
    "Eczema": {
        "friendly_name": "Eczema / Dermatitis (Inflammatory)",
        "category": "Inflammatory",
        "severity": "moderate",
        "icon": "🌡️",
        "color": "#f97316",
        "description": (
            "Eczema (atopic dermatitis) is a chronic inflammatory skin condition that makes the skin "
            "red, itchy, and inflamed. It's closely linked to asthma and hay fever and tends to flare "
            "periodically. While not curable, it's very manageable with the right care."
        ),
        "symptoms": [
            "Intense itching, often worse at night",
            "Dry, sensitive skin that may crack or bleed",
            "Red to brownish-gray patches on skin",
            "Small, raised bumps that may weep fluid when scratched",
            "Thickened, scaly skin from chronic scratching",
        ],
        "causes": [
            "Genetic mutations affecting skin barrier function (filaggrin gene)",
            "Immune system dysregulation (overactive response)",
            "Environmental triggers: dust mites, pollen, pet dander",
            "Irritants: soaps, detergents, synthetic fabrics",
            "Stress and hormonal changes",
        ],
        "treatments": [
            "Moisturize frequently with fragrance-free creams or ointments",
            "Topical corticosteroids during flares",
            "Topical calcineurin inhibitors (tacrolimus, pimecrolimus)",
            "Dupilumab (Dupixent) — biologic injection for moderate-severe eczema",
            "Identify and avoid personal triggers",
        ],
        "when_to_see_doctor": (
            "See a dermatologist if itching disrupts sleep, if the rash becomes infected "
            "(warm, oozing, crusted), or if OTC treatments aren't controlling flares."
        ),
        "contagious": False,
        "affected_population": "Affects ~10–20% of children; many carry it into adulthood",
    },
    "Psoriasis": {
        "friendly_name": "Psoriasis (Scaly/Autoimmune Rash)",
        "category": "Autoimmune",
        "severity": "moderate",
        "icon": "🛡️",
        "color": "#8b5cf6",
        "description": (
            "Psoriasis is an autoimmune condition that accelerates the skin cell life cycle, causing "
            "cells to build up rapidly on the surface. This buildup forms scales and red patches that "
            "can be itchy and sometimes painful. It's a lifelong condition with periodic flares."
        ),
        "symptoms": [
            "Red patches of skin covered with thick, silvery scales",
            "Dry, cracked skin that may bleed",
            "Itching, burning, or soreness",
            "Thickened, pitted, or ridged nails",
            "Swollen and stiff joints (psoriatic arthritis)",
        ],
        "causes": [
            "Immune system dysfunction (T-cells attack healthy skin cells)",
            "Strong genetic component (family history)",
            "Triggers: infections, stress, smoking, alcohol, certain medications",
            "Skin injury (Koebner phenomenon)",
        ],
        "treatments": [
            "Topical treatments: corticosteroids, vitamin D analogues, coal tar",
            "Phototherapy (UVB light therapy)",
            "Methotrexate, cyclosporine (systemic drugs)",
            "Biologics: adalimumab, secukinumab, ixekizumab",
            "JAK inhibitors (newer oral treatments)",
        ],
        "when_to_see_doctor": (
            "See a dermatologist at diagnosis and for treatment adjustments. Seek care urgently "
            "if psoriasis covers large areas of your body or you develop joint pain."
        ),
        "contagious": False,
        "affected_population": "Affects ~2–3% of the world's population; peaks in adults 20–30 and 50–60",
    },
    "Normal Skin": {
        "friendly_name": "Healthy / Normal Skin",
        "category": "Healthy",
        "severity": "none",
        "icon": "✅",
        "color": "#22c55e",
        "description": (
            "Normal skin is well-balanced — not too oily or too dry — with small, barely visible pores, "
            "a smooth texture, and a radiant complexion. Maintaining healthy skin requires consistent "
            "sun protection, hydration, and a gentle skincare routine."
        ),
        "symptoms": [
            "Balanced moisture — neither oily nor dry",
            "Small, barely visible pores",
            "Few imperfections or blemishes",
            "Smooth, even texture",
            "Healthy, radiant complexion",
        ],
        "causes": ["Genetic factors", "Consistent skincare habits", "Good diet and hydration", "Sun protection"],
        "treatments": [
            "Maintain with a gentle cleanser and SPF moisturizer",
            "Eat a balanced diet rich in antioxidants",
            "Stay hydrated (8+ glasses of water daily)",
            "Use SPF 30+ sunscreen daily",
            "Get regular dermatology check-ups",
        ],
        "when_to_see_doctor": (
            "Even with healthy skin, annual skin cancer screenings are recommended, "
            "especially if you have a history of significant sun exposure."
        ),
        "contagious": False,
        "affected_population": "N/A — healthy skin across all demographics",
    },
    "Skin Cancer": {
        "friendly_name": "Skin Cancer (Requires Medical Evaluation)",
        "category": "Oncological",
        "severity": "critical",
        "icon": "⚠️",
        "color": "#dc2626",
        "description": (
            "Skin cancer is the abnormal growth of skin cells, most often caused by UV radiation from "
            "the sun or tanning beds. The three main types are basal cell carcinoma, squamous cell "
            "carcinoma, and melanoma. Early detection is critical for successful treatment."
        ),
        "symptoms": [
            "A mole that changes in size, shape, or color",
            "A lesion with irregular borders or multiple colors",
            "A sore that doesn't heal within a few weeks",
            "A shiny, pearly bump on sun-exposed skin",
            "A flat, flesh-colored or brown scar-like lesion",
        ],
        "causes": [
            "UV radiation from sunlight or tanning beds",
            "Fair skin, light eyes or hair (increased UV sensitivity)",
            "Personal or family history of skin cancer",
            "Weakened immune system",
            "Exposure to radiation or certain chemicals",
        ],
        "treatments": [
            "Surgical excision (most common and effective)",
            "Mohs surgery for precise removal around sensitive areas",
            "Radiation therapy for inoperable tumors",
            "Immunotherapy and targeted therapy for advanced melanoma",
            "Chemotherapy creams (5-fluorouracil) for surface-level cancers",
        ],
        "when_to_see_doctor": (
            "⚠️ SEEK MEDICAL ATTENTION IMMEDIATELY if you notice any suspicious lesion. "
            "Do not delay — early-stage skin cancers have a very high cure rate."
        ),
        "contagious": False,
        "affected_population": "Most common cancer worldwide; highest risk in fair-skinned individuals with high UV exposure",
    },
    "Actinic Keratosis": {
        "friendly_name": "Actinic Keratosis (Pre-Cancerous Sun Spot)",
        "category": "Pre-Cancerous",
        "severity": "high",
        "icon": "☀️",
        "color": "#f59e0b",
        "description": (
            "Actinic keratosis (AK) is a rough, scaly patch on skin caused by years of sun exposure. "
            "It is considered pre-cancerous because without treatment it can progress to squamous cell "
            "carcinoma. They are very common in people who spent a lot of time in the sun."
        ),
        "symptoms": [
            "Rough, dry, scaly patch on sun-exposed skin",
            "Flat to slightly raised patch in pink, red, or brown",
            "Itching, burning, or tenderness in the affected area",
            "Hard, wart-like surface in some cases",
            "Lesions on face, lips, ears, hands, forearms, scalp",
        ],
        "causes": [
            "Cumulative UV radiation damage from sun or tanning beds",
            "Fair skin, light eyes, or red/blonde hair",
            "Age over 40 with high sun exposure history",
            "Weakened immune system",
            "Living in high-altitude or sunny climates",
        ],
        "treatments": [
            "Cryotherapy (liquid nitrogen freezing) — most common",
            "Topical 5-fluorouracil or imiquimod cream",
            "Photodynamic therapy (light-activated treatment)",
            "Chemical peels or laser resurfacing",
            "Daily high-SPF sunscreen to prevent new lesions",
        ],
        "when_to_see_doctor": (
            "See a dermatologist promptly if you notice any rough, scaly patch that doesn't "
            "resolve. All actinic keratoses should be treated to prevent progression to cancer."
        ),
        "contagious": False,
        "affected_population": "Common in adults over 40 with fair skin and significant sun exposure",
    },
    "Benign Tumors": {
        "friendly_name": "Benign Skin Tumor (Non-Cancerous)",
        "category": "Benign Growth",
        "severity": "low",
        "icon": "🔵",
        "color": "#3b82f6",
        "description": (
            "Benign skin tumors are non-cancerous growths that arise from various skin cell types. "
            "While they don't spread or become life-threatening, some can cause discomfort or cosmetic "
            "concerns and should be monitored for any changes."
        ),
        "symptoms": [
            "Well-defined, smooth-bordered lump or nodule",
            "Soft or firm, depending on tissue of origin",
            "Usually slow-growing and stable over time",
            "May cause discomfort if pressing on nerves",
            "Common examples: lipomas, dermatofibromas, epidermoid cysts",
        ],
        "causes": [
            "Overgrowth of skin cells (keratinocytes, fibroblasts, etc.)",
            "Genetic predisposition in some types",
            "Minor skin trauma triggering abnormal growth",
            "Hormonal influences",
        ],
        "treatments": [
            "Most require no treatment if not symptomatic",
            "Surgical excision if painful, growing, or cosmetically bothersome",
            "Aspiration for cysts",
            "Laser treatment for superficial lesions",
            "Regular monitoring for any changes in size or appearance",
        ],
        "when_to_see_doctor": (
            "See a doctor if a growth changes rapidly, becomes painful, develops irregular borders, "
            "or bleeds — these could be signs of malignant transformation."
        ),
        "contagious": False,
        "affected_population": "Can affect anyone; increases with age",
    },
    "Bullous Disorders": {
        "friendly_name": "Blistering Disorder",
        "category": "Autoimmune / Inflammatory",
        "severity": "high",
        "icon": "💧",
        "color": "#06b6d4",
        "description": (
            "Bullous disorders are a group of conditions characterized by the formation of fluid-filled "
            "blisters (bullae) on the skin. They can be autoimmune, hereditary, or triggered by "
            "infections and medications, and range from mild to life-threatening."
        ),
        "symptoms": [
            "Large fluid-filled blisters on skin or mucous membranes",
            "Itching, burning, or pain at blister sites",
            "Raw, weeping skin after blisters rupture",
            "Mouth sores (in pemphigus)",
            "Widespread skin involvement in severe cases",
        ],
        "causes": [
            "Autoimmune attack on skin proteins (pemphigus, bullous pemphigoid)",
            "Genetic mutations (epidermolysis bullosa)",
            "Allergic drug reactions",
            "Infections (bullous impetigo from Staphylococcus)",
            "Contact with certain plants or chemicals",
        ],
        "treatments": [
            "Systemic corticosteroids to suppress immune response",
            "Immunosuppressants (azathioprine, mycophenolate)",
            "Rituximab for refractory cases",
            "Wound care and blister management",
            "Antibiotics if secondary infection is present",
        ],
        "when_to_see_doctor": (
            "Seek medical care immediately for widespread blistering, mucous membrane involvement, "
            "fever, or rapidly spreading lesions — these can be life-threatening."
        ),
        "contagious": False,
        "affected_population": "Varies by type; some more common in elderly (bullous pemphigoid)",
    },
    "Drug Eruptions": {
        "friendly_name": "Drug Rash / Allergic Reaction",
        "category": "Allergic / Drug Reaction",
        "severity": "moderate",
        "icon": "💊",
        "color": "#ec4899",
        "description": (
            "Drug eruptions are skin reactions to medications — either allergic or non-allergic. "
            "They range from mild morbilliform rashes to severe reactions like Stevens-Johnson syndrome. "
            "Almost any drug can cause a skin reaction."
        ),
        "symptoms": [
            "Red, blotchy rash appearing days after starting medication",
            "Hives (urticaria) — itchy, raised welts",
            "Blistering or peeling skin (severe reactions)",
            "Fever and mucous membrane involvement (SJS/TEN)",
            "Itching or burning at the rash site",
        ],
        "causes": [
            "Allergic immune response to drug or its metabolites",
            "Common culprits: penicillin, sulfonamides, NSAIDs, anticonvulsants",
            "Drug-drug interactions",
            "Genetic susceptibility (HLA gene variants)",
        ],
        "treatments": [
            "Stop the offending drug immediately (with doctor's guidance)",
            "Antihistamines for mild itching and hives",
            "Corticosteroids for moderate reactions",
            "Emergency care (IV fluids, ICU) for SJS/TEN",
            "Document the drug allergy permanently in medical records",
        ],
        "when_to_see_doctor": (
            "Seek emergency care immediately if you develop blistering, peeling skin, "
            "mucous membrane involvement, or high fever after starting a new medication."
        ),
        "contagious": False,
        "affected_population": "Can affect anyone taking medications; estimated 2–3% of hospitalized patients",
    },
    "Infestations & Bites": {
        "friendly_name": "Insect Bites / Parasitic Infestation",
        "category": "Parasitic / Infectious",
        "severity": "mild",
        "icon": "🦟",
        "color": "#84cc16",
        "description": (
            "Skin infestations involve parasites living on or in the skin — such as scabies mites "
            "or lice — while insect bites cause local reactions from venom or saliva. Both are "
            "common, contagious, and very treatable."
        ),
        "symptoms": [
            "Intense itching, especially at night (scabies)",
            "Visible burrow tracks in the skin",
            "Red, raised bumps or blisters at bite sites",
            "Lice or nits (eggs) visible in hair",
            "Swelling, pain, or hives from stings",
        ],
        "causes": [
            "Scabies mites (Sarcoptes scabiei) burrowing in skin",
            "Head, body, or pubic lice",
            "Bedbugs, fleas, mosquitoes, spiders",
            "Close person-to-person contact or shared bedding/clothing",
        ],
        "treatments": [
            "Permethrin cream 5% for scabies",
            "Ivermectin (oral) for widespread or crusted scabies",
            "Medicated shampoos for lice (permethrin, malathion)",
            "Antihistamines and hydrocortisone for itch relief from bites",
            "Wash all bedding and clothing at high heat",
        ],
        "when_to_see_doctor": (
            "See a doctor if itching is severe and widespread, if you suspect scabies "
            "(treat all household contacts), or if a bite causes increasing pain, swelling, or infection."
        ),
        "contagious": True,
        "affected_population": "Anyone; crowded living conditions increase risk of scabies and lice",
    },
    "Lichen Disorders": {
        "friendly_name": "Lichen Rash (Inflammatory Bumps)",
        "category": "Inflammatory",
        "severity": "moderate",
        "icon": "🌿",
        "color": "#10b981",
        "description": (
            "Lichen disorders include conditions like lichen planus and lichen sclerosus — "
            "inflammatory skin conditions that cause distinctive flat-topped, shiny, itchy bumps "
            "or white patches. They can affect skin, mouth, nails, and genitals."
        ),
        "symptoms": [
            "Purple, flat-topped, shiny bumps (lichen planus)",
            "White, lacy patches in the mouth",
            "Intense itching",
            "White, thin skin with easy tearing (lichen sclerosus)",
            "Nail thinning or destruction in severe cases",
        ],
        "causes": [
            "Autoimmune — T-cell attack on skin or mucous membranes",
            "Possible link to hepatitis C (lichen planus)",
            "Certain medications can trigger lichen planus",
            "Unknown cause in most cases",
        ],
        "treatments": [
            "Topical or oral corticosteroids",
            "Topical calcineurin inhibitors for sensitive areas",
            "Antihistamines for itch relief",
            "Retinoids for widespread skin involvement",
            "Most cases resolve on their own within 1–2 years",
        ],
        "when_to_see_doctor": (
            "See a dermatologist for diagnosis (biopsy may be needed) and to rule out "
            "other conditions. Lichen sclerosus requires treatment to prevent complications."
        ),
        "contagious": False,
        "affected_population": "Most common in adults aged 30–60; lichen sclerosus more common in women",
    },
    "Lupus-Related Skin Conditions": {
        "friendly_name": "Lupus Rash (Autoimmune)",
        "category": "Autoimmune",
        "severity": "high",
        "icon": "🦋",
        "color": "#a855f7",
        "description": (
            "Lupus-related skin conditions include the classic butterfly rash (malar rash) across the "
            "cheeks and nose, discoid lupus (scarring skin lesions), and photosensitive rashes. "
            "Skin involvement is one of the most common features of systemic lupus erythematosus (SLE)."
        ),
        "symptoms": [
            "Butterfly-shaped rash across cheeks and nose",
            "Photosensitivity — rashes triggered by sunlight",
            "Discoid lesions — scarring, coin-shaped patches",
            "Hair loss (alopecia)",
            "Mouth ulcers",
        ],
        "causes": [
            "Autoimmune — the body attacks its own tissues",
            "Genetic predisposition combined with environmental triggers",
            "UV light exposure triggers flares",
            "Hormonal factors (more common in women of childbearing age)",
            "Certain medications can trigger drug-induced lupus",
        ],
        "treatments": [
            "Hydroxychloroquine (Plaquenil) — cornerstone of lupus treatment",
            "Corticosteroids for active flares",
            "Immunosuppressants (methotrexate, mycophenolate)",
            "Belimumab (biologic) for SLE",
            "Strict sun protection (SPF 50+, protective clothing)",
        ],
        "when_to_see_doctor": (
            "See a rheumatologist and dermatologist. Lupus is a systemic disease — early "
            "treatment prevents organ damage. Seek care urgently for severe flares."
        ),
        "contagious": False,
        "affected_population": "Predominantly women aged 15–44; higher prevalence in African, Asian, and Hispanic populations",
    },
    "Moles (Nevi)": {
        "friendly_name": "Mole / Birthmark",
        "category": "Benign Growth",
        "severity": "low",
        "icon": "⚫",
        "color": "#6b7280",
        "description": (
            "Moles (nevi) are common skin growths formed by clusters of pigment-producing melanocytes. "
            "Most are harmless and appear in childhood or early adulthood. However, moles should be "
            "monitored using the ABCDE rule for any signs of melanoma."
        ),
        "symptoms": [
            "Small, dark brown spots on skin",
            "Usually round or oval with smooth borders",
            "Flat or raised surface",
            "Uniform color (brown, black, pink, or skin-toned)",
            "Generally under 6mm (pencil eraser) in diameter",
        ],
        "causes": [
            "Clusters of melanocytes (pigment cells) forming in groups",
            "UV radiation can stimulate growth of new moles",
            "Genetic predisposition to having many moles",
            "Hormonal changes during puberty or pregnancy",
        ],
        "treatments": [
            "Most moles don't require treatment",
            "Surgical excision if suspicious or cosmetically bothersome",
            "Never try to remove a mole at home",
            "Use ABCDE rule for self-monitoring: Asymmetry, Border, Color, Diameter, Evolution",
            "Annual skin checks by a dermatologist",
        ],
        "when_to_see_doctor": (
            "See a dermatologist immediately if a mole changes in size, shape, color, bleeds, "
            "itches, or has irregular borders — these may be early signs of melanoma."
        ),
        "contagious": False,
        "affected_population": "Universal; average adult has 10–40 moles",
    },
    "Seborrheic Keratoses": {
        "friendly_name": "Seborrheic Keratosis (Benign Waxy Growth)",
        "category": "Benign Growth",
        "severity": "low",
        "icon": "🟤",
        "color": "#92400e",
        "description": (
            "Seborrheic keratoses are extremely common, non-cancerous skin growths that appear with age. "
            "They have a distinctive 'stuck-on' waxy appearance and can range from tan to dark brown. "
            "They are completely benign and require no treatment unless bothersome."
        ),
        "symptoms": [
            "Waxy, 'stuck-on' looking brown or black growth",
            "Rough, scaly texture with a warty surface",
            "Varies in size from very small to over an inch",
            "Usually appears on face, chest, shoulders, or back",
            "May itch occasionally but is not painful",
        ],
        "causes": [
            "Exact cause unknown; strongly associated with aging",
            "Genetic predisposition",
            "Not caused by sun exposure (unlike actinic keratosis)",
        ],
        "treatments": [
            "No treatment necessary for benign lesions",
            "Cryotherapy to freeze off if bothersome",
            "Electrocautery or laser removal",
            "Curettage (scraping off) under local anesthetic",
        ],
        "when_to_see_doctor": (
            "See a dermatologist if a lesion suddenly appears, changes rapidly, itches persistently, "
            "or bleeds — to rule out melanoma or other skin cancers."
        ),
        "contagious": False,
        "affected_population": "Very common in adults over 50; affects both sexes equally",
    },
    "Vascular Tumors": {
        "friendly_name": "Vascular Growth (Blood Vessel Spot)",
        "category": "Vascular",
        "severity": "low",
        "icon": "🫀",
        "color": "#f43f5e",
        "description": (
            "Vascular tumors are benign or malignant growths arising from blood vessels or lymphatic "
            "vessels in the skin. The most common types include hemangiomas (cherry angiomas) and "
            "pyogenic granulomas. Most are benign and harmless."
        ),
        "symptoms": [
            "Bright red, dome-shaped papules (cherry angiomas)",
            "Rapidly growing, friable red nodule (pyogenic granuloma)",
            "Strawberry-red, soft mass in infants (infantile hemangioma)",
            "Bleeding from trauma to the lesion",
            "Blue or purple discoloration in some types",
        ],
        "causes": [
            "Abnormal proliferation of blood vessel cells",
            "Genetic mutations in some hereditary syndromes",
            "Hormonal influence (more common in pregnancy)",
            "Trauma or skin injury triggering pyogenic granuloma",
        ],
        "treatments": [
            "Most cherry angiomas and hemangiomas require no treatment",
            "Laser therapy for cosmetic removal",
            "Electrocautery or surgical excision",
            "Beta-blockers (propranolol) for infantile hemangiomas",
        ],
        "when_to_see_doctor": (
            "See a doctor if a vascular lesion grows rapidly, bleeds frequently, "
            "or if you're unsure of the diagnosis."
        ),
        "contagious": False,
        "affected_population": "Cherry angiomas very common in adults over 30; hemangiomas common in infants",
    },
    "Vasculitis": {
        "friendly_name": "Vasculitis (Blood Vessel Inflammation)",
        "category": "Autoimmune / Inflammatory",
        "severity": "high",
        "icon": "🔥",
        "color": "#dc2626",
        "description": (
            "Vasculitis is inflammation of the blood vessels that can affect vessels of any size in the "
            "skin and internal organs. It causes characteristic skin findings like palpable purpura "
            "(raised purple spots) and can range from mild, localized disease to life-threatening "
            "systemic involvement."
        ),
        "symptoms": [
            "Palpable purpura — raised purple or red spots that don't blanch",
            "Ulcers or necrotic patches on skin",
            "Livedo reticularis — net-like mottled skin pattern",
            "Joint pain and swelling",
            "Fatigue, fever, and organ-specific symptoms",
        ],
        "causes": [
            "Autoimmune conditions (lupus, rheumatoid arthritis)",
            "Infections (hepatitis B or C, strep)",
            "Drug hypersensitivity reactions",
            "Inflammatory bowel disease",
            "Idiopathic in many cases",
        ],
        "treatments": [
            "Corticosteroids to control inflammation",
            "Immunosuppressants (cyclophosphamide, rituximab) for severe disease",
            "Treat underlying cause (antibiotics for infection-related)",
            "Colchicine for IgA vasculitis",
            "Wound care for ulcers",
        ],
        "when_to_see_doctor": (
            "Seek medical care promptly for any palpable purpura, as systemic vasculitis "
            "can affect kidneys, lungs, and other organs if untreated."
        ),
        "contagious": False,
        "affected_population": "Varies by type; IgA vasculitis most common in children; others in adults",
    },
    "Vitiligo": {
        "friendly_name": "Vitiligo (Loss of Skin Pigment)",
        "category": "Autoimmune",
        "severity": "low",
        "icon": "🤍",
        "color": "#e2e8f0",
        "description": (
            "Vitiligo is a chronic autoimmune condition where the immune system destroys melanocytes "
            "(pigment-producing cells), causing white patches to develop on skin. It can affect any "
            "part of the body and is not contagious or medically dangerous, but can significantly "
            "impact self-esteem."
        ),
        "symptoms": [
            "Milky-white patches of skin with sharp borders",
            "Premature whitening of hair (scalp, eyebrows, eyelashes)",
            "Loss of color in mucous membranes (mouth, eyes)",
            "Can affect any body part; often symmetrical",
            "No pain or itching in most cases",
        ],
        "causes": [
            "Autoimmune destruction of melanocytes",
            "Genetic susceptibility (family history in ~30% of cases)",
            "Triggers: severe sunburn, skin trauma, emotional stress",
            "Associated with other autoimmune conditions (thyroid disease, type 1 diabetes)",
        ],
        "treatments": [
            "Topical corticosteroids or calcineurin inhibitors to restore color",
            "Ruxolitinib cream (Opzelura) — first FDA-approved topical for vitiligo",
            "Phototherapy (NB-UVB) to stimulate repigmentation",
            "Surgical grafting for stable vitiligo",
            "Sunscreen to protect depigmented skin from UV damage",
        ],
        "when_to_see_doctor": (
            "See a dermatologist for diagnosis and treatment options. Also get screened "
            "for associated autoimmune thyroid disease and other conditions."
        ),
        "contagious": False,
        "affected_population": "Affects ~1% of the world's population; onset usually before age 30",
    },
}

MEDICAL_TO_KEY = {
    "Acne": "Acne",
    "Rosacea": "Rosacea",
    "Tinea": "Tinea",
    "Candidiasis": "Candidiasis",
    "Warts": "Warts",
    "Eczema": "Eczema",
    "Psoriasis": "Psoriasis",
    "Normal Skin": "Normal Skin",
    "Skin Cancer": "Skin Cancer",
    "Actinic Keratosis": "Actinic Keratosis",
    "Benign Tumors": "Benign Tumors",
    "Bullous Disorders": "Bullous Disorders",
    "Drug Eruptions": "Drug Eruptions",
    "Infestations & Bites": "Infestations & Bites",
    "Lichen Disorders": "Lichen Disorders",
    "Lupus-Related Skin Conditions": "Lupus-Related Skin Conditions",
    "Moles (Nevi)": "Moles (Nevi)",
    "Seborrheic Keratoses": "Seborrheic Keratoses",
    "Vascular Tumors": "Vascular Tumors",
    "Vasculitis": "Vasculitis",
    "Vitiligo": "Vitiligo",
}