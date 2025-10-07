# Email Spam Classification Project

This project implements an email spam classification system using machine learning. It includes a Jupyter notebook for training the model and a Streamlit web application for testing the trained model with user input.

## 📁 Project Structure

```
Classification/
├── README.md                           # This file
├── email_classification_notebook.ipynb # Jupyter notebook for model training
├── email_classifier_model.pkl         # Trained Naive Bayes model (generated)
├── vectorizer.pkl                     # Fitted CountVectorizer (generated)
├── learn_skit_model.pkl               # Legacy model file (if exists)
├── app/
│   └── app.py                         # Streamlit web application
└── dataset/
    └── email_classification_data_set.csv # Training dataset
        https://www.kaggle.com/code/ayushds21/email-spam-classification
```

## 🎯 What This Project Does

This email spam classification system:

1. **Trains a Machine Learning Model**: Uses a Naive Bayes classifier with CountVectorizer to learn patterns in email text that indicate spam vs legitimate emails
2. **Provides Interactive Testing**: Offers a user-friendly web interface where you can input any email text and get real-time spam/not spam predictions
3. **Uses Standard ML Pipeline**: Demonstrates text preprocessing, feature extraction, model training, evaluation, and deployment

### Technical Details

- **Algorithm**: Multinomial Naive Bayes classifier
- **Feature Extraction**: CountVectorizer (bag-of-words approach)
- **Framework**: scikit-learn for ML, Streamlit for web UI
- **Data Split**: 70% training, 30% testing
- **Output**: Binary classification (Spam / Not Spam)

## 🚀 How to Run

### Prerequisites

Make sure you have Python installed with the following packages:

```bash
pip install pandas numpy scikit-learn streamlit joblib
```

### Step 1: Train the Model

1. Open the Jupyter notebook:

   ```bash
   jupyter notebook email_classification_notebook.ipynb
   ```

2. Run all cells in the notebook to:

   - Load and explore the dataset
   - Train the Naive Bayes classifier
   - Evaluate model performance
   - Save the trained model and vectorizer

3. Ensure the following files are generated:
   - `email_classifier_model.pkl`
   - `vectorizer.pkl`

### Step 2: Run the Streamlit App

1. Navigate to the app directory:

   ```bash
   cd app
   ```

2. Start the Streamlit application:

   ```bash
   streamlit run app.py
   ```

3. The app will open in your default web browser (usually at `http://localhost:8501`)

### Step 3: Test the Model

1. In the Streamlit interface, enter any email text in the text area
2. Click the "Predict" button
3. The app will display whether the email is classified as "Spam" or "Not Spam"

## 📊 Model Performance

The model's performance metrics (accuracy, precision, recall, F1-score) are displayed when you run the evaluation cells in the Jupyter notebook.

## 🔍 Example Usage

Try testing with these sample emails:

**Spam Example:**

```
Get cheap meds online now! viagra cialis lowest prices! Click here to buy now!!!
```

**Not Spam Example:**

```
Hi John, hope you're doing well. Can we schedule a meeting for next Tuesday to discuss the project timeline?
```

## 📝 Notes

- The model is trained on the provided dataset and may not generalize perfectly to all types of emails
- For production use, consider retraining with more diverse and recent email data
- The CountVectorizer approach is simple but effective for this demonstration

## 🛠️ Troubleshooting

**If you get "Vectorizer file not found" error:**

- Make sure you've run all cells in the Jupyter notebook
- Check that `vectorizer.pkl` exists in the project root directory

**If the app doesn't start:**

- Ensure you're in the `app` directory when running `streamlit run app.py`
- Check that all required packages are installed

## 📚 Learning Objectives

This project demonstrates:

- Text preprocessing and feature extraction
- Binary classification with Naive Bayes
- Model persistence with joblib
- Web app development with Streamlit
- End-to-end ML pipeline from training to deployment
