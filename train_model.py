
import pandas as pd
import joblib
from preprocessing import clean_email

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.metrics import accuracy_score, classification_report

# 1. Load the dataset
df = pd.read_csv("spam_ham_dataset.csv")

# 2. Clean the dataset
df = df[["text", "label_num"]].dropna()
df = df.drop_duplicates(subset=["text"])

# 3. Define features and labels
X = df["text"]
y = df["label_num"]

# 4. Split the dataset (80% training, 20% testing)
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

# 5. Build the machine learning pipeline
model = Pipeline([
   ("tfidf", TfidfVectorizer(
    preprocessor=clean_email,
    stop_words="english",
    max_features=10000,
    ngram_range=(1, 2)
)),
    ("classifier", LogisticRegression(
        max_iter=1000,
        class_weight="balanced"
    ))
])

# 6. Train the model
model.fit(X_train, y_train)

# 7. Evaluate the model
predictions = model.predict(X_test)

print("MailGuard AI - Training Results")
print(f"Accuracy: {accuracy_score(y_test, predictions):.2%}")

print("\nClassification Report:")
print(classification_report(
    y_test, predictions,
    target_names=["Legitimate", "Spam"]
))

# 8. Save the trained model
joblib.dump(model, "model.pkl")

print("\nModel saved successfully!")