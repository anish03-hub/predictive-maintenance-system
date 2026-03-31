from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib

app = Flask(__name__)
CORS(app)

# Load trained model
model = joblib.load('model.pkl')

@app.route('/')
def home():
    return "✅ Predictive Maintenance API Running"

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.json

        temp = float(data['temp'])
        vibration = float(data['vibration'])
        pressure = float(data['pressure'])

        prediction = model.predict([[temp, vibration, pressure]])

        prob = model.predict_proba([[temp, vibration, pressure]])
        confidence = max(prob[0]) * 100

        if prediction[0] == 1:
            result = "⚠️ High Risk of Failure"
        else:
            result = "✅ Machine is Safe"

        return jsonify({
            "prediction": int(prediction[0]),
            "result": result,
            "confidence": round(confidence, 2)
        })

    except Exception as e:
        return jsonify({"error": str(e)})

if __name__ == '__main__':
    app.run(debug=True)