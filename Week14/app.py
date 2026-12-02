from pathlib import Path

import joblib
import numpy as np
import pandas as pd
import streamlit as st
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split

# ------------------------------------------------------------------ Page setup
st.set_page_config(
    page_title="Digit Classifier",
    page_icon="🔢",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
        .block-container {padding-top: 2rem; max-width: 1100px;}
        #MainMenu, footer {visibility: hidden;}

        .hero {
            padding: 1.6rem 2rem;
            border-radius: 16px;
            background: linear-gradient(135deg, #4f46e5 0%, #7c3aed 100%);
            color: #fff;
            margin-bottom: 1.5rem;
        }
        .hero h1 {margin: 0; font-size: 2rem; font-weight: 700; color: #fff;}
        .hero p {margin: .4rem 0 0; opacity: .9; font-size: 1rem;}

        .result {
            text-align: center;
            padding: 1.4rem 1rem;
            border-radius: 14px;
            border: 1px solid rgba(128,128,128,.25);
        }
        .result .digit {font-size: 4.5rem; font-weight: 800; line-height: 1;}
        .result .label {font-size: .8rem; letter-spacing: .08em;
                        text-transform: uppercase; opacity: .65;}
        .badge {
            display: inline-block; padding: .25rem .8rem; border-radius: 999px;
            font-size: .85rem; font-weight: 600; margin-top: .8rem;
        }
        .ok  {background: #dcfce7; color: #166534;}
        .bad {background: #fee2e2; color: #991b1b;}
    </style>
    """,
    unsafe_allow_html=True,
)


# ------------------------------------------------------------------ Data/model
@st.cache_resource(show_spinner="Loading model…")
def load_pipeline(path: Path):
    return joblib.load(path)


@st.cache_data(show_spinner=False)
def load_held_out():
    digits = load_digits()
    X = digits.images.reshape(len(digits.images), -1)
    y = digits.target
    _, X_test, _, y_test = train_test_split(
        X, y, test_size=0.20, stratify=y, random_state=42
    )
    return X_test, y_test


def class_scores(pipeline, row):
    """Return a probability-like score per class, or None if unavailable."""
    if hasattr(pipeline, "predict_proba"):
        return pipeline.predict_proba(row)[0]
    if hasattr(pipeline, "decision_function"):
        d = pipeline.decision_function(row)[0]
        e = np.exp(d - d.max())
        return e / e.sum()
    return None


def upscale(img_8x8, factor=32):
    return np.kron(img_8x8 / 16.0, np.ones((factor, factor)))


WEEK = Path(__file__).resolve().parent
model_path = WEEK / "digit_pipeline.joblib"
if not model_path.exists():
    st.error("Model file not found. Run `training.py` first to create `digit_pipeline.joblib`.")
    st.stop()

pipeline = load_pipeline(model_path)
X_test, y_test = load_held_out()
n = len(X_test)

# ------------------------------------------------------------------ State
if "idx" not in st.session_state:
    st.session_state.idx = 0
if "result" not in st.session_state:
    st.session_state.result = None


def pick_random():
    st.session_state.idx = int(np.random.randint(0, n))


# ------------------------------------------------------------------ Sidebar
with st.sidebar:
    st.header("⚙️ Controls")
    st.number_input("Held-out image index", 0, n - 1, step=1, key="idx")
    st.button("🎲 Random image", on_click=pick_random, use_container_width=True)
    st.divider()
    st.subheader("About")
    st.caption(
        f"Model: **{type(pipeline).__name__}**  \n"
        f"Held-out images: **{n}**  \n"
        "Dataset: scikit-learn Digits (8×8 pixels)"
    )

index = int(st.session_state.idx)
one_image = X_test[index].reshape(8, 8)

# ------------------------------------------------------------------ Header
st.markdown(
    """
    <div class="hero">
        <h1>🔢 Handwritten Digit Classifier</h1>
        <p>Pick a held-out image, run the model, and compare its prediction with the true label.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

left, right = st.columns([1, 1.2], gap="large")

# ------------------------------------------------------------------ Left: image
with left:
    st.markdown("##### Input image")
    st.image(upscale(one_image), width=320, caption=f"Held-out image #{index}", clamp=True)
    predict_clicked = st.button("🔍 Predict digit", type="primary", use_container_width=True)

# ------------------------------------------------------------------ Predict
if predict_clicked:
    row = one_image.reshape(1, -1)
    pred = int(pipeline.predict(row)[0])
    st.session_state.result = {
        "index": index,
        "pred": pred,
        "scores": class_scores(pipeline, row),
    }

# ------------------------------------------------------------------ Right: result
with right:
    st.markdown("##### Prediction")
    res = st.session_state.result

    if res is None or res["index"] != index:
        st.info("Click **Predict digit** to see the model's output for this image.")
    else:
        true_label = int(y_test[index])
        correct = res["pred"] == true_label

        c1, c2 = st.columns(2)
        c1.markdown(
            f'<div class="result"><div class="label">Predicted</div>'
            f'<div class="digit">{res["pred"]}</div></div>',
            unsafe_allow_html=True,
        )
        c2.markdown(
            f'<div class="result"><div class="label">Recorded label</div>'
            f'<div class="digit">{true_label}</div></div>',
            unsafe_allow_html=True,
        )

        badge = (
            '<span class="badge ok">✓ Correct</span>'
            if correct
            else '<span class="badge bad">✗ Incorrect</span>'
        )
        st.markdown(f'<div style="text-align:center">{badge}</div>', unsafe_allow_html=True)

        if res["scores"] is not None:
            st.markdown("###### Confidence per digit")
            df = pd.DataFrame(
                {"Confidence": res["scores"]}, index=[str(i) for i in range(10)]
            )
            st.bar_chart(df, height=230)
            st.caption(f"Top confidence: **{res['scores'].max():.1%}**")

st.divider()
st.caption("For teaching use with held-out Digits images. Predictions can be wrong.")