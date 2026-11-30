# SMS Spam Classifier

An NLP-based machine learning project that classifies SMS messages as Spam or Ham using CountVectorizer and Multinomial Naive Bayes.

## Project Overview

This project uses Natural Language Processing and supervised machine learning to identify spam messages.

A Streamlit application allows users to enter SMS messages and receive predictions.

## Technologies Used

- Python
- Pandas
- Numpy
- NLTK
- Scikit-learn
- CountVectorizer
- Multinomial Naive Bayes
- Streamlit
- Joblib

## Machine Learning Workflow

1. Dataset loading and exploration
2. Duplicate removal
3. Missing-value checking
4. Train-test splitting
5. Text preprocessing
6. Feature extraction using CountVectorizer
7. Model training using Multinomial Naive Bayes
8. Model evaluation
9. Saving the trained model
10. Streamlit deployment

## Model Performance

**Algorithm:** Multinomial Naive Bayes

**Feature Extraction:** CountVectorizer

**Test Accuracy:** 97.39%

## Application Features

- SMS Spam/Ham classification
- Prediction confidence
- Spam and Ham probability display
- Light and Dark themes
- Prediction history
- Clear message and history options

## How to Run

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

## Project Structure

```text
SMS-Spam-Classifier/
├── app.py
├── spam_classifier.pkl
├── sms.ipynb
├── requirements.txt
├── README.md
└── screenshots/
```

## Learning Outcomes

Practiced text preprocessing, feature extraction, supervised machine learning, model evaluation and deploying an NLP model using Streamlit.


## Application Screenshots

### Light Mode
![Light Mode](screenshots/light-mode.png)

### Dark Mode
![Dark Mode](screenshots/dark-mode.png)
