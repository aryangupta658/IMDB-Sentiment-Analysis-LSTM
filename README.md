# 🎬 Movie Review Sentiment Analysis System

![Python](https://img.shields.io/badge/Python-3.10-blue)
![Flask](https://img.shields.io/badge/Flask-Web%20Framework-black)
![TensorFlow](https://img.shields.io/badge/TensorFlow-Deep%20Learning-orange)
![Keras](https://img.shields.io/badge/Keras-LSTM-red)
![NLP](https://img.shields.io/badge/NLP-Sentiment%20Analysis-brightgreen)
![Status](https://img.shields.io/badge/Project-Localhost%20Working-success)

---

## 📌 Project Overview

**Movie Review Sentiment Analysis System** is a Flask-based deep learning web application that predicts whether a movie review is **Positive** or **Negative**.

The project uses an **LSTM-based deep learning model** trained for sentiment classification. Users can enter a movie review into the web dashboard, submit it, and instantly receive the predicted sentiment along with the model confidence score.

This project demonstrates how Natural Language Processing, deep learning, and Flask can be combined to build a real-time text classification web application.

---

## ✨ Features

✅ Flask-based deep learning web application  
✅ Movie review sentiment prediction  
✅ Predicts Positive or Negative review  
✅ Uses LSTM model for text classification  
✅ Clean and professional user interface  
✅ Accepts custom movie review text input  
✅ Displays prediction result clearly  
✅ Shows confidence percentage  
✅ Runs successfully on localhost  
✅ Beginner-friendly project structure

---

## 🧠 Deep Learning Model

This project uses an **LSTM model** for sentiment analysis.

LSTM stands for **Long Short-Term Memory**, which is a type of Recurrent Neural Network designed to work well with sequential data such as text. It helps the model understand the context and meaning of words in a movie review.

The trained model is loaded inside the Flask application and used to predict whether the review expresses a positive or negative sentiment.

---

## 📥 Input

The application accepts a movie review as text.

Example input:

```txt
A beautiful movie with strong performances and a very touching story. I would definitely recommend it.
```

---

## 📤 Output

The system predicts:

```txt
Positive Review
or
Negative Review
```

It also displays the model confidence percentage.

Example output:

```txt
Prediction Result: Positive Review
Confidence: 99.06%
```

---

## 🛠️ Tech Stack

| Technology                  | Purpose                                   |
| --------------------------- | ----------------------------------------- |
| Python                      | Programming language                      |
| Flask                       | Backend web framework                     |
| HTML                        | Web page structure                        |
| CSS                         | Styling and layout                        |
| TensorFlow                  | Deep learning framework                   |
| Keras                       | LSTM model building/loading               |
| NumPy                       | Numerical processing                      |
| Pickle                      | Loading tokenizer and preprocessing files |
| Natural Language Processing | Text sentiment classification             |
| GitHub                      | Version control and repository hosting    |

---

## 📁 Project Structure

```bash
Text-Summary/
│
├── screenshots/
│   ├── home.png
│   ├── result1.png
│   └── result2.png
│
├── static/
│   └── style.css
│
├── templates/
│   └── index.html
│
├── app.py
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

![Home Page](screenshots/home.png)

---

### ✅ Positive Review Prediction

![Positive Review Prediction](screenshots/positive.png)

---

### ❌ Negative Review Prediction

![Negative Review Prediction](screenshots/negative.png)

---

## ⚙️ Installation and Setup

Follow these steps to run the project locally on your system.

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/aryanheree/Text-Summary.git
```

### 2️⃣ Move into the Project Folder

```bash
cd Text-Summary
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

This project is based on a movie review sentiment dataset.

The dataset contains movie reviews labeled as positive or negative. The model learns patterns from the review text and predicts sentiment based on words, phrases, and context.

Sentiment classes:

```txt
Positive
Negative
```

---

## 📊 Project Workflow

```bash
1. Load movie review dataset
2. Clean and preprocess review text
3. Tokenize text data
4. Convert text into padded sequences
5. Build LSTM deep learning model
6. Train model on sentiment data
7. Evaluate model performance
8. Save trained model
9. Save tokenizer and max length files
10. Build Flask web application
11. Create HTML and CSS dashboard
12. Accept movie review input from user
13. Preprocess user input text
14. Predict sentiment using trained LSTM model
15. Display sentiment result and confidence score
16. Push complete project to GitHub
```

---

## 🔮 Future Improvements

🚀 Deploy the project on Render or Hugging Face Spaces  
🚀 Add more advanced NLP models like BERT  
🚀 Add sentiment probability visualization  
🚀 Add review history  
🚀 Add support for longer reviews  
🚀 Add neutral sentiment class  
🚀 Improve UI responsiveness  
🚀 Add downloadable prediction report  
🚀 Add database support for storing reviews

---

## ⚠️ Disclaimer

This project is created for **educational and learning purposes only**.

The prediction result is generated using a deep learning model and may not always be perfect. Sentiment prediction depends on text quality, language style, sarcasm, context, and model training data.

---

## 👨‍💻 Author

**Aryan Gupta**

GitHub: [aryanheree](https://github.com/aryanheree)

---

## 📌 Project Status

✅ Project Completed  
✅ LSTM Model Trained  
✅ Tokenizer Saved  
✅ Flask Dashboard Created  
✅ Movie Review Input Added  
✅ Prediction Result Displayed  
✅ Confidence Score Displayed  
✅ Screenshots Added  
✅ Running Successfully on Localhost  
✅ Ready for GitHub

---

## ⭐ Support

If you like this project, consider giving it a ⭐ on GitHub.

---
