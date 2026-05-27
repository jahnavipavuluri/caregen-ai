# CareGen AI — Thalassemia Detection & Awareness Platform

An AI-powered web application for early Thalassemia risk detection, awareness, and patient support — available in English, Telugu, and Hindi.

---

## 🚀 Features

- 🤖 **ML Risk Prediction** — Random Forest model predicts Low/Medium/High risk
- 🌐 **Multilingual** — Full support for English, Telugu (తెలుగు), and Hindi (हिंदी)
- 📊 **Statistics Dashboard** — Animated global and India Thalassemia statistics
- 💡 **Awareness Section** — What is Thalassemia, symptoms, and prevention steps
- 📍 **Nearby NGO Connect** — Connects patients to nearest Thalassemia foundations based on location
- 🚨 **Emergency Contact** — One-click helpline access for medium/high risk patients
- 📄 **PDF Report Download** — Personalized risk assessment report for doctor visits

---

## 🧠 ML Model

- **Algorithm:** Random Forest Classifier
- **Input Features:** Hemoglobin (HB), MCV, MCH, Family History, Carrier Status, Age, Pregnancy
- **Output:** Low / Medium / High Risk with confidence score
- **Training Data:** 1000 synthetic records based on clinical Thalassemia parameters

---

## 🗂️ Project Structure

```
caregen-ai/
├── app.py                    # Main Flask application
├── model.py                  # ML model training & prediction
├── requirements.txt
├── README.md
├── data/
│   └── thalassemia_data.csv  # Training dataset
├── static/
│   ├── translations.json     # English / Telugu / Hindi
│   └── ngos.json             # NGO database by location
└── templates/
    ├── index.html            # Home + Statistics Dashboard
    ├── awareness.html        # Awareness page
    ├── assessment.html       # Risk assessment form
    └── result.html           # Results + NGO + PDF download
```

---

## ⚙️ Installation & Setup

```bash
git clone https://github.com/jahnavipavuluri/caregen-ai.git
cd caregen-ai
pip install -r requirements.txt
py -3.11 app.py
```

Open browser at `http://127.0.0.1:5001`

---

## 🛠️ Tech Stack

| Technology | Purpose |
|------------|---------|
| Python | Core language |
| Flask | Web framework |
| scikit-learn | Random Forest ML model |
| pandas / numpy | Data processing |
| reportlab | PDF report generation |
| HTML / CSS / JS | Frontend UI |

---

## 📸 Screenshots

**Home Page**
![Home Page](screenshots/screenshot1.png)

**Risk Assessment Form**
![Assessment Form](screenshots/screenshot3.png)

**Blood Test Values**
![Blood Test](screenshots/screenshot4.png)

**Awareness Page**
![Awareness](screenshots/screenshot5.png)

**Statistics Dashboard**
![Statistics](screenshots/screenshot2.png)

---

## 👩‍💻 Developed By

**Pavuluri Jahnavi**  
GitHub: [github.com/jahnavipavuluri](https://github.com/jahnavipavuluri)
