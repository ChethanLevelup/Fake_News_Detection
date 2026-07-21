# Fake News Detection using K-Nearest Neighbors (KNN)

## Overview

This project is a Machine Learning-based Fake News Detection system that classifies news articles as **Fake** or **Real** using Natural Language Processing (NLP). The application preprocesses news text, converts it into numerical features using **TF-IDF Vectorization**, and uses a **K-Nearest Neighbors (KNN)** classifier for prediction.

A Streamlit web application provides an easy-to-use interface where users can paste a news article and receive a prediction.

---

## Features

* Fake or Real news classification
* Text preprocessing pipeline
* TF-IDF feature extraction
* K-Nearest Neighbors (KNN) classifier
* Streamlit web application
* Serialized model and vectorizer using Pickle

---

## Technologies Used

* Python
* Pandas
* NumPy
* NLTK
* Scikit-learn
* Streamlit
* Pickle

---

## Project Structure

```text
Fake-News-Detection/
│
├── app.py                 # Streamlit application
├── NewsDet.py             # Text preprocessing
├── model.pkl              # Trained KNN model
├── vectorizer.pkl         # Trained TF-IDF vectorizer
├── Fake.csv               # Fake news dataset
├── True.csv               # Real news dataset
├── train.ipynb            # Model training notebook
├── requirements.txt
├── .gitignore
└── README.md
```

---

## Dataset

This project uses the Fake and Real News Dataset consisting of two CSV files:

* Fake.csv
* True.csv

The datasets are merged into a single dataset with the following labels:

* 0 — Fake News
* 1 — Real News

---

## Methodology

1. Load the datasets.
2. Merge fake and real news records.
3. Remove duplicate entries.
4. Combine the title and article text.
5. Perform text preprocessing:

   * Convert text to lowercase
   * Remove HTML tags
   * Remove URLs
   * Remove punctuation
   * Remove special characters
   * Tokenize text
   * Remove stopwords
   * Apply stemming
6. Convert text into TF-IDF vectors.
7. Split the data into training and testing sets.
8. Train the KNN classifier.
9. Evaluate the model.
10. Save the trained model and TF-IDF vectorizer.
11. Deploy the model using Streamlit.

---

## Model Performance

| Metric    |      Score |
| --------- | ---------: |
| Accuracy  | **89.79%** |
| Precision | **86.61%** |
| Recall    | **92.92%** |
| F1 Score  | **89.66%** |

### Confusion Matrix

```text
[[4071  611]
 [ 301 3955]]
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/your-username/Fake-News-Detection.git
```

Navigate to the project directory:

```bash
cd Fake-News-Detection
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Run the Streamlit application:

```bash
streamlit run app.py
```

---

## Example

### Input

```text
NASA announced that the James Webb Space Telescope has captured new images of a distant galaxy, providing scientists with valuable insights into the early universe.
```

### Output

```text
Real News
```

---


## Author

**Chethan C**


<img width="724" height="584" alt="Screenshot 2026-07-21 213400" src="https://github.com/user-attachments/assets/eaf58e8a-d4b1-4a64-94d9-f41bf2918d13" />

<img width="727" height="583" alt="Screenshot 2026-07-21 213425" src="https://github.com/user-attachments/assets/ea2f1115-0c59-414c-81b7-cb2fb633255e" />




