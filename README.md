# Email Phishing Detection

A machine learning application that classifies email content as phishing or legitimate. The project uses natural language processing to convert email text into numerical features and compares several classification algorithms.

## Overview

Email text is cleaned and transformed with Term Frequency-Inverse Document Frequency (TF-IDF). The resulting feature vectors are used to train and evaluate machine learning classifiers.

The selected model is integrated into a Streamlit application for interactive email analysis.

## Features

- Classifies email content as phishing or legitimate
- Accepts email text for analysis
- Uses TF-IDF for text feature extraction
- Compares multiple machine learning classifiers
- Displays prediction results and model information
- Provides a Streamlit interface

## Models Evaluated

The project includes experiments with:

- Logistic Regression
- Support Vector Machine
- Decision Tree
- Random Forest
- Naive Bayes

The reported evaluation results in the project work are:

| Model | Accuracy |
|---|---:|
| Logistic Regression | 83.80% |
| Support Vector Machine | 83.42% |
| Decision Tree | 82.83% |
| Random Forest | 80.96% |
| Naive Bayes | 79.06% |

These figures reflect the reported experiment and may vary when the dataset, preprocessing or evaluation split changes.

## Technology

- Python
- scikit-learn
- Pandas
- NumPy
- TF-IDF
- Streamlit

## Running the Application

The application is built with Streamlit. To run it, first install the dependencies listed in the repository, then start the Streamlit entry point used by the project.

Repository URL: https://github.com/Tommy278710/email-phishing-detection

Check the repository files for the application entry point and dependency instructions before running it.

## Scope and Limitations

This project focuses on email content classification. It is an educational machine learning application and should be used as an aid rather than as the sole basis for security decisions.

## Author

Mustapha Tiamiyu
