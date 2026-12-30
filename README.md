# Email Phishing Detection

A Streamlit application that classifies email content as phishing or legitimate. The project uses TF-IDF text features and compares several traditional machine learning classifiers.

## How It Works

1. The email text is cleaned and normalized.
2. TF-IDF converts the text into numerical features.
3. A trained classifier predicts whether the email is phishing or legitimate.
4. The application displays the prediction and supporting inspection details.

## Features

- Paste email text or upload supported document formats
- Extract readable text from TXT, PDF, DOCX and EML files
- Classify email content
- Inspect links and selected suspicious terms
- Compare model performance
- Review the prediction and export a report

## Models Evaluated

The project experiment compared five classifiers:

| Model | Accuracy |
|---|---:|
| Logistic Regression | 83.80% |
| Support Vector Machine | 83.42% |
| Decision Tree | 82.83% |
| Random Forest | 80.96% |
| Naive Bayes | 79.06% |

These figures are the reported results from the project evaluation. They depend on the dataset and evaluation procedure.

Four model artifacts are currently included and loaded by the application: Logistic Regression, Support Vector Machine, Decision Tree and Naive Bayes. The Random Forest result remains in the experiment comparison, but its saved model file is not present in this repository.

## Technology

- Python
- Streamlit
- scikit-learn
- Pandas and NumPy
- TF-IDF
- PyPDF2 and python-docx
- Plotly

## Setup

Use Python 3.11 with the pinned dependencies in `requirements.txt`.

```bash
python -m venv .venv
```

On Windows:

```powershell
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run app.py
```

On macOS or Linux:

```bash
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

Run the command from the repository root, where `app.py` and the model files are stored.

## Limitations

The classifier examines the email text provided to it. It does not inspect the sender's infrastructure, authenticate domains or guarantee that a message is safe. Treat its output as an indicator for further review, not as a final security decision.

The reported accuracy is not a substitute for checking precision, recall, F1 score, class balance and performance on data that was not used during training.

## Author

Mustapha Tiamiyu
