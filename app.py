from flask import Flask, render_template, request
import joblib
import numpy as np

app = Flask(__name__)
model = joblib.load('ionosphere_knn_model.pkl')

selected_features = [
    "feature_1", "feature_2", "feature_3", "feature_4", "feature_5", "feature_6"
]

placeholder_values = {
    "feature_1": 1,
    "feature_2": 0,
    "feature_3": 0.99539,
    "feature_4": -0.05889,
    "feature_5": 0.85243,
    "feature_6": 0.02306
}

@app.route('/', methods=['GET', 'POST'])
def index():
    prediction = None
    probability = None
    if request.method == 'POST':
        inputs = [float(request.form[f]) for f in selected_features]
        mean_values = np.zeros(34)
        for i, feat in enumerate(selected_features):
            idx = int(feat.split('_')[1]) - 1
            mean_values[idx] = inputs[i]
        pred = model.predict([mean_values])[0]
        prob = model.predict_proba([mean_values])[0][pred] * 100
        prediction = "Good Signal" if pred == 1 else "Bad Signal"
        probability = round(prob, 2)
    return render_template(
        'index.html',
        features=selected_features,
        placeholders=placeholder_values,
        prediction=prediction,
        probability=probability
    )

if __name__ == '__main__':
    app.run(debug=True)
