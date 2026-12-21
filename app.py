import streamlit as st
import tensorflow as tf
import numpy as np
import json
from PIL import Image
from pathlib import Path

# --------------------------------------------------
# Page configuration
# --------------------------------------------------
st.set_page_config(
    page_title="Rice Leaf AI | Disease Detection",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# --------------------------------------------------
# Premium dark-green / black visual theme
# --------------------------------------------------
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@400;500;600;700;800&display=swap');

    :root {
        --bg: #07110d;
        --panel: #0d1b14;
        --panel-soft: #10231a;
        --line: rgba(163, 190, 170, 0.14);
        --text: #edf5ef;
        --muted: #9aada0;
        --green: #8bd6a3;
        --green-strong: #42b978;
    }

    html, body, [class*="css"] {
        font-family: 'DM Sans', sans-serif;
    }

    .stApp {
        background:
            radial-gradient(ellipse at 15% 0%, rgba(39, 112, 72, 0.20), transparent 34%),
            radial-gradient(ellipse at 95% 15%, rgba(27, 79, 52, 0.16), transparent 28%),
            var(--bg);
        color: var(--text);
    }

    [data-testid="stHeader"] {
        background: rgba(7, 17, 13, 0.75);
    }

    [data-testid="stToolbar"] { right: 1rem; }

    .block-container {
        max-width: 1120px;
        padding-top: 2.2rem;
        padding-bottom: 3rem;
    }

    h1, h2, h3 {
        font-family: 'Manrope', sans-serif !important;
        color: var(--text) !important;
        letter-spacing: -0.035em;
    }

    p, label, li, .stMarkdown {
        color: var(--text);
    }

    .topline {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 1rem;
        padding: 0.2rem 0 1.5rem 0;
        border-bottom: 1px solid var(--line);
        margin-bottom: 2.2rem;
    }

    .brand {
        display: flex;
        align-items: center;
        gap: 0.7rem;
        color: var(--text);
        font-family: 'Manrope', sans-serif;
        font-weight: 800;
        letter-spacing: -0.02em;
        font-size: 1rem;
    }

    .brand-mark {
        display: grid;
        place-items: center;
        width: 38px;
        height: 38px;
        border-radius: 12px;
        color: #07110d;
        background: linear-gradient(135deg, #a6e8b8, #42b978);
        font-size: 1.2rem;
    }

    .top-tag {
        color: var(--green);
        border: 1px solid rgba(139, 214, 163, 0.25);
        background: rgba(66, 185, 120, 0.08);
        border-radius: 999px;
        padding: 0.38rem 0.75rem;
        font-size: 0.75rem;
        font-weight: 700;
        letter-spacing: 0.06em;
        text-transform: uppercase;
    }

    .hero-kicker {
        color: var(--green);
        text-transform: uppercase;
        letter-spacing: 0.16em;
        font-size: 0.72rem;
        font-weight: 700;
        margin-bottom: 0.8rem;
    }

    .hero-title {
        font-family: 'Manrope', sans-serif;
        font-size: clamp(2.3rem, 5vw, 4.1rem);
        line-height: 1.06;
        letter-spacing: -0.065em;
        font-weight: 800;
        color: #f1f7f2;
        margin: 0 0 1rem 0;
    }

    .hero-title span { color: var(--green); }

    .hero-copy {
        color: var(--muted);
        max-width: 650px;
        font-size: 1.02rem;
        line-height: 1.75;
        margin-bottom: 1.5rem;
    }

    .meta-row {
        display: flex;
        flex-wrap: wrap;
        gap: 0.55rem;
        margin: 1.2rem 0 2rem 0;
    }

    .meta-pill {
        border: 1px solid var(--line);
        background: rgba(255,255,255,0.025);
        color: #c5d5c9;
        border-radius: 999px;
        padding: 0.42rem 0.75rem;
        font-size: 0.78rem;
    }

    .section-label {
        color: var(--green);
        font-size: 0.72rem;
        font-weight: 700;
        letter-spacing: 0.14em;
        text-transform: uppercase;
        margin-bottom: 0.45rem;
    }

    .section-title {
        color: var(--text);
        font-family: 'Manrope', sans-serif;
        font-size: 1.45rem;
        font-weight: 750;
        letter-spacing: -0.04em;
        margin-bottom: 0.35rem;
    }

    .section-copy {
        color: var(--muted);
        font-size: 0.9rem;
        line-height: 1.6;
        margin-bottom: 1.2rem;
    }

    [data-testid="stFileUploader"] {
        background: linear-gradient(145deg, rgba(18, 42, 29, 0.85), rgba(10, 24, 17, 0.9));
        border: 1px dashed rgba(139, 214, 163, 0.42);
        border-radius: 18px;
        padding: 1rem;
    }

    [data-testid="stFileUploader"] section {
        border: none;
        background: transparent;
    }

    [data-testid="stFileUploader"] small,
    [data-testid="stFileUploader"] span {
        color: #b9cbbf !important;
    }

    [data-testid="stImage"] img {
        border-radius: 16px;
        border: 1px solid var(--line);
    }

    .stButton > button {
        width: 100%;
        border: 1px solid rgba(139, 214, 163, 0.35);
        border-radius: 12px;
        min-height: 3rem;
        color: #06120b;
        background: linear-gradient(135deg, #a4e6b6, #58c887);
        font-weight: 800;
        letter-spacing: 0.01em;
        transition: all 160ms ease;
    }

    .stButton > button:hover {
        color: #06120b;
        border-color: #c2f4cf;
        background: linear-gradient(135deg, #c2f4cf, #70d99a);
        transform: translateY(-1px);
    }

    .result-card {
        background: linear-gradient(145deg, rgba(18, 43, 29, 0.96), rgba(10, 25, 17, 0.98));
        border: 1px solid rgba(139, 214, 163, 0.25);
        border-radius: 18px;
        padding: 1.35rem 1.4rem;
        margin: 0.6rem 0 1rem 0;
    }

    .result-label {
        color: var(--green);
        font-size: 0.72rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.14em;
        margin-bottom: 0.55rem;
    }

    .result-name {
        color: #f1f8f3;
        font-family: 'Manrope', sans-serif;
        font-size: clamp(1.5rem, 3vw, 2.1rem);
        font-weight: 800;
        letter-spacing: -0.045em;
        margin-bottom: 0.3rem;
    }

    .confidence-number {
        color: var(--green);
        font-family: 'Manrope', sans-serif;
        font-size: 2rem;
        font-weight: 800;
        letter-spacing: -0.04em;
    }

    .prob-row {
        display: flex;
        justify-content: space-between;
        gap: 1rem;
        color: #dce9df;
        font-size: 0.88rem;
        margin: 0.9rem 0 0.35rem 0;
    }

    .prob-track {
        height: 8px;
        width: 100%;
        border-radius: 99px;
        overflow: hidden;
        background: #1c3024;
    }

    .prob-fill {
        height: 100%;
        border-radius: 99px;
        background: linear-gradient(90deg, #3da96c, #a3e6b5);
    }

    .info-card {
        height: 100%;
        background: rgba(15, 32, 22, 0.82);
        border: 1px solid var(--line);
        border-radius: 15px;
        padding: 1rem 1.05rem;
    }

    .info-title {
        color: #dce9df;
        font-size: 0.78rem;
        margin-bottom: 0.35rem;
    }

    .info-value {
        color: var(--green);
        font-family: 'Manrope', sans-serif;
        font-size: 1.05rem;
        font-weight: 800;
    }

    [data-testid="stExpander"] {
        border: 1px solid var(--line);
        border-radius: 12px;
        background: rgba(12, 27, 18, 0.65);
    }

    [data-testid="stAlert"] {
        border-radius: 12px;
    }

    hr {
        border-color: var(--line) !important;
    }

    .footer {
        border-top: 1px solid var(--line);
        margin-top: 3rem;
        padding-top: 1.2rem;
        color: #82988a;
        font-size: 0.78rem;
        text-align: center;
        line-height: 1.7;
    }

    @media (max-width: 700px) {
        .block-container { padding-left: 1rem; padding-right: 1rem; }
        .topline { margin-bottom: 1.5rem; }
        .top-tag { display: none; }
    }
    </style>
    """,
    unsafe_allow_html=True
)

# --------------------------------------------------
# File paths
# --------------------------------------------------
APP_DIR = Path(__file__).resolve().parent

MODEL_PATH = APP_DIR / "MobileNetV2_Rice_Leaf_Disease.keras"
CLASS_NAMES_PATH = APP_DIR / "class_names.json"


# --------------------------------------------------
# Load model
# --------------------------------------------------
@st.cache_resource
def load_model():
    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            f"Model file not found: {MODEL_PATH}"
        )

    return tf.keras.models.load_model(MODEL_PATH)


# --------------------------------------------------
# Load class names
# --------------------------------------------------
@st.cache_data
def load_class_names():
    if not CLASS_NAMES_PATH.exists():
        raise FileNotFoundError(
            f"Class names file not found: {CLASS_NAMES_PATH}"
        )

    with open(CLASS_NAMES_PATH, "r", encoding="utf-8") as file:
        return json.load(file)


# --------------------------------------------------
# Initialize model and class names
# --------------------------------------------------
try:
    model = load_model()
    class_names = load_class_names()

except Exception as error:
    st.error(f"Unable to load model: {error}")
    st.stop()


# --------------------------------------------------
# Verify class mapping
# --------------------------------------------------
EXPECTED_CLASSES = [
    "Bacterial leaf blight",
    "Brown spot",
    "Leaf smut"
]

if class_names != EXPECTED_CLASSES:
    st.error("Class names do not match the training order.")
    st.stop()

if len(class_names) != model.output_shape[-1]:
    st.error("Model output and class count mismatch.")
    st.stop()


# --------------------------------------------------
# Premium application header
# --------------------------------------------------
st.markdown(
    """
    <div class="topline">
        <div class="brand">
            <div class="brand-mark">🌿</div>
            <div>RICELEAF <span style="color:#8bd6a3;">AI</span></div>
        </div>
        <div class="top-tag">AI-powered plant health</div>
    </div>
    <div class="hero-kicker">Intelligent crop health screening</div>
    <div class="hero-title">Understand your leaf.<br><span>Protect your harvest.</span></div>
    <div class="hero-copy">
        Upload a rice leaf image to screen for three common diseases.
        Get an instant model prediction with class-wise confidence scores.
    </div>
    <div class="meta-row">
        <span class="meta-pill">MobileNetV2 model</span>
        <span class="meta-pill">224 × 224 image input</span>
        <span class="meta-pill">3 supported disease classes</span>
    </div>
    """,
    unsafe_allow_html=True
)

# --------------------------------------------------
# Main upload and information layout
# --------------------------------------------------
left_col, right_col = st.columns([1.08, 0.92], gap="large")

with left_col:
    st.markdown('<div class="section-label">01 / Image input</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-title">Upload a leaf image</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-copy">Choose a clear JPG, JPEG or PNG image. '
        'For best results, keep the leaf visible and well lit.</div>',
        unsafe_allow_html=True
    )

    uploaded_file = st.file_uploader(
        "Drop your rice leaf image here",
        type=["jpg", "jpeg", "png"],
        label_visibility="collapsed"
    )

    if uploaded_file is not None:
        try:
            original_img = Image.open(uploaded_file).convert("RGB")
        except Exception as error:
            st.error(f"Could not read image: {error}")
            st.stop()

        st.image(
            original_img,
            caption="Uploaded rice leaf image",
            use_container_width=True
        )

        predict_clicked = st.button("Analyze leaf image  →", type="primary")
    else:
        st.markdown(
            """
            <div class="info-card" style="margin-top:0.8rem;">
                <div class="info-title">SUPPORTED IMAGE FORMATS</div>
                <div class="info-value">JPG · JPEG · PNG</div>
                <p style="color:#9aada0;font-size:0.84rem;margin:0.65rem 0 0 0;">
                    Upload one rice leaf image to begin the screening process.
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )
        predict_clicked = False

with right_col:
    st.markdown('<div class="section-label">02 / Model overview</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-title">Built for focused screening</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-copy">The model returns one predicted class and '
        'probability scores for the supported categories.</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <div class="info-card" style="margin-bottom:0.7rem;">
            <div class="info-title">DEEP LEARNING ARCHITECTURE</div>
            <div class="info-value">MobileNetV2</div>
        </div>
        <div class="info-card" style="margin-bottom:0.7rem;">
            <div class="info-title">MODEL INPUT SIZE</div>
            <div class="info-value">224 × 224 × 3</div>
        </div>
        <div class="info-card">
            <div class="info-title">SUPPORTED DISEASES</div>
            <div style="color:#dce9df;line-height:1.9;font-size:0.88rem;">
                <span style="color:#8bd6a3;">01</span> &nbsp; Bacterial leaf blight<br>
                <span style="color:#8bd6a3;">02</span> &nbsp; Brown spot<br>
                <span style="color:#8bd6a3;">03</span> &nbsp; Leaf smut
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

# --------------------------------------------------
# Image processing and prediction
# --------------------------------------------------
if uploaded_file is not None and predict_clicked:

    # Resize image
    resized_img = original_img.resize(
        (224, 224),
        resample=Image.Resampling.BICUBIC
    )

    # Convert image to NumPy array
    img_array = np.asarray(
        resized_img,
        dtype=np.float32
    )

    # Add batch dimension
    img_array = np.expand_dims(
        img_array,
        axis=0
    )

    # Normalize pixel values
    img_array = img_array / 255.0

    # Model prediction
    prediction = model.predict(
        img_array,
        verbose=0
    )[0]

    # Get predicted class
    predicted_index = int(np.argmax(prediction))

    confidence = float(
        prediction[predicted_index]
    ) * 100.0

    # --------------------------------------------------
    # Premium prediction result presentation
    # --------------------------------------------------
    st.markdown("---")
    st.markdown('<div class="section-label">03 / Analysis result</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-title">Prediction summary</div>', unsafe_allow_html=True)

    result_col, confidence_col = st.columns([1.4, 0.6], gap="medium")

    with result_col:
        st.markdown(
            f"""
            <div class="result-card">
                <div class="result-label">Predicted disease</div>
                <div class="result-name">{class_names[predicted_index]}</div>
                <div style="color:#9aada0;font-size:0.84rem;">
                    Highest scoring class from the model output
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with confidence_col:
        st.markdown(
            f"""
            <div class="result-card">
                <div class="result-label">Confidence score</div>
                <div class="confidence-number">{confidence:.2f}%</div>
                <div style="color:#9aada0;font-size:0.84rem;">Model output probability</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown('<div class="section-title" style="font-size:1.12rem;">Class probability breakdown</div>', unsafe_allow_html=True)

    for index, name in enumerate(class_names):
        probability = float(prediction[index]) * 100
        st.markdown(
            f"""
            <div class="prob-row">
                <span>{name}</span>
                <strong>{probability:.2f}%</strong>
            </div>
            <div class="prob-track">
                <div class="prob-fill" style="width:{probability:.2f}%;"></div>
            </div>
            """,
            unsafe_allow_html=True
        )

    # Confidence warning
    if confidence < 60:
        st.warning(
            "The model confidence is relatively low. "
            "Try uploading a clear rice leaf image."
        )

    # Technical details
    with st.expander("View technical details"):
        st.write("Model Output:", prediction.tolist())
        st.write("Input Tensor Shape:", img_array.shape)
        st.write("Input Minimum:", float(img_array.min()))
        st.write("Input Maximum:", float(img_array.max()))
        st.write("Predicted Class Index:", predicted_index)

# --------------------------------------------------
# Disclaimer and footer
# --------------------------------------------------
st.markdown(
    """
    <div class="footer">
        <strong style="color:#b9d9c2;">RICELEAF AI</strong><br>
        This tool is an educational image-classification prototype.
        Predictions are not a confirmed agricultural diagnosis. Verify results
        with a qualified agricultural expert before taking crop-treatment decisions.
    </div>
    """,
    unsafe_allow_html=True
)
