import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import pickle
import os

def train_model():
    # Load dataset
    df = pd.read_csv('data/thalassemia_data.csv')

    X = df[['age', 'family_history', 'carrier_status', 'pregnancy', 'hb', 'mcv', 'mch']]
    y = df['risk']

    # Split
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # Train Random Forest
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)

    # Accuracy
    preds = model.predict(X_test)
    acc = accuracy_score(y_test, preds)
    print(f"Model Accuracy: {acc * 100:.2f}%")

    # Save model
    with open('model.pkl', 'wb') as f:
        pickle.dump(model, f)
    print("Model saved as model.pkl")
    return model

def load_model():
    if not os.path.exists('model.pkl'):
        train_model()
    with open('model.pkl', 'rb') as f:
        return pickle.load(f)

def predict_risk(age, family_history, carrier_status, pregnancy, hb, mcv, mch):
    model = load_model()
    features = [[age, family_history, carrier_status, pregnancy, hb, mcv, mch]]
    prediction = model.predict(features)[0]
    probability = model.predict_proba(features)[0]

    risk_labels = {0: 'Low', 1: 'Medium', 2: 'High'}
    risk_colors = {0: 'green', 1: 'orange', 2: 'red'}

    return {
        'risk_level': risk_labels[prediction],
        'risk_color': risk_colors[prediction],
        'risk_score': prediction,
        'confidence': round(max(probability) * 100, 1)
    }

if __name__ == '__main__':
    train_model()
