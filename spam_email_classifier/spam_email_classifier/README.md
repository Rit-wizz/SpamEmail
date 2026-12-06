# Spam Email Classifier

A machine learning project that identifies spam and legitimate emails.

## Technologies
- Python
- Pandas
- Scikit-learn
- TF-IDF
- Logistic Regression
- Streamlit

## Installation

1. Install Python 3.9 or later.
2. Open a terminal in this folder.
3. Install dependencies:

   pip install -r requirements.txt

## Run the application

Start the web application:

   streamlit run app.py

The model will train automatically the first time.

## Train manually

   python train.py

## Dataset

data.csv contains example emails:
- spam = unwanted emails
- ham = legitimate emails

You can add more labeled examples to improve the model.

Note: The included dataset is only a small demonstration dataset.
Use a larger, representative labeled dataset for meaningful accuracy.
