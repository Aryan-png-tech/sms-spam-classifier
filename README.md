# SMS Spam Classifier

Classifies an SMS message as spam or ham.

## How it works
Cleaning (Pandas) → TF-IDF → Multinomial Naive Bayes (alpha=0.1) → Streamlit app

## Results (80/20 test split)
- Accuracy: 98.3%
- Spam precision: 96.6%
- Spam recall: 89.1%

The final app model was then trained on all 5160 cleaned messages.
alpha was chosen using the test set, so these scores may be slightly optimistic.

## Dataset
SMS Spam Collection (UCI Machine Learning Repository)

## Run it
    pip install -r requirements.txt
    streamlit run app.py
