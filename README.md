# 🌸 Iris Flower Classification using Machine Learning

A Flask-based web application that predicts the species of an Iris flower using a trained Random Forest Machine Learning model.

## 📌 Project Overview

This project classifies Iris flowers into one of the following species:

* Setosa
* Versicolor
* Virginica

The application accepts four flower measurements from the user and predicts the flower species using a trained Random Forest classifier.

---

## 🚀 Features

* User-friendly Flask web interface
* Random Forest Classification model
* Feature scaling using StandardScaler
* One-Hot Encoding for target labels
* Predicts unseen flower samples
* Model, scaler, and encoder saved using Pickle
* Responsive and clean user interface

---

## 🛠️ Tech Stack

* Python
* Flask
* NumPy
* Pandas
* Scikit-learn
* Seaborn
* HTML5
* CSS3
* Pickle

---

## 📂 Project Structure

```text
iris-flower-classification/
│
├── app.py
├── iris_classification.ipynb
├── iris_data.sav
├── scaler.sav
├── encoder.sav
├── requirements.txt
├── README.md
│
├── static/
│   └── style.css
│
└── templates/
    └── index.html
```

---

## 📊 Dataset

The project uses the **Iris Dataset**, which contains 150 flower samples from three different Iris species.

### Input Features

* Sepal Length
* Sepal Width
* Petal Length
* Petal Width

### Target

* Setosa
* Versicolor
* Virginica

---

## ⚙️ Machine Learning Workflow

1. Load the Iris dataset
2. Perform One-Hot Encoding on the target labels
3. Split the dataset into training and testing sets
4. Scale the input features using StandardScaler
5. Train a Random Forest Classifier
6. Evaluate model performance
7. Save the trained model, scaler, and encoder using Pickle
8. Build a Flask web application
9. Predict the species from user input

---

## ▶️ Installation

Clone the repository:

```bash
git clone https://github.com/rajaji98/iris-flower-classification.git
```

Move into the project directory:

```bash
cd iris-flower-classification
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000
```

---

## 💻 Example Input

| Feature      | Value |
| ------------ | ----: |
| Sepal Length |   6.0 |
| Sepal Width  |   2.2 |
| Petal Length |   4.0 |
| Petal Width  |   1.0 |

### Prediction

```text
Versicolor
```

---

## 📷 Application Preview

Add screenshots of your application here.

Example:

```
Home Page Screenshot

Prediction Result Screenshot
```

---

## 📈 Future Improvements

* Deploy the application online
* Improve UI using Bootstrap
* Add input validation
* Display prediction probabilities
* Compare multiple machine learning models
* Add visualizations for the Iris dataset

---

## 👨‍💻 Author

**Arun Singh**

* GitHub: https://github.com/rajaji98
* LinkedIn: Add your LinkedIn profile URL here

---

## ⭐ If you found this project useful

Please consider giving this repository a **Star ⭐**.
