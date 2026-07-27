# 🛡️ Email Phishing Detection Using Machine Learning & NLP

An intelligent phishing email detection system that uses **Natural Language Processing (NLP)** and **Machine Learning** to analyze email content and classify messages as either **Phishing** or **Legitimate**.

The project applies text preprocessing and **TF-IDF (Term Frequency–Inverse Document Frequency)** feature extraction to transform email text into numerical features that machine learning algorithms can understand.

The trained models are evaluated using multiple performance metrics, and the best-performing model is integrated into an interactive **Streamlit web application** for real-time prediction.

---

## 🚀 Project Overview

Phishing attacks are one of the most common forms of cybercrime, where attackers attempt to deceive users into revealing sensitive information such as passwords, financial details, or personal data.

This project explores how Artificial Intelligence and Machine Learning can be applied to automatically identify suspicious email messages.

The system processes the content of an email and predicts whether it is:

- 🟢 **Legitimate (Ham)**
- 🔴 **Phishing**

The goal is to demonstrate how machine learning and NLP techniques can support automated email security and help users identify potentially malicious messages.

---

## ✨ Key Features

- 📧 Email text classification
- 🛡️ Phishing and legitimate email detection
- 🧠 Natural Language Processing
- 📊 TF-IDF feature extraction
- 🤖 Multiple machine learning models
- 📈 Model performance evaluation
- 🌍 Support for multilingual and locally relevant email data
- 🖥️ Interactive Streamlit web application
- ⚡ Real-time prediction
- 🔍 Confidence and prediction results

---

## 🧠 Technologies Used

### Programming Language
- Python

### Machine Learning
- Scikit-learn
- Random Forest
- Logistic Regression
- Decision Tree
- Support Vector Machine (SVM)
- K-Nearest Neighbors (KNN)

### Natural Language Processing
- Text preprocessing
- TF-IDF Vectorization
- Email text analysis

### Data Science
- Pandas
- NumPy
- Matplotlib

### Deployment
- Streamlit

---

## 🔄 System Workflow

```text
Email Dataset
      │
      ▼
Data Collection
      │
      ▼
Data Cleaning
      │
      ▼
Text Preprocessing
      │
      ▼
TF-IDF Feature Extraction
      │
      ▼
Train Machine Learning Models
      │
      ▼
Model Evaluation
      │
      ▼
Select Best Performing Model
      │
      ▼
Deploy with Streamlit
      │
      ▼
User Enters Email
      │
      ▼
Phishing / Legitimate Prediction# email-phishing-detection
