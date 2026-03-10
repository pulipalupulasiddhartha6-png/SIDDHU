from flask import Flask, request, jsonify
from flask_cors import CORS
import pickle
import numpy as np

app = Flask(__name__)
CORS(app) # Enable communication with React

# Load the trained model
with open('hemoscan_model.pkl', 'rb') as f:
    model = pickle.load(f)

@app.route('/predict', methods=['POST'])
def predict():
    data = request.json
    
    # Extract features from request
    features = [
        float(data['hemoglobin']),
        int(data['age']),
        int(data['gender']),
        int(data['fatigue']),
        int(data['is_vegetarian'])
    ]
    
    prediction = model.predict([features])[0]
    probability = model.predict_proba([features])[0][1]

    recommendation = "Maintain a healthy diet."
    if prediction == 1:
        recommendation = "High Risk: Please consult a doctor for a CBC test and increase iron-rich foods."

    return jsonify({
        'risk_level': "High" if prediction == 1 else "Low",
        'probability': round(probability * 100, 2),
        'recommendation': recommendation
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)
