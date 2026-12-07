# 📧 Email Spam Classifier

A machine learning project that classifies emails as **Spam** or **Ham** (legitimate) using TF-IDF text features and three classical classification algorithms. The best-performing model, **Linear SVM** (selected by F1-score on the spam class), is saved and served through **MailGuard AI**, a Streamlit web application (`app.py`).

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![scikit-learn](https://img.shields.io/badge/scikit--learn-ML-orange)
![Streamlit](https://img.shields.io/badge/Streamlit-App-red)
![Best Model](https://img.shields.io/badge/best%20model-Linear%20SVM-success)
![F1](https://img.shields.io/badge/F1--score-0.9768-brightgreen)
![Status](https://img.shields.io/badge/status-active-brightgreen)

---

## 📑 Table of Contents

- [Overview](#-overview)
- [Features](#-features)
- [Screenshots](#-screenshots)
- [Project Structure](#-project-structure)
- [Dataset](#-dataset)
- [Methodology](#-methodology)
- [Getting Started](#-getting-started)
- [Usage](#-usage)
- [Model Evaluation](#-model-evaluation)
- [Tech Stack](#-tech-stack)
- [Future Improvements](#-future-improvements)
- [Author](#-author)

---

## 🔎 Overview

Spam emails waste time, clutter inboxes and can carry phishing attempts. This project builds an end-to-end spam detection pipeline:

1. Load and prepare a labelled email dataset.
2. Convert raw text into numerical features with **TF-IDF**.
3. Train and compare **three** classification algorithms.
4. Select the best model using **F1-score** (spam class).
5. Persist the model and vectorizer for reuse in an application.
6. Serve predictions through the **MailGuard AI** Streamlit app.

**Result:** Linear SVM achieved the best performance with an **F1-score of 0.9768** and **accuracy of 98.65%**.

---

## ✨ Features

- TF-IDF text vectorization
- Side-by-side comparison of three algorithms
- Evaluation with Accuracy, Precision, Recall and F1-Score
- Confusion matrix visualization for every model
- Automatic selection and saving of the best model
- Saved artifacts (`.pkl`) ready for inference
- **MailGuard AI**, a Streamlit web app with:
  - A dark, responsive interface
  - Paste-and-analyze email classification
  - Clear **Spam Detected** / **Ham Detected** result cards
  - Fully local inference using the saved model and vectorizer

---

## 🖼️ Screenshots

### Home

![MailGuard AI home page](screenshots/home.png)

### Spam detected

![Spam result](screenshots/spam-result.png)

### Ham detected

![Ham result](screenshots/ham-result.png)

---

## 📂 Project Structure

```
email-classifier/
├── app.py                         # MailGuard AI Streamlit application
├── Spam_Classifier_Project.ipynb  # Notebook: EDA, training, evaluation
├── spam_ham_dataset.csv           # Labelled email dataset
├── best_spam_model.pkl            # Best trained model (Linear SVM, by F1-score)
├── spam_classifier.pkl            # Saved classifier used by the app
├── vectorizer.pkl                 # Fitted TF-IDF vectorizer
├── screenshots/                   # App screenshots used in the README
│   ├── home.png
│   ├── spam-result.png
│   └── ham-result.png
├── requirements.txt               # Python dependencies
└── README.md                      # Project documentation
```

---

## 📊 Dataset

The model is trained on `spam_ham_dataset.csv`, a collection of emails labelled as either `spam` or `ham`.

| Label | Meaning |
|-------|---------|
| `ham` | Legitimate email |
| `spam` | Unwanted / unsolicited email |

The data is split into training and testing sets, and `spam` is treated as the positive class when computing Precision, Recall and F1-Score.

---

## 🧠 Methodology

### 1. Feature Extraction
Email text is converted into numerical vectors using `TfidfVectorizer`. The vectorizer is fitted on the **training set only** and then applied to the test set, which avoids data leakage.

### 2. Models Compared

| Algorithm | Notes |
|-----------|-------|
| **Multinomial Naive Bayes** | Fast, strong baseline for text classification |
| **Logistic Regression** | `max_iter=1000`, `class_weight="balanced"` |
| **Linear SVM (LinearSVC)** | `class_weight="balanced"`, `random_state=42` |

Class weighting is used for Logistic Regression and Linear SVM to handle class imbalance between ham and spam.

### 3. Evaluation Metrics
- **Accuracy**: overall correctness
- **Precision**: of the emails flagged as spam, how many really were
- **Recall**: of all real spam, how much was caught
- **F1-Score**: harmonic mean of precision and recall (used for model selection)

### 4. Model Selection
The model with the highest spam-class F1-score (Linear SVM) is chosen and saved with `joblib`:

```python
joblib.dump(best_model, "spam_classifier.pkl")
joblib.dump(vectorizer, "vectorizer.pkl")
joblib.dump(best_model, "best_spam_model.pkl")
```

---

## 🚀 Getting Started

### Prerequisites
- Python 3.8 or higher
- pip

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/lawalajose/email-classifier.git
cd email-classifier

# 2. (Optional) Create and activate a virtual environment
python -m venv venv
source venv/bin/activate        # macOS / Linux
venv\Scripts\activate           # Windows

# 3. Install dependencies
pip install -r requirements.txt
```

> Make sure `requirements.txt` includes `streamlit`, `scikit-learn`, `joblib`, `pandas`, `numpy`, `matplotlib` and `seaborn`.

---

## 💻 Usage

### Run the MailGuard AI app

```bash
streamlit run app.py
```

Then open the local URL shown in your terminal (usually `http://localhost:8501`), paste an email message into the text box and click **ANALYZE EMAIL**. The app loads `spam_classifier.pkl` and `vectorizer.pkl`, so both files must be in the same folder as `app.py`.

### Make predictions in your own code

```python
import joblib

model = joblib.load("spam_classifier.pkl")
vectorizer = joblib.load("vectorizer.pkl")

email = "Congratulations! You have won a free prize. Click here to claim."
features = vectorizer.transform([email])
prediction = model.predict(features)[0]

print(f"Prediction: {prediction}")   # -> spam or ham
```

### Retrain the models

Open `Spam_Classifier_Project.ipynb` in Jupyter and run all cells. This will retrain the three models, compare their performance and regenerate the `.pkl` files.

```bash
jupyter notebook Spam_Classifier_Project.ipynb
```

---

## 📈 Model Evaluation

Results from the notebook on the held-out test set (spam is the positive class):

| Algorithm | Accuracy | Precision | Recall | F1-Score |
|-----------|:--------:|:---------:|:------:|:--------:|
| Multinomial Naive Bayes | 0.9565 | 0.9100 | 0.9433 | 0.9264 |
| Logistic Regression | 0.9710 | 0.9091 | **1.0000** | 0.9524 |
| **Linear SVM** 🏆 | **0.9865** | **0.9704** | 0.9833 | **0.9768** |

### 🏆 Best Performing Model: Linear SVM

| Metric | Score |
|--------|:-----:|
| Accuracy | 0.9865 |
| Precision | 0.9704 |
| Recall | 0.9833 |
| F1-Score | 0.9768 |

### Key Takeaways

- **Linear SVM** has the highest accuracy, precision and F1-score, so it was selected as the final model.
- **Logistic Regression** caught every spam email (recall = 1.0), but its lower precision (0.9091) means it flagged more legitimate emails as spam.
- **Multinomial Naive Bayes** is a solid, fast baseline, but it trails the other two models on every metric except being the simplest to train.

The notebook also produces a confusion matrix for each algorithm and a bar chart comparing all metrics.

---

## 🛠 Tech Stack

- **Language:** Python
- **Data handling:** pandas, NumPy
- **Machine learning:** scikit-learn
- **Visualization:** Matplotlib, Seaborn
- **Model persistence:** joblib
- **Web app:** Streamlit
- **Development:** Jupyter Notebook

---

## 🔮 Future Improvements

- Add text preprocessing (stop-word removal, stemming or lemmatization)
- Experiment with n-grams and hyperparameter tuning (GridSearchCV)
- Try ensemble and deep learning models (Random Forest, XGBoost, LSTM, BERT)
- Add cross-validation for more robust evaluation
- Show a confidence score in the app (e.g. via `CalibratedClassifierCV` for Linear SVM)
- Deploy the app online (Streamlit Cloud, Render or Hugging Face Spaces)
- Add unit tests and a CI pipeline

---

## 👤 Author

**Lawal Ajose**

- GitHub: [@lawalajose](https://github.com/lawalajose)
- Repository: [email-classifier](https://github.com/lawalajose/email-classifier)

---

## 🤝 Contributing

Contributions, issues and feature requests are welcome. Feel free to open an issue or submit a pull request.

## 📄 License

This project is open source. Add a `LICENSE` file (for example, MIT) to specify the terms of use.
