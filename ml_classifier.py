import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression


# Load dataset
data = pd.read_csv("data/incidents.csv")


# Input and output
X = data["report"]
y = data["incident_type"]


# Convert text into numbers
vectorizer = TfidfVectorizer()

X_vector = vectorizer.fit_transform(X)


# Create ML model
model = LogisticRegression(max_iter=1000)


# Train the model
model.fit(X_vector, y)


# Prediction function
def predict_incident(report):

    vector = vectorizer.transform([report])

    prediction = model.predict(vector)

    return prediction[0]