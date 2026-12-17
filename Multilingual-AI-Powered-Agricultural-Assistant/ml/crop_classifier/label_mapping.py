"""
Label taxonomy, Tamil descriptions, and agronomic mapping for Paddy Doctor and Tamil Nadu crops.
"""

PADDY_CLASSES = [
    "bacterial_leaf_blight",
    "bacterial_leaf_streak",
    "bacterial_panicle_blight",
    "blast",
    "brown_spot",
    "dead_heart",
    "downy_mildew",
    "hispa",
    "normal",
    "tungro"
]

PADDY_METADATA = {
    "bacterial_leaf_blight": {
        "scientific_name": "Xanthomonas oryzae pv. oryzae",
        "tamil_name": "பாக்டீரியா இலைக்கருகல் நோய்",
        "category": "bacterial_disease",
        "symptoms_en": "Water-soaked lesions on leaf margins turning wavy yellow to straw-white with milky bacterial ooze under high humidity.",
        "symptoms_ta": "இலை ஓரங்களில் நீர் வடிந்த கோடுகள் தோன்றி, பின்னர் நெளிவு நெளிவான மஞ்சள்-வெள்ளை நிறமாக காய்ந்துவிடும்.",
        "tnau_guideline": "Avoid excess nitrogen fertilizer. Maintain field drainage. Spray Copper Hydroxide or Streptocycline as per TNAU/CIBRC standards.",
        "tnau_guideline_ta": "அதிகப்படியான தழைச்சத்தை தவிர்க்கவும். வயலில் தேங்கிய நீரை வடித்து, TNAU பரிந்துரைப்படி காப்பர் ஹைட்ராக்சைடு தெளிக்கவும்."
    },
    "bacterial_leaf_streak": {
        "scientific_name": "Xanthomonas oryzae pv. oryzicola",
        "tamil_name": "பாக்டீரியா இலைக் கோடு நோய்",
        "category": "bacterial_disease",
        "symptoms_en": "Narrow, dark-yellow to brown translucent interveinal streaks running parallel to leaf veins.",
        "symptoms_ta": "இலை நரம்புகளுக்கு இடையே பழுப்பு நிற ஒளிபுகும் நேர்கோடுகள் தோன்றும்.",
        "tnau_guideline": "Balanced potash application, spray Pseudomonas fluorescens (0.2%).",
        "tnau_guideline_ta": "சாம்பல் சத்து சீராக இடவும், சூடோமோனாஸ் புளோரசன்ஸ் 0.2% கரைசல் தெளிக்கவும்."
    },
    "bacterial_panicle_blight": {
        "scientific_name": "Burkholderia glumae",
        "tamil_name": "பாக்டீரியா கதிர் கருகல் நோய்",
        "category": "bacterial_disease",
        "symptoms_en": "Discolored florets, aborted grains, panicles remaining upright due to chaffy empty grains.",
        "symptoms_ta": "கதிர் மணிகள் நிறமாறி கருகுதல், மணிகள் பதராகி கதிர்கள் நேராக நிற்றல்.",
        "tnau_guideline": "Use certified disease-free seeds. Avoid late nitrogen application.",
        "tnau_guideline_ta": "சான்று பெற்ற விதை நெல் பயன்படுத்தவும். கதிர் வரும் தருணத்தில் தழைச்சத்து இடுவதை தவிர்க்கவும்."
    },
    "blast": {
        "scientific_name": "Magnaporthe oryzae (Pyricularia oryzae)",
        "tamil_name": "நெல் குலை நோய்",
        "category": "fungal_disease",
        "symptoms_en": "Spindle-shaped or eye-shaped lesions with grey/whitish centers and reddish-brown borders on leaves or panicle neck.",
        "symptoms_ta": "இலைகளில் கதிர் வடிவிலான அல்லது கண் போன்ற நடுவில் சாம்பல் நிறமாகவும், ஓரத்தில் பழுப்பு நிறமாகவும் உள்ள புள்ளிகள்.",
        "tnau_guideline": "Apply bio-control agent Pseudomonas fluorescens or Tricyclazole 75 WP as per TNAU schedule at early lesion detection.",
        "tnau_guideline_ta": "சூடோமோனாஸ் அல்லது ட்ரைசைக்ளசோல் 75 WP மருந்தினை TNAU வழிகாட்டுதல்படி ஆரம்ப நிலையிலேயே தெளிக்கவும்."
    },
    "brown_spot": {
        "scientific_name": "Bipolaris oryzae",
        "tamil_name": "பழுப்பு இலைப்புள்ளி நோய்",
        "category": "fungal_disease",
        "symptoms_en": "Oval or circular dark-brown spots with yellow halo across leaf blades, commonly linked to nutrient-deficient soil.",
        "symptoms_ta": "இலைகளில் உருண்டையான அல்லது நீள்வட்ட பழுப்பு நிறப் புள்ளிகள், சுற்றிலும் மஞ்சள் வளையம். பெரும்பாலும் சத்துக் குறைபாடுள்ள மண்ணில் தோன்றும்.",
        "tnau_guideline": "Improve soil fertility with balanced NPK and zinc sulphate. Seed treatment with Trichoderma viride.",
        "tnau_guideline_ta": "மண்ணின் வளத்தை மேம்படுத்த துத்தநாக சத்து மற்றும் சரிவிகித உரமிடவும். டிரைக்கோடெர்மா விரிடி மூலம் விதை நேர்த்தி செய்யவும்."
    },
    "dead_heart": {
        "scientific_name": "Scirpophaga incertulas damage symptom",
        "tamil_name": "குருத்து அழுகல் / தண்டுத்துளைப்பான் அறிகுறி",
        "category": "pest_damage",
        "symptoms_en": "Central leaf whorl dries up and turns brownish, easily pulls out from tiller during vegetative stage.",
        "symptoms_ta": "பயிரின் நடுக்குருத்து காய்ந்து பழுப்பாகி எளிதில் இழுத்தால் கழன்று வரும்.",
        "tnau_guideline": "Install pheromone traps @ 5/acre. Clip seedling leaf tips before transplanting. Apply Bacillus thuringiensis or Trichogramma egg parasitoids.",
        "tnau_guideline_ta": "ஏக்கருக்கு 5 இனக்கவர்ச்சி பொறிகள் வைக்கவும். நாற்றின் நுனியை கிள்ளி நடவு செய்யவும். ட்ரைக்கோகிரம்மா முட்டை ஒட்டுண்ணிகளை கட்டவும்."
    },
    "downy_mildew": {
        "scientific_name": "Sclerophthora macrospora",
        "tamil_name": "அடிச்சாம்பல் நோய்",
        "category": "fungal_disease",
        "symptoms_en": "Yellowish green streaks with whitish downy growth on leaf undersides during cool, humid spells.",
        "symptoms_ta": "இலையின் கீழ்ப்பகுதியில் வெண்மையான பூஞ்சாண வளர்ச்சி மற்றும் மஞ்சள் கோடுகள்.",
        "tnau_guideline": "Drain standing water. Avoid water stagnation. Spray Metalaxyl + Mancozeb if severity is high.",
        "tnau_guideline_ta": "வயலில் தண்ணீர் தேங்காமல் வடிக்கவும். பாதிப்பு அதிகமாக இருந்தால் மெட்டலாக்சில் கலவை தெளிக்கவும்."
    },
    "hispa": {
        "scientific_name": "Dicladispa armigera damage",
        "tamil_name": "இலைவண்டு / ஹிஸ்பா வண்டு தாக்கம்",
        "category": "pest_damage",
        "symptoms_en": "Parallel white streaks along leaf blade as spiny beetles scrape epidermal leaf surface, leading to blistered tips.",
        "symptoms_ta": "முள்ளுள்ள வண்டுகள் இலையின் பச்சையத்தை சுரண்டுவதால் வெண்மையான நேர்கோடுகள் தோன்றி இலைகள் காய்ந்துவிடும்.",
        "tnau_guideline": "Clip leaf tips of seedlings. Pass sweeping nets. Use Neem Seed Kernel Extract (NSKE 5%).",
        "tnau_guideline_ta": "நாற்று நுனியை கிள்ளவும். வேப்பங்கொட்டை சாறு 5% தெளிக்கவும்."
    },
    "normal": {
        "scientific_name": "Oryza sativa (Healthy)",
        "tamil_name": "ஆரோக்கியமான நெல் பயிர்",
        "category": "healthy",
        "symptoms_en": "Vibrant uniform green leaves, sturdy tillers, no active necrotic spots or pest feeding marks.",
        "symptoms_ta": "சீரான பசுமையான இலைகள், திடமான தூர், புள்ளிகளோ அல்லது பூச்சி கடித்த தடங்களோ இல்லை.",
        "tnau_guideline": "Maintain standard alternate wetting and drying (AWD) irrigation and STCR soil-test based balanced nutrition.",
        "tnau_guideline_ta": "நிலையான நீர் நிர்வாகம் (AWD) மற்றும் மண் பரிசோதனை அடிப்படையிலான சரிவிகித உர நிர்வாகத்தை தொடரவும்."
    },
    "tungro": {
        "scientific_name": "Rice Tungro Bacilliform Virus (RTBV) & Spherical Virus (RTSV)",
        "tamil_name": "துங்ரோ நச்சுயிரி (வைரஸ் நோய்)",
        "category": "viral_disease",
        "symptoms_en": "Stunted tillers, leaf discoloration starting from tip turning bright orange-yellow, reduced root mass.",
        "symptoms_ta": "செடிகள் குட்டையாதல், இலை நுனி ஆரஞ்சு-மஞ்சள் நிறமாக மாறுதல், வேர் வளர்ச்சி குறைதல்.",
        "tnau_guideline": "Manage green leafhopper vector (Nephotettix virescens) using light traps and neem oil (3%). Rogue out severely infected clumps.",
        "tnau_guideline_ta": "பச்சை தத்துப்பூச்சியை கட்டுப்படுத்த விளக்கு பொறி அமைக்கவும் மற்றும் 3% வேப்பெண்ணெய் தெளிக்கவும். தீவிரமாக தாக்கப்பட்ட செடிகளை அப்புறப்படுத்தவும்."
    }
}
