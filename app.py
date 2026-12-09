import streamlit as st
from PIL import Image
import hashlib

# =====================================
# PAGE CONFIG
# =====================================
st.set_page_config(
    page_title="SweetScan ♡",
    page_icon="🍓",
    layout="wide"
)

# =====================================
# PINK CHOCO THEME (SOFT HIGHLIGHTS)
# =====================================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Playfair+Display:wght@600;700;800&display=swap');

/* GLOBAL BACKGROUND & BASE TEXT */
.stApp {
    background: linear-gradient(180deg, #FDECEF 0%, #F9DCE3 100%);
    color: #3D1E16 !important;
    font-family: 'DM Sans', sans-serif;
}

#MainMenu, footer, header {
    visibility: hidden;
}

.block-container {
    max-width: 1100px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* FORCE ALL STREAMLIT TEXT & CAPTIONS TO BE VISIBLE DARK CHOCOLATE */
p, span, label, div, small, .stMarkdown, [data-testid="stCaptionContainer"] {
    color: #3D1E16;
}

/* HERO BANNER */
.hero {
    background: linear-gradient(135deg, #FFF7F9 0%, #FAD6E0 60%, #F6C6D3 100%);
    border: 1.5px solid #E2A9B8;
    border-radius: 28px;
    padding: 40px 20px;
    text-align: center;
    box-shadow: 0 8px 24px rgba(92, 46, 34, 0.08);
}

.hero-title {
    font-family: 'Playfair Display', serif;
    font-size: 56px;
    font-weight: 800;
    color: #3D1E16;
    margin: 4px 0;
    letter-spacing: -0.5px;
}

.hero-subtitle {
    color: #5C2E22;
    font-size: 17px;
    font-weight: 500;
    margin-top: 6px;
}

.hero-decoration {
    display: inline-block;
    background-color: #FFF7F9;
    border: 1px solid #D99AA9;
    color: #5C2E22 !important;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 3.5px;
    padding: 6px 18px;
    border-radius: 50px;
    margin-top: 16px;
}

/* SECTION HEADINGS */
.section-heading {
    color: #3D1E16;
    font-family: 'Playfair Display', serif;
    font-size: 26px;
    font-weight: 800;
    margin-bottom: 14px;
}

/* WHITE & CREAM CARDS */
.panel {
    background: #FFF9FA;
    border: 1.5px solid #E8B5C2;
    border-radius: 24px;
    padding: 26px;
    box-shadow: 0 6px 18px rgba(92, 46, 34, 0.06);
    min-height: 260px;
}

/* TABS STYLING (UPLOAD VS CAMERA) */
.stTabs [data-baseweb="tab-list"] {
    gap: 8px;
    background-color: #F8D7E0;
    padding: 6px;
    border-radius: 16px;
    border: 1px solid #E2A9B8;
}

.stTabs [data-baseweb="tab"] {
    border-radius: 12px;
    padding: 8px 16px;
    font-weight: 700;
    color: #5C2E22 !important;
}

.stTabs [aria-selected="true"] {
    background-color: #FFF9FA !important;
    color: #3D1E16 !important;
    box-shadow: 0 2px 8px rgba(92, 46, 34, 0.08);
}

.stTabs [aria-selected="true"] p {
    color: #3D1E16 !important;
}

/* FILE UPLOADER & CAMERA */
[data-testid="stFileUploader"] section {
    background-color: #FFF9FA !important;
    border: 1.5px dashed #C78D9C !important;
    border-radius: 18px !important;
    padding: 18px !important;
}

[data-testid="stFileUploader"] small,
[data-testid="stFileUploader"] span,
[data-testid="stFileUploader"] label {
    color: #3D1E16 !important;
    font-weight: 600 !important;
}

/* MAKE THE "UPLOAD" / "BROWSE FILES" BUTTON & ITS TEXT WHITE */
[data-testid="stFileUploader"] button,
[data-testid="stFileUploader"] button *,
[data-testid="stFileUploaderDropzone"] button,
[data-testid="stFileUploaderDropzone"] button * {
    background-color: #5C2E22 !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 10px !important;
    font-weight: 700 !important;
}

/* PRIMARY SCAN BUTTON */
.stButton > button {
    background: linear-gradient(135deg, #5C2E22, #783E2F);
    color: #FFF9FA !important;
    border: 1.5px solid #5C2E22;
    border-radius: 16px;
    width: 100%;
    min-height: 50px;
    font-size: 16px;
    font-weight: 700;
    letter-spacing: 0.4px;
    box-shadow: 0 5px 14px rgba(92, 46, 34, 0.16);
    transition: all 0.2s ease;
}

.stButton > button p {
    color: #FFF9FA !important;
}

.stButton > button:hover {
    background: linear-gradient(135deg, #7A4333, #C67A90);
    border-color: #6E3B2C;
    box-shadow: 0 7px 18px rgba(110, 59, 44, 0.2);
}

/* RESULT CARD */
.result-card {
    background: linear-gradient(145deg, #FFF8FA, #FADCE4);
    border: 1.5px solid #E2A9B8;
    border-radius: 22px;
    padding: 28px 18px;
    text-align: center;
    margin-top: 14px;
    box-shadow: 0 6px 18px rgba(92, 46, 34, 0.08);
}

.result-small {
    color: #6E3B2C;
    font-size: 12px;
    font-weight: 800;
    letter-spacing: 2.5px;
}

.result-name {
    color: #3D1E16;
    font-family: 'Playfair Display', serif;
    font-size: 36px;
    font-weight: 800;
    margin: 8px 0;
}

.result-score {
    display: inline-block;
    background-color: #F7CFD9;
    border: 1px solid #D99AA9;
    color: #3D1E16 !important;
    padding: 5px 16px;
    border-radius: 20px;
    font-size: 14px;
    font-weight: 700;
    margin-top: 4px;
}

/* PROGRESS BAR */
[data-testid="stProgress"] > div > div > div > div {
    background-color: #C97A90 !important;
}

/* DESSERT CLASS CARDS */
.dessert-card {
    background: #FFF9FA;
    border: 1.5px solid #E5B2BF;
    border-radius: 20px;
    text-align: center;
    padding: 18px 8px;
    box-shadow: 0 4px 12px rgba(92, 46, 34, 0.05);
    transition: transform 0.2s ease, border-color 0.2s ease;
}

.dessert-card:hover {
    transform: translateY(-3px);
    border-color: #B87B8B;
}

.dessert-emoji {
    font-size: 34px;
    margin-bottom: 6px;
}

.dessert-name {
    color: #3D1E16;
    font-size: 14px;
    font-weight: 700;
}

/* INFO NOTE BOX */
.pink-note {
    background: #FFF9FA;
    border: 1.5px solid #E5B2BF;
    border-radius: 16px;
    padding: 15px;
    color: #3D1E16;
    text-align: center;
    font-size: 14px;
    font-weight: 600;
}

/* ALERT BOXES */
[data-testid="stAlert"] {
    background-color: #FFF9FA !important;
    border: 1.5px solid #D99AA9 !important;
    color: #3D1E16 !important;
    border-radius: 14px !important;
}

/* FOOTER */
.footer {
    color: #5C2E22;
    font-size: 13px;
    font-weight: 500;
    text-align: center;
    padding-top: 28px;
    border-top: 1px dashed #D49BA9;
    margin-top: 35px;
}

div[data-testid="stImage"] img {
    border-radius: 18px;
    border: 1.5px solid #E2A9B8;
}
</style>
""", unsafe_allow_html=True)


# =====================================
# HERO HEADER
# =====================================
st.markdown("""
<div class="hero">
    <div style="font-size:28px;">🎀 ♡ 🍓 ♡ 🍫</div>
    <h1 class="hero-title">SweetScan</h1>
    <div class="hero-subtitle">
        A little sweetness, powered by artificial intelligence.
    </div>
    <div class="hero-decoration">
        ✿ DESSERT IDENTIFIER ✿
    </div>
</div>
""", unsafe_allow_html=True)

st.write("")

st.markdown("""
<div style="text-align:center; padding:12px 0 22px;">
    <div style="
        font-family:'Playfair Display',serif;
        color:#3D1E16;
        font-size:28px;
        font-weight:800;">
        Let's find your sweet treat ♡
    </div>
    <div style="color:#5C2E22; font-size:15px; font-weight:500; margin-top:6px;">
        Upload or snap a dessert photo and let SweetScan work its choco-berry magic!
    </div>
</div>
""", unsafe_allow_html=True)


# =====================================
# UPLOAD AND PREVIEW
# =====================================
left, right = st.columns([1, 1], gap="large")

with left:
    st.markdown(
        '<div class="section-heading">🍫 Your dessert photo</div>',
        unsafe_allow_html=True
    )

    upload_tab, camera_tab = st.tabs([
        "📁 Upload Photo",
        "📸 Take Photo"
    ])

    with upload_tab:
        uploaded_file = st.file_uploader(
            "Choose a dessert image (JPG, JPEG, PNG)",
            type=["jpg", "jpeg", "png"]
        )

    with camera_tab:
        camera_file = st.camera_input(
            "Take a picture of your dessert"
        )

    # Use whichever image the user provides
    active_file = camera_file if camera_file is not None else uploaded_file

    if active_file is not None:
        image_bytes = active_file.getvalue()
        image_signature = hashlib.md5(image_bytes).hexdigest()

        if st.session_state.get("image_signature") != image_signature:
            st.session_state.image_signature = image_signature
            st.session_state.prediction = None
            st.session_state.confidence = None

        image = Image.open(active_file).convert("RGB")

        st.image(
            image,
            caption="Your lovely dessert ♡",
            use_container_width=True
        )

        st.success("🍓 Your image is ready to scan!")

    else:
        st.markdown("""
        <div class="panel" style="
            text-align:center;
            display:flex;
            flex-direction:column;
            justify-content:center;
            align-items:center;
            margin-top: 12px;">
            <div style="font-size:56px;">🍓</div>
            <h3 style="color:#3D1E16; font-family:'Playfair Display', serif; margin: 8px 0;">
                Sweet things belong here!
            </h3>
            <p style="color:#5C2E22; font-size:14px; font-weight:500;">
                Upload a JPG/PNG or use your camera to get started.
            </p>
            <div style="font-size:20px; margin-top:6px;">🍫 🎀 🍓</div>
        </div>
        """, unsafe_allow_html=True)


# =====================================
# PREDICTION RESULT
# =====================================
DESSERT_EMOJIS = {
    "Cheesecake": "🍰",
    "Cupcake": "🧁",
    "Waffle": "🧇",
    "Ice Cream": "🍦",
    "Brownies": "🍫"
}

with right:
    st.markdown(
        '<div class="section-heading">🍓 Your sweet result</div>',
        unsafe_allow_html=True
    )

    if active_file is not None:
        st.markdown("""
        <div class="pink-note">
            🍫 Ready to discover what's in your picture?
            <br>
            Click the button below to scan your dessert!
        </div>
        """, unsafe_allow_html=True)

        st.write("")

        if st.button("🎀  Scan my dessert  ♡"):
            # TEMPORARY DEMO RESULT
            # Replace this with your actual CNN model prediction later.
            st.session_state.prediction = "Cheesecake"
            st.session_state.confidence = 96.5

        if st.session_state.get("prediction"):
            pred_label = st.session_state.prediction
            pred_emoji = DESSERT_EMOJIS.get(pred_label, "🍰")

            st.markdown(f"""
            <div class="result-card">
                <div style="font-size:42px;">{pred_emoji} ♡</div>
                <div class="result-small">YOUR DESSERT IS...</div>
                <div class="result-name">
                    {pred_label}
                </div>
                <div class="result-score">
                    Confidence: {st.session_state.confidence}%
                </div>
                <div style="font-size:19px; margin-top:14px;">
                    ✿ 🍓 🍫 🍓 ✿
                </div>
            </div>
            """, unsafe_allow_html=True)

            st.write("")
            st.progress(st.session_state.confidence / 100)

            st.caption(
                "Note: Demo result only. Actual CNN predictions will be connected later."
            )

    else:
        st.markdown("""
        <div class="panel" style="
            text-align:center;
            display:flex;
            flex-direction:column;
            justify-content:center;
            align-items:center;">
            <div style="font-size:56px;">🍮</div>
            <h3 style="color:#3D1E16; font-family:'Playfair Display', serif; margin: 8px 0;">
                Waiting for something sweet...
            </h3>
            <p style="color:#5C2E22; font-size:14px; font-weight:500;">
                Your prediction and confidence score will appear right here.
            </p>
            <div style="font-size:20px; margin-top:6px;">♡ 🎀 ♡</div>
        </div>
        """, unsafe_allow_html=True)


# =====================================
# SUPPORTED DESSERTS
# =====================================
st.write("")
st.write("")

st.markdown("""
<div style="text-align:center; padding:10px 0 18px;">
    <div style="
        font-family:'Playfair Display',serif;
        font-size:26px;
        color:#3D1E16;
        font-weight:800;">
        Our little dessert collection
    </div>
    <div style="font-size:14px; color:#5C2E22; font-weight:500;">
        Five sweet categories waiting to be discovered ♡
    </div>
</div>
""", unsafe_allow_html=True)

desserts = [
    ("🍰", "Cheesecake"),
    ("🧁", "Cupcake"),
    ("🧇", "Waffle"),
    ("🍦", "Ice Cream"),
    ("🍫", "Brownies")
]

cols = st.columns(5)

for col, (emoji, name) in zip(cols, desserts):
    with col:
        st.markdown(f"""
        <div class="dessert-card">
            <div class="dessert-emoji">{emoji}</div>
            <div class="dessert-name">{name}</div>
        </div>
        """, unsafe_allow_html=True)


# =====================================
# FOOTER
# =====================================
st.markdown("""
<div class="footer">
    <div style="font-size:22px; margin-bottom:8px;">
        🎀 ♡ 🍓 ♡ 🍫
    </div>
    <b style="color:#3D1E16; font-size:15px;">SweetScan</b>
    <br>
    Dessert Classification Using Convolutional Neural Networks
    <br><br>
    Made with love & chocolate by <b>SweetScan Team</b>
</div>
""", unsafe_allow_html=True)