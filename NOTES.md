Project: Fake News Detection

Dataset:
- Fake.csv
- True.csv

Model:
- KNN

Vectorizer:
- TF-IDF (max_features=10000)

Performance:
- Accuracy : 0.8979637502797047
- Precision: 0.8661848445028472
- Recall   : 0.9292763157894737
- F1 Score : 0.8966220811607345

Common Issues:
- Save the fitted TF-IDF vectorizer after fit_transform().
- model.pkl and vectorizer.pkl must be in the project folder.
- Install requirements before running app.py.