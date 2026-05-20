from flask import Flask, render_template, request
import pickle
import re

from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Input, Embedding, LSTM, Dense, Dropout
from tensorflow.keras.preprocessing.sequence import pad_sequences

app = Flask(__name__)

# -----------------------------
# Load tokenizer and max_length
# -----------------------------
with open("tokenizer.pkl", "rb") as f:
    tokenizer = pickle.load(f)

with open("max_length.pkl", "rb") as f:
    max_length = pickle.load(f)

# -----------------------------
# Rebuild same model architecture
# Same as Kaggle training model
# -----------------------------
model = Sequential()

model.add(Input(shape=(200,)))

model.add(Embedding(
    input_dim=5000,
    output_dim=128
))

model.add(LSTM(
    128,
    dropout=0.5
))

model.add(Dropout(0.3))

model.add(Dense(64, activation='relu'))

model.add(Dropout(0.3))

model.add(Dense(1, activation='sigmoid'))

model.compile(
    loss='binary_crossentropy',
    optimizer='adam',
    metrics=['accuracy']
)

# -----------------------------
# Load weights file
# -----------------------------
model.load_weights("model.weights.h5")

print("Model weights loaded successfully!")


# -----------------------------
# Text cleaning function
# Same as training
# -----------------------------
def clean_text(text):
    text = text.lower()
    text = re.sub(r'<.*?>', ' ', text)
    text = re.sub(r'http\S+|www\S+', ' ', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text


# -----------------------------
# Prediction function
# -----------------------------
def predict_sentiment(review):
    cleaned_review = clean_text(review)

    sequence = tokenizer.texts_to_sequences([cleaned_review])

    padded_sequence = pad_sequences(
        sequence,
        maxlen=max_length,
        padding='post',
        truncating='post'
    )

    prediction = model.predict(padded_sequence)[0][0]

    if prediction >= 0.5:
        sentiment = "Positive"
        confidence = prediction * 100
    else:
        sentiment = "Negative"
        confidence = (1 - prediction) * 100

    return sentiment, confidence


# -----------------------------
# Flask route
# -----------------------------
@app.route("/", methods=["GET", "POST"])
def index():
    prediction = None
    confidence = None
    review_text = ""

    if request.method == "POST":
        review_text = request.form.get("review")

        if review_text.strip() != "":
            prediction, confidence = predict_sentiment(review_text)
            confidence = round(confidence, 2)

    return render_template(
        "index.html",
        prediction=prediction,
        confidence=confidence,
        review_text=review_text
    )


if __name__ == "__main__":
    app.run(debug=True)