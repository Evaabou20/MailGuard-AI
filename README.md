
# 🛡️ MailGuard AI

### Intelligent Email Threat Detection System

MailGuard AI is a machine learning-powered cybersecurity application designed to detect spam emails, identify suspicious content, and explain classification decisions through an interactive dashboard.

Developed independently by **Eva Abou Harb**.

## Project Overview

MailGuard AI combines Artificial Intelligence, Natural Language Processing (NLP), Explainable AI (XAI), and cybersecurity techniques to help users identify potentially suspicious emails and make more informed security decisions.

## 🚀 Live Demo

Try MailGuard AI directly in your browser:

[Launch MailGuard AI](https://mailguard-ai-eva.streamlit.app)

No installation required.

## Key Features

- AI-powered email spam classification
- Model confidence and spam probability scores
- Interactive threat analysis dashboard
- Security warning indicators
- Explainable AI feature contribution visualizations
- Context-aware cybersecurity assistant
- Downloadable PDF security reports
- Email scan history
- Interactive security analytics
- Privacy-focused text preprocessing

## Technologies Used

- Python 3.13.5
- Streamlit
- Scikit-learn
- Pandas
- NumPy
- Plotly
- Joblib
- ReportLab
- Git and GitHub

## Machine Learning Architecture

The classification pipeline uses:

- Text preprocessing and sensitive identifier masking
- TF-IDF vectorization
- Unigram and bigram feature extraction
- 10,000 vocabulary features
- Logistic Regression
- Balanced class weights
- Stratified 80/20 training and testing split

## Model Performance

| Metric | Result |
|---|---|
| Test Accuracy | 96.30% |
| Weighted Precision | 97% |
| Weighted Recall | 96% |
| Weighted F1-Score | 96% |
| Spam Precision | 89% |
| Spam Recall | 100% (rounded) |
| Spam F1-Score | 94% |
| Test Samples | 999 |

These results reflect performance on the held-out test dataset and do not guarantee equivalent performance on real-world emails.

## Project Structure

```text
MailGuard-AI/
├── app.py
├── assistant.py
├── explainability.py
├── preprocessing.py
├── report.py
├── train_model.py
├── model.pkl
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

Clone the repository:

```bash
git clone https://github.com/Evaabou20/MailGuard-AI.git
cd MailGuard-AI
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the environment on macOS or Linux:

```bash
source .venv/bin/activate
```

On Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Launch the application:

```bash
python -m streamlit run app.py
```

## How to Use

1. Enter an email subject and message.
2. Click Scan for Threats.
3. Review the classification and probability scores.
4. Examine security indicators and Explainable AI findings.
5. Ask the cybersecurity assistant for additional guidance.
6. Download a PDF security report.
7. Review scan history and security analytics.

## Dataset

MailGuard AI was trained using the Spam Mails Dataset
published by venky73 on Kaggle.

- Original records: 5,171
- Categories: Spam and Legitimate (Ham)
- License: CC0 - Public Domain
- Source: [Spam Mails Dataset](https://www.kaggle.com/datasets/venky73/spam-mails-dataset)

The dataset was cleaned, duplicate records were removed,
and privacy-focused preprocessing was applied before training.

The original dataset is excluded from this repository
to reduce privacy risks.

### Reproducing Model Training

1. Download the dataset from the Kaggle link above.
2. Place `spam_ham_dataset.csv` in the project directory.
3. Install the required dependencies.
4. Run the following command:

```bash
python train_model.py
```

This generates the trained `model.pkl` file.

## Privacy and Security

MailGuard AI includes preprocessing techniques designed to mask:

- Email addresses
- URLs
- Common phone number formats
- Long numeric identifiers

Scan history is stored temporarily during the current application session and does not retain raw email content.

Downloaded reports may include the original email subject. Users should avoid submitting confidential information.

Preprocessing reduces certain privacy risks but does not guarantee complete anonymization.

## Limitations

- Predictions may contain false positives or false negatives.
- Model probabilities are not verified real-world risk levels.
- Security indicators are heuristic warnings.
- Explainable AI contributions do not independently establish email safety.
- The cybersecurity assistant provides informational guidance.
- The application is not a replacement for enterprise email security systems.

## Future Improvements

- Advanced phishing detection
- Multilingual email classification
- Email header analysis
- URL reputation analysis
- Expanded training datasets
- Improved privacy protection
- Cloud deployment

## Application Screenshots

### Main Dashboard
![MailGuard AI Dashboard](screenshots/dashboard.png)

### Email Threat Detection
![Threat Detection](screenshots/threat_detection1.png)

### Security Indicators
![Security Indicators](screenshots/threat_detection2.png)

### Explainable AI
![Explainable AI](screenshots/explainable_ai.png)

### MailGuard AI Assistant
![AI Assistant](screenshots/ai_assistant.png)

### Security Analytics Dashboard
![Security Analytics](screenshots/security_analytics.png)

### Model Confidence Across Scans
![Model Confidence](screenshots/model_confidence.png)

### Email Scan History
![Scan History](screenshots/scan_history.png)

## Developer

**Eva Abou Harb**

Artificial Intelligence | Natural Language Processing | Cybersecurity

GitHub: https://github.com/Evaabou20

## Disclaimer

MailGuard AI is an educational and portfolio project developed to demonstrate applied machine learning, cybersecurity, and software development skills.

---

MailGuard AI © 2026 | Designed and Developed by Eva Abou Harb