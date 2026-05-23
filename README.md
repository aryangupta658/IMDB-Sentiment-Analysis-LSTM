# 🎬 IMDB Movie Review Sentiment Analysis using LSTM

![Python](https://img.shields.io/badge/Python-3.10-blue)
![Flask](https://img.shields.io/badge/Flask-Web%20Framework-black)
![TensorFlow](https://img.shields.io/badge/TensorFlow-Deep%20Learning-orange)
![Keras](https://img.shields.io/badge/Keras-LSTM-red)
![NLP](https://img.shields.io/badge/NLP-Sentiment%20Analysis-brightgreen)
![Status](https://img.shields.io/badge/Project-Localhost%20Working-success)

---

## 📌 Project Overview

**IMDB Movie Review Sentiment Analysis using LSTM** is a Flask-based deep learning web application that predicts whether a movie review is **Positive** or **Negative**.

The project uses an **LSTM neural network model** trained on movie review text data. Users can enter a movie review into the web interface, submit it, and instantly receive the predicted sentiment along with the model confidence score.

This project demonstrates how **Natural Language Processing**, **Deep Learning**, and **Flask** can be combined to create a real-time sentiment analysis web application.

---

## ✨ Features

✅ Flask-based deep learning web application  
✅ Predicts movie review sentiment  
✅ Classifies reviews as Positive or Negative  
✅ Uses LSTM model for text classification  
✅ Clean and professional user interface  
✅ Accepts custom movie review input  
✅ Displays prediction result clearly  
✅ Shows confidence percentage  
✅ Tokenizer and max length files integrated  
✅ Runs successfully on localhost  
✅ Beginner-friendly project structure  
✅ Ready for portfolio presentation

---

## 🧠 Deep Learning Model

This project uses an **LSTM model** for sentiment analysis.

**LSTM** stands for **Long Short-Term Memory**, a type of Recurrent Neural Network that is useful for sequence-based data like text. It helps the model understand word order, context, and sentiment patterns in movie reviews.

The model was trained on movie review data and later integrated into a Flask web application for real-time prediction.

---

## 📥 Input

The application accepts a movie review as text.

Example input:

```txt
A beautiful movie with strong performances and a very touching story. I would definitely recommend it.
```

---

## 📤 Output

The system predicts one of the following outputs:

✅ **Positive Review**  
❌ **Negative Review**

It also displays the model confidence percentage.

Example output:

```txt
Prediction Result: Positive Review
Confidence: 99.06%
```

---

## 🛠️ Tech Stack

| Technology | Purpose                                   |
| ---------- | ----------------------------------------- |
| Python     | Programming language                      |
| Flask      | Backend web framework                     |
| HTML       | Web page structure                        |
| CSS        | Styling and layout                        |
| TensorFlow | Deep learning framework                   |
| Keras      | LSTM model building/loading               |
| NumPy      | Numerical processing                      |
| Pickle     | Loading tokenizer and max length          |
| NLP        | Text preprocessing and sentiment analysis |
| GitHub     | Version control and repository hosting    |

---

## 📁 Project Structure

```bash
IMDB-Sentiment-Analysis-LSTM/
│
├── imdb_lstm_model/
│
├── screenshots/
│   ├── home.png
│   ├── positive.png
│   └── negative.png
│
├── static/
│   └── style.css
│
├── templates/
│   └── index.html
│
├── app.py
├── imdb_lstm_model.keras
├── imdb-lstm.ipynb
├── model.weights.h5
├── tokenizer.pkl
├── max_length.pkl
├── requirements.txt
├── Procfile
├── .gitignore
└── README.md
```

---

## 📸 Screenshots

### 🏠 Home Page

![Home Page](./screenshots/home.png)

---

### ✅ Positive Review Prediction

![Positive Review Prediction](./screenshots/positive.png)

---

### ❌ Negative Review Prediction

![Negative Review Prediction](./screenshots/negative.png)

---

## ⚙️ Installation and Setup

Follow these steps to run the project locally on your system.

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/aryangupta658/IMDB-Sentiment-Analysis-LSTM.git
```

### 2️⃣ Move into the Project Folder

```bash
cd IMDB-Sentiment-Analysis-LSTM
```

### 3️⃣ Create a Virtual Environment

```bash
python3 -m venv venv
```

### 4️⃣ Activate the Virtual Environment

For Linux / Mac:

```bash
source venv/bin/activate
```

For Windows:

```bash
venv\Scripts\activate
```

### 5️⃣ Install Required Libraries

```bash
pip install -r requirements.txt
```

### 6️⃣ Run the Flask Application

```bash
python app.py
```

### 7️⃣ Open in Browser

```bash
http://127.0.0.1:5000/
```

---

## 📦 Requirements

The project uses the following Python libraries:

```txt
Flask
tensorflow
numpy
gunicorn
```

For stable local setup, fixed versions can be used:

```txt
Flask==3.0.3
tensorflow==2.15.0
numpy==1.26.4
gunicorn==22.0.0
```

---

## 🧪 Example Test Cases

You can test the application using sample movie reviews.

### Example 1: Positive Review

```txt
A beautiful movie with strong performances and a very touching story. I would definitely recommend it.
```

Expected output:

```txt
Positive Review
Confidence: 99.06%
```

---

### Example 2: Negative Review

```txt
This was one of the worst movies I have seen. Nothing about it felt interesting or original.
```

Expected output:

```txt
Negative Review
Confidence: 99.27%
```

---

## 📊 Dataset

This project is based on an IMDB movie review sentiment dataset.

The dataset contains movie reviews labeled as either positive or negative. The model learns sentiment patterns from review text and predicts whether a new review expresses a positive or negative opinion.

Sentiment classes:

```txt
Positive
Negative
```

---

## 📊 Project Workflow

```bash
1. Load IMDB movie review dataset
2. Clean and preprocess review text
3. Tokenize text data
4. Convert text into padded sequences
5. Build LSTM deep learning model
6. Train model on sentiment data
7. Evaluate model performance
8. Save trained model weights
9. Save tokenizer using Pickle
10. Save max sequence length using Pickle
11. Build Flask web application
12. Create HTML and CSS dashboard
13. Accept movie review input from user
14. Preprocess user input text
15. Predict sentiment using trained LSTM model
16. Display sentiment result and confidence score
17. Push complete project to GitHub
```

---

## 🚀 Deployment Status

This project is currently **not deployed**.

It is running successfully on **localhost** using Flask.

Local URL:

```bash
http://127.0.0.1:5000/
```

---

## 🔮 Future Improvements

🚀 Deploy the project on Render or Hugging Face Spaces  
🚀 Add advanced NLP models like BERT  
🚀 Add neutral sentiment classification  
🚀 Add sentiment probability visualization  
🚀 Add review history feature  
🚀 Add support for longer reviews  
🚀 Improve mobile responsiveness  
🚀 Add downloadable prediction report  
🚀 Add database support for storing reviews

---

## ⚠️ Disclaimer

This project is created for **educational and learning purposes only**.

The prediction result is generated using a deep learning model and may not always be perfect. Sentiment prediction can be affected by sarcasm, context, writing style, slang, and model training data.

---

## 👨‍💻 Author

**Aryan Gupta**

GitHub: [aryangupta658](https://github.com/aryangupta658)

---

## 📌 Project Status

✅ Project Completed  
✅ LSTM Model Trained  
✅ Tokenizer Saved  
✅ Max Length Saved  
✅ Flask Dashboard Created  
✅ Movie Review Input Added  
✅ Prediction Result Displayed  
✅ Confidence Score Displayed  
✅ Screenshots Added  
✅ Running Successfully on Localhost  
✅ Ready for GitHub  
✅ Ready for Portfolio

---

## ⭐ Support

If you like this project, consider giving it a ⭐ on GitHub.

---
