# SMS Spam Classifier

A Machine Learning-based application that classifies SMS messages as **Spam** or **Ham (Legitimate)** using Natural Language Processing (NLP) and the Multinomial Naive Bayes algorithm.

The project also includes a simple web interface built using Streamlit, allowing users to enter messages and receive instant predictions.

## 1. Project Overview

SMS spam messages are commonly used for fraudulent promotions, unwanted advertisements, phishing attempts and scams.

The objective of this project is to develop a basic Machine Learning model that can automatically distinguish between spam and legitimate SMS messages.

The model learns patterns from previously labelled SMS messages and uses those patterns to classify new messages.

## 2. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | Dataset loading and data cleaning |
| NumPy | Numerical operations |
| Scikit-learn | Machine Learning and model evaluation |
| TF-IDF | Converting text into numerical features |
| Multinomial Naive Bayes | SMS classification algorithm |
| Joblib | Saving and loading the trained model |
| Streamlit | Building the web application |
| Google Colab | Model development and training |

## 3. Dataset

This project uses the **SMS Spam Collection Dataset** from the UCI Machine Learning Repository.

Dataset source: https://archive.ics.uci.edu/dataset/228/sms+spam+collection

The dataset contains SMS messages labelled into two categories:

- **Ham:** Legitimate SMS messages.
- **Spam:** Unwanted or fraudulent SMS messages.

The original dataset is tab-separated (TSV), containing two fields: the message label and the SMS text.

After data cleaning, the dataset contains **5,160 messages**.

## 4. Project Workflow

The classifier follows these steps:

1. **Data Collection:** Load the SMS Spam Collection dataset.
2. **Data Cleaning:** Remove duplicate messages, clean labels and remove empty messages.
3. **Train-Test Split:** Divide the dataset into 80% training data and 20% testing data.
4. **Text Vectorization:** Use TF-IDF to convert SMS messages into numerical features.
5. **Model Training:** Train a Multinomial Naive Bayes classifier.
6. **Model Evaluation:** Evaluate predictions using accuracy, precision, recall and a confusion matrix.
7. **Model Saving:** Save the trained model and TF-IDF vectorizer using Joblib.
8. **Prediction:** Load the saved model and classify new SMS messages through the Streamlit application.

### Model Pipeline

```text
       SMS Dataset
            |
            v
       Data Cleaning
            |
            v
      Train-Test Split
            |
            v
       TF-IDF Vectorizer
            |
            v
   Multinomial Naive Bayes
            |
            v
      Model Evaluation
            |
            v
     Save Model and
       Vectorizer
            |
            v
      Streamlit App
            |
            v
     Spam / Ham Prediction
```

## 5. Machine Learning Algorithm

### Multinomial Naive Bayes

The project uses the Multinomial Naive Bayes classification algorithm.

Naive Bayes is a probabilistic Machine Learning algorithm based on Bayes' theorem.

It calculates the probability of a message belonging to a particular category based on the words and patterns present in that message.

The model learns from labelled SMS messages and uses the learned probabilities to classify new messages as Spam or Ham.

### TF-IDF Vectorization

Computers cannot directly process raw text as numerical input to this model.

TF-IDF (Term Frequency-Inverse Document Frequency) converts text into numerical feature vectors.

It assigns importance to words based on their frequency in a message and how common or uncommon they are across the collection of messages.

This numerical representation is then passed to the Naive Bayes classifier.

## 6. Model Configuration

The model uses the following configuration:

- Algorithm: Multinomial Naive Bayes
- Vectorization: TF-IDF
- Alpha (Smoothing Parameter): 0.1
- Training Data: 80%
- Testing Data: 20%
- Random State: 42
- Stratified Train-Test Split: Yes

## 7. Model Evaluation Results

The model was evaluated using a held-out test dataset containing 1,032 SMS messages.

### Performance Metrics

| Metric | Result |
|---|---:|
| Accuracy | 98.26% |
| Spam Precision | 96.61% |
| Spam Recall | 89.06% |
| Spam F1-Score | 92.69% |

### Confusion Matrix

| | Predicted Ham | Predicted Spam |
|---|---:|---:|
| Actual Ham | 900 | 4 |
| Actual Spam | 14 | 114 |

The model correctly classified 1,014 out of 1,032 test messages.

**Note:** The alpha value was selected using the test-set results during development. Therefore, the reported evaluation metrics may be slightly optimistic and should not be considered a completely independent final performance estimate.

The final application uses a model retrained on all 5,160 cleaned messages.

## 8. Project Structure

```text
sms-spam-classifier/
│
├── SMSclassifier.ipynb
│
├── app.py
│
├── model.joblib
│
├── vectorizer.joblib
│
├── requirements.txt
│
└── README.md
```

| File | Description |
|---|---|
| SMSclassifier.ipynb | Notebook containing data cleaning, model training and evaluation |
| app.py | Streamlit application |
| model.joblib | Saved Multinomial Naive Bayes model |
| vectorizer.joblib | Saved TF-IDF vectorizer |
| requirements.txt | Required Python libraries |
| README.md | Project documentation |

## 9. Installation and Execution

Follow these steps to run the application locally.

### Step 1: Clone the repository

```bash
git clone https://github.com/Aryan-png-tech/sms-spam-classifier.git
```

### Step 2: Navigate to the project directory

```bash
cd sms-spam-classifier
```

### Step 3: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run the Streamlit application

```bash
streamlit run app.py
```

### Step 5: Use the application

- Open the local URL displayed in the terminal.
- Enter an SMS message in the input field.
- Click the Check button.
- The application displays whether the message is classified as Spam or Ham.

**Note:** The saved model and vectorizer files must be present in the project directory before running the application.

## 10. Limitations

- The model is trained on the SMS Spam Collection dataset and may not recognize every type of modern spam message.
- The model primarily learns patterns from the words and text features present in its training data.
- Unusual wording, new scam techniques and messages with very different language patterns may result in incorrect predictions.
- The model does not verify URLs, sender identities or the actual safety of external links.
- A high accuracy score does not guarantee that every new SMS will be classified correctly.

## 11. Future Improvements

Possible improvements include:

- Training and evaluating the model on larger and more recent SMS datasets.
- Experimenting with additional classification algorithms.
- Improving text preprocessing.
- Adding support for multiple languages.
- Improving the user interface.
- Exploring more advanced NLP techniques.

## 12. Conclusion

The SMS Spam Classifier demonstrates how Machine Learning and Natural Language Processing can be used to solve a practical text-classification problem.

Using TF-IDF vectorization and the Multinomial Naive Bayes algorithm, the project successfully classifies SMS messages into Spam and Ham categories.

The Streamlit interface makes the trained model accessible through a simple web application, demonstrating the practical implementation of a basic Machine Learning project.

---

**Repository:** https://github.com/Aryan-png-tech/sms-spam-classifier

**Dataset:** UCI SMS Spam Collection
