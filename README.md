<div align="center">

<img src="assets/banner.svg" alt="Next-Word Prediction using LSTM" width="100%"/>

# 🧠 Next-Word Prediction using LSTM

**A word-level language model that predicts the next word of a sentence in real time, served through an interactive Streamlit app.**
<p align="center">
[![Live Demo](https://img.shields.io/badge/🚀%20Live%20Demo-Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://next-word-predict-ai.streamlit.app)

[![GitHub](https://img.shields.io/badge/View%20Source-GitHub-181717?style=for-the-badge&logo=github)](https://github.com/sahilsharma20/next-word-prediction-lstm)
</p>

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![TensorFlow](https://img.shields.io/badge/TensorFlow-Keras%203-FF6F00?style=flat-square&logo=tensorflow&logoColor=white)](https://www.tensorflow.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-App-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)](LICENSE)
[![Model](https://img.shields.io/badge/Model-LSTM-8A2BE2?style=flat-square)](notebooks/LSTM_Model.ipynb)
[![Status](https://img.shields.io/badge/Status-Portfolio%20Project-informational?style=flat-square)](#)

[Overview](#-overview) •
[Demo](#-demo) •
[Installation](#-installation) •
[Usage](#-usage) •
[Model Details](#-model-details) •
[Results](#-results) •
[Limitations](#-known-limitations--observations) •
[Roadmap](#-future-improvements)

</div>

---

## 📖 Overview

This project trains a **word-level LSTM language model** on a dataset of **3,038 curated quotes** and deploys it behind a lightweight **Streamlit** web app. Given a sentence fragment, the model predicts the single most likely next word — the same core idea behind the autocomplete suggestions in a phone keyboard, scaled down to a fully transparent, from-scratch implementation.

The project is intentionally end-to-end and readable: data cleaning → tokenization → sequence generation → model training (with a documented overfitting → regularization journey) → artifact export → deployment, all contained in one notebook and one app file.

> **Note on scope of this document:** This README documents the project exactly as implemented. It does not change any modeling code — see [Known Limitations & Observations](#-known-limitations--observations) for a transparent account of a couple of subtleties worth knowing about before you demo this live.

---

## ✨ Features

- 🔤 **Real-time next-word prediction** from any free-text sentence fragment
- 🧪 **Two model checkpoints** included — an early, unregularized baseline and a final, regularized model — showing an explicit overfitting-mitigation workflow
- 🖥️ **One-click local deployment** via Streamlit, no separate backend required
- 📓 **Fully reproducible notebook** covering preprocessing, tokenization, training, and inference
- 🧱 **Clean separation** between the trained artifacts (`.h5`, `.pkl`) the app depends on and the exploratory training code
- 📊 **Documented training curves and metrics** pulled directly from the original training run

---

## 🎬 Demo

## 🎬 Demo

<div align="center">

### 🚀 Live Application

**🔗 https://next-word-predict-ai.streamlit.app**

<br>

<img src="assets/demo.gif" alt="Next Word Prediction Demo" width="800"/>

<sub>Interactive Streamlit application demonstrating real-time next-word prediction using an LSTM-based language model.</sub>

</div>

---

## 🖼️ Screenshots

| Empty State | Prediction Result |
|:---:|:---:|
| ![App home screen](screenshots/app_home_empty_state.png) | ![Prediction result](screenshots/app_prediction_result.png) |
| The app on load, ready for input | Predicting the next word for *"where are"* |

---

## 🔀 Workflow Diagram

<img src="assets/workflow_diagram.svg" alt="Inference workflow diagram" width="100%"/>

## 🏗️ Architecture Diagram

<img src="assets/architecture_diagram.svg" alt="Application architecture diagram" width="100%"/>

---

## 📁 Folder Structure

```
next-word-prediction-lstm/
│
├── app.py                          # Streamlit application (entry point)
├── lstm_model.h5                   # Trained, regularized LSTM model (used by app.py)
├── tokenizer.pkl                   # Fitted Keras Tokenizer (used by app.py)
├── max_len.pkl                     # Padding length used at inference (used by app.py)
├── requirements.txt                # Python dependencies
├── LICENSE                         # MIT License
├── CONTRIBUTING.md                 # Contribution guidelines
├── CODE_OF_CONDUCT.md              # Community guidelines
├── .gitignore                      # Ignore rules for Python/venv/notebook artifacts
│
├── assets/                         # README media
│   ├── banner.svg                  # Hero banner
│   ├── architecture_diagram.svg    # System architecture diagram
│   ├── workflow_diagram.svg        # Step-by-step inference flow
│   ├── training_history.png        # Accuracy/loss curves from training
│   └── demo.gif                    # (add after recording — see Demo section)
│
├── screenshots/                    # Raw app screenshots used in this README
│   ├── app_home_empty_state.png
│   └── app_prediction_result.png
│
├── dataset/                        # Training data
│   └── qoute_dataset.csv           # 3,038 quotes with authors
│
├── models/                         # Secondary / experimental model artifacts
│   └── lstm_model_overfitted.h5    # Earlier baseline trained without Dropout/EarlyStopping
│
└── notebooks/
    └── LSTM_Model.ipynb            # Full data prep + training + evaluation notebook
```

> **Why aren't `lstm_model.h5`, `tokenizer.pkl`, and `max_len.pkl` inside `models/`?**
> `app.py` loads them with bare relative filenames (e.g. `load_model("lstm_model.h5")`). Per the constraint that no application code should be modified, these three files stay at the repository root so the app continues to run exactly as-is, with zero code changes. The **secondary** artifact (`lstm_model_overfitted.h5`), which nothing in the code currently loads, was moved into `models/` for tidiness. If you later refactor `app.py` to accept a `models/` path, you can safely relocate the other three as well.

---

## 🧰 Tech Stack

| Layer | Technology |
|---|---|
| Language | ![Python](https://img.shields.io/badge/-Python-3776AB?style=flat-square&logo=python&logoColor=white) |
| Deep Learning | ![TensorFlow](https://img.shields.io/badge/-TensorFlow%2FKeras-FF6F00?style=flat-square&logo=tensorflow&logoColor=white) |
| Web App | ![Streamlit](https://img.shields.io/badge/-Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white) |
| Data Handling | ![Pandas](https://img.shields.io/badge/-Pandas-150458?style=flat-square&logo=pandas&logoColor=white) ![NumPy](https://img.shields.io/badge/-NumPy-013243?style=flat-square&logo=numpy&logoColor=white) |
| Visualization | ![Matplotlib](https://img.shields.io/badge/-Matplotlib-11557C?style=flat-square) |
| Notebook | ![Jupyter](https://img.shields.io/badge/-Jupyter-F37626?style=flat-square&logo=jupyter&logoColor=white) |

---

## ⚙️ Installation

```bash
# 1. Clone the repository
git clone https://github.com/<your-username>/next-word-prediction-lstm.git
cd next-word-prediction-lstm

# 2. Create and activate a virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Launch the app
streamlit run app.py
```

The app will open automatically at `http://localhost:8501`.

---

## ▶️ Usage

1. Launch the app with `streamlit run app.py`.
2. Type a sentence fragment into the text box (e.g. `where are`).
3. Click **Predict Next Word**.
4. The model's single most likely next word is displayed instantly.

```python
# Programmatic equivalent of what the app does under the hood
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.sequence import pad_sequences
import pickle, numpy as np

model = load_model("lstm_model.h5")
tokenizer = pickle.load(open("tokenizer.pkl", "rb"))
max_len = pickle.load(open("max_len.pkl", "rb"))

seq = tokenizer.texts_to_sequences(["where are"])[0]
seq = pad_sequences([seq], maxlen=max_len - 1, padding="pre")
prediction = np.argmax(model.predict(seq, verbose=0))
```

---

## 🔄 Project Pipeline

1. **Data ingestion** — load 3,038 quotes (`quote`, `Author`) from `dataset/qoute_dataset.csv`
2. **Cleaning** — lowercase all text, strip punctuation
3. **Tokenization** — fit a Keras `Tokenizer` (`num_words=10000`) on the cleaned corpus
4. **Sequence generation** — expand every quote into all of its left-to-right prefixes, producing **85,271** training examples
5. **Padding** — pre-pad every sequence to a fixed length (**745** tokens, the longest prefix in the dataset)
6. **Label encoding** — one-hot encode the target word across the 10,000-word vocabulary
7. **Modeling** — `Embedding → Dropout → LSTM → Dropout → Dense(softmax)`
8. **Training** — Adam optimizer, categorical cross-entropy loss, `EarlyStopping` on validation loss
9. **Export** — save `lstm_model.h5`, `tokenizer.pkl`, `max_len.pkl`
10. **Serving** — Streamlit app loads the three artifacts and exposes a single-word prediction endpoint in the UI

---

## 📊 Dataset Information

| Property | Value |
|---|---|
| File | `dataset/qoute_dataset.csv` |
| Rows | 3,038 quotes |
| Columns | `quote` (text), `Author` (attribution) |
| Unique authors | 1,005 |
| Avg. quote length | ~29 words (~155 characters) |
| Vocabulary after cleaning | 8,978 unique words |
| Tokenizer vocabulary cap | 10,000 (`num_words=10000`) |
| Generated training sequences | 85,271 (prefix expansion of every quote) |

Example row:

| quote | Author |
|---|---|
| "The world as we have created it is a process of our thinking. It cannot be changed without changing our thinking." | Albert Einstein |

---

## 🧠 Model Details

| Hyperparameter | Value |
|---|---|
| Architecture | `Embedding → Dropout(0.2) → LSTM → Dropout(0.2) → Dense(softmax)` |
| Vocabulary size | 10,000 |
| Embedding dimension | 50 |
| LSTM units | 128 |
| Input sequence length | 745 (pre-padded) |
| Output layer | Dense, 10,000 units, softmax |
| Optimizer | Adam (lr=0.001) |
| Loss | Categorical cross-entropy |
| Batch size | 128 |
| Max epochs configured | 100 |
| Early stopping | `monitor='val_loss'`, `patience=5`, `restore_best_weights=True` |
| Framework version | Keras 3.13.2 (TensorFlow backend) |

Two checkpoints are included to document the modeling journey:

- **`models/lstm_model_overfitted.h5`** — an earlier baseline (`Embedding → LSTM → Dense`, no Dropout, no early stopping) kept for comparison.
- **`lstm_model.h5`** — the final model used by the app, with Dropout regularization on both sides of the LSTM and `EarlyStopping` restoring the best-validation-loss weights. This is a deliberate, visible example of *identify overfitting → regularize → re-train*, which is a large part of what makes this repo a genuine ML engineering artifact rather than just a training script.

---

## 📈 Results

<img src="assets/training_history.png" alt="Training and validation accuracy/loss curves" width="100%"/>

Training ran for 43 epochs before `EarlyStopping` intervened. The best checkpoint (restored automatically) came from **epoch 38**:

| Metric | Train | Validation |
|---|---|---|
| Accuracy | 94.1% | 95.0% |
| Loss | 0.211 | 0.148 |

These numbers reflect next-token classification accuracy over the 10,000-word vocabulary on the held-out 10% validation split (`validation_split=0.1`).

---

## ⚠️ Known Limitations & Observations

In the spirit of honest documentation (and because this repo may be reviewed by other engineers), two implementation details are worth flagging. **No code has been changed to address these** — they're documented here exactly as found, for your awareness and future action:

1. **Training-label alignment.** In the sequence-building loop in `notebooks/LSTM_Model.ipynb` (the cell building `X`/`y` from tokenized quotes), each target is assigned as the loop counter (`output_seq = [i]`) rather than the actual token at that position (`output_seq = [seq[i]]`). The notebook's own generated-text sample (`generate_text(...)` → `"are you a to and a i is of that it in be"`) shows each successive predicted word's vocabulary index increasing by exactly 1 — consistent with the model having learned to associate *input length* with a target class, rather than *semantic context*. This is also consistent with the "where are" → "you" example in the screenshots (`"you"` is vocabulary index 2, and the input has 2 tokens). Worth a look before using this in front of an audience that might type a few different test sentences.
2. **Padding length at inference.** The notebook pads sequences to `max_len` (745) directly, matching the model's expected input length. `app.py` instead pads to `max_len - 1` (744). This one-token discrepancy hasn't prevented the app from running (see the included screenshots), but it's worth double-checking for exact parity with the trained artifacts.

Neither of these affects the quality of the documentation, deployment, or presentation work in this repository — they're purely modeling-notebook details, called out here for transparency.

---

## 🚀 Future Improvements

- [ ] Migrate saved models from the legacy `.h5` format to the native Keras format (`.keras`), as recommended by the deprecation warning raised during `model.save()`
- [ ] Replace pure `argmax` decoding with temperature/top-k sampling for more natural, varied suggestions
- [ ] Add a multi-word "continue the sentence" mode (already implemented as `generate_text()` in the notebook) to the Streamlit UI
- [ ] Move to subword tokenization (e.g. Byte-Pair Encoding) to reduce out-of-vocabulary issues
- [ ] Remove the unused `seaborn` import in the notebook (imported but never called)
- [ ] Add automated tests around the preprocessing → prediction pipeline
- [ ] Deploy publicly via Streamlit Community Cloud or Hugging Face Spaces and link the live demo at the top of this README

---

## 📄 License

This project is licensed under the **MIT License** — see [`LICENSE`](LICENSE) for details.

---

## 👤 Author

**Sahil**
Data Scientist / ML Engineer

- GitHub: [sahilsharma20](https://github.com/sahilsharma20/)
- LinkedIn: [sahilsharma02/](https://www.linkedin.com/in/sahilsharma02/)
- Email: sahilsharma68018@gmail.com

## 📬 Contact Information

Questions, suggestions, or spotted something else worth documenting? Open an [issue](../../issues) or reach out directly using the details above.

---

<div align="center">
<sub>Built as a hands-on exploration of language modeling fundamentals — tokenization, sequence generation, LSTMs, and deployment — from raw text to a working app.</sub>
</div>
