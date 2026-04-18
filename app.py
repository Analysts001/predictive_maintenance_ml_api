from flask import Flask, request, jsonify
import pickle
import numpy as np

app = Flask(__name__)

model = pickle.load(open("predictive_maintenance_model.pkl", "rb"))

@app.route('/')
def home():
    return "Predictive Maintenance ML API is running"

@app.route('/predict', methods=['POST'])
def predict():
    data = request.json["data"]
    data = np.array(data).reshape(1, -1)

    prediction = model.predict(data)

    return jsonify({"prediction": int(prediction[0])})

if __name__ == "__main__":
    app.run(debug=True)