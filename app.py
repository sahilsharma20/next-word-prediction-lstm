import streamlit as st
import pickle
import numpy as np
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.sequence import pad_sequences

# ------------------------------
# Page Configuration
# ------------------------------
st.set_page_config(
    page_title="Next Word Prediction",
    page_icon="🧠",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# ------------------------------
# Custom CSS
# ------------------------------
st.markdown("""
<style>

.stApp{
background:linear-gradient(135deg,#081028,#111827,#172554);
background-attachment:fixed;
}

.block-container{
padding-top:3rem;
padding-bottom:2rem;
max-width:850px;
}

h1{
font-size:52px;
font-weight:800;
color:white;
text-align:center;
margin-bottom:5px;
}

.subtitle{
text-align:center;
font-size:18px;
color:#CBD5E1;
margin-bottom:40px;
}

.glass{
background:rgba(255,255,255,.06);
backdrop-filter:blur(18px);
border:1px solid rgba(255,255,255,.12);
border-radius:22px;
padding:35px;
box-shadow:0 10px 40px rgba(0,0,0,.35);
}

.stTextInput>div>div>input{
background:#0F172A;
color:white;
border-radius:15px;
padding:15px;
font-size:18px;
border:2px solid #334155;
}

.stTextInput>div>div>input:focus{
border:2px solid #38BDF8;
box-shadow:0 0 15px rgba(56,189,248,.4);
}

.stButton>button{
width:100%;
height:55px;
border-radius:15px;
font-size:18px;
font-weight:700;
border:none;
color:white;
background:linear-gradient(90deg,#2563EB,#7C3AED);
transition:.3s;
}

.stButton>button:hover{
transform:translateY(-2px);
box-shadow:0 10px 25px rgba(124,58,237,.45);
}

.prediction{
margin-top:30px;
padding:25px;
border-radius:18px;
background:linear-gradient(135deg,#2563EB,#7C3AED);
text-align:center;
font-size:34px;
font-weight:700;
color:white;
box-shadow:0 15px 35px rgba(37,99,235,.4);
}

.footer{
text-align:center;
margin-top:50px;
color:#94A3B8;
}

</style>
""", unsafe_allow_html=True)

# ------------------------------
# Load Resources
# ------------------------------
@st.cache_resource
def load_resources():
    model = load_model("models/lstm_model.h5")

    with open("models/tokenizer.pkl", "rb") as f:
        tokenizer = pickle.load(f)

    with open("models/max_len.pkl", "rb") as f:
        max_len = pickle.load(f)

    return model, tokenizer, max_len


model, tokenizer, max_len = load_resources()

# ------------------------------
# Prediction Function
# ------------------------------
def predict_next_word(text):
    sequence = tokenizer.texts_to_sequences([text])[0]
    sequence = pad_sequences([sequence], maxlen=max_len, padding="pre")

    preds = model.predict(sequence, verbose=0)
    predicted_index = np.argmax(preds)
    confidence = float(np.max(preds))

    for word, index in tokenizer.word_index.items():
        if index == predicted_index:
            return word, confidence

    return "Unknown", 0.0


# ------------------------------
# UI
# ------------------------------
st.markdown('<div class="glass">', unsafe_allow_html=True)

st.markdown("""
<div class="hero">

<h1>🧠 AI Next Word Predictor</h1>

<p>
Predict the next word using a Deep Learning LSTM Language Model.
</p>

<div>

<span class="badge">TensorFlow</span>

<span class="badge">LSTM</span>

<span class="badge">NLP</span>

<span class="badge">Streamlit</span>

</div>

</div>
""", unsafe_allow_html=True)

user_input = st.text_input(
    "✍️ Enter Text",
    placeholder="Example: Deep learning is..."
)

if st.button("🚀 Predict Next Word"):

    if not user_input.strip():
        st.warning("⚠️ Please enter some text.")

    else:
        with st.spinner("🤖 AI is predicting..."):
            next_word, confidence = predict_next_word(user_input)

        # Prediction Card
        st.markdown(
            f"""
            <div class="prediction">
                <h2>✨ Predicted Next Word</h2>
                <h1>{next_word}</h1>
            </div>
            """,
            unsafe_allow_html=True,
        )

        # Confidence Score
        st.markdown("### 🎯 Model Confidence")
        st.progress(float(confidence))
        st.caption(f"Confidence: **{confidence * 100:.2f}%**")

        # Model Information
        st.markdown("<br>", unsafe_allow_html=True)
        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("🧠 Architecture", "LSTM")

        with col2:
            st.metric("⚡ Framework", "TensorFlow")

        with col3:
            st.metric("📖 Task", "Next Word")

# Close Glass Card
st.markdown("</div>", unsafe_allow_html=True)


# ------------------------------
# Footer
# ------------------------------
st.markdown("<br>", unsafe_allow_html=True)

st.markdown("""
<div class="footer">
Made by Sahil Sharma
<br>
TensorFlow • Keras • NLP • Streamlit
</div>
""", unsafe_allow_html=True)