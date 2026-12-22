# 📧 Fake Mail Detection System

### AI-Powered Email Spam Detection Platform

An intelligent email classification web application built using Python, Flask and Machine Learning. The system analyzes email messages and classifies them as **SPAM EMAIL** or **HAM EMAIL (Normal Email)**.

It also provides a dashboard to monitor email statistics and maintain prediction history.

---

## 🚀 Project Overview

The Fake Mail Detection System is designed to identify unwanted or suspicious email messages using Machine Learning.

Users can paste an email message into the application and receive an instant classification result. The application also maintains a history of previously analyzed emails, making it easier to track predictions.

## ✨ Key Features

- **Email Classification:** Identifies emails as SPAM or HAM.
- **AI-Based Prediction:** Uses a trained Machine Learning model for classification.
- **Interactive Dashboard:** Displays email analysis statistics.
- **Prediction History:** Stores previously analyzed email messages and their results.
- **Search Functionality:** Search through previous email predictions.
- **Delete Functionality:** Delete individual records or clear the complete history.
- **Responsive GUI:** Clean and user-friendly interface.
- **Real-Time Feedback:** Displays classification results through visually distinct result cards.

## 🖥️ Application Screenshots

### 1. Email Detection Interface

![Email Detection Interface](screenshots/homepage.png)

### 2. Dashboard Statistics

![Dashboard Statistics](screenshots/dashboard.png)

### 3. Prediction Results

![Email Prediction Result](screenshots/prediction.png)

### 4. Prediction History

![Prediction History](screenshots/history.png)


## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| HTML5 | Webpage structure |
| CSS3 | User interface and styling |
| Pandas | Data processing |
| Scikit-learn | Machine Learning |
| Joblib | Model serialization |

## 📂 Project Structure

```text
Fake-Mail-Detection/
│
├── app.py
├── requirements.txt
│
├── model/
│
├── static/
│   └── style.css
│
├── templates/
│   └── index.html
│
├── screenshots/
│   ├── homepage.png
│   ├── dashboard.png
│   ├── prediction.png
│   └── history.png
│
├── README.md
└── .gitignore
```

## ⚙️ Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/Janhvisahu21/Fake-Mail-Detection-System.git
```

### Step 2: Navigate to the Project Folder

```bash
cd Fake-Mail-Detection
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Virtual Environment

For Windows:

```bash
venv\Scripts\activate
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Run the Application

```bash
python app.py
```

### Step 7: Open in Browser

```text
http://127.0.0.1:5000/
```

## 📊 Dashboard Features

The dashboard provides:

- Total number of analyzed emails.
- Number of spam emails detected.
- Number of normal emails detected.
- Previous prediction records.
- Search and delete options for prediction history.

## 🔮 Future Enhancements

- Integration of advanced Machine Learning algorithms.
- Email attachment and URL analysis.
- Improved phishing email detection.
- Enhanced analytics and visualizations.
- Deployment on a cloud hosting platform.

## 👩‍💻 Author

**Janhavi Sahu**

GitHub: [Janhvi Sahu](https://github.com/Janhvisahu21)

---

⭐ If you find this project useful, consider giving it a star!