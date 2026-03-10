import pickle
import numpy as np
from flask import Flask, render_template, request

app = Flask(__name__)

# Load models
linear_model = pickle.load(open('linear_model.pkl', 'rb'))
ridge_model = pickle.load(open('ridge_model.pkl', 'rb'))
svm_model = pickle.load(open('svm_model.pkl', 'rb'))

# Load encoder
label = pickle.load(open('label.pkl','rb'))

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():

    values = list(request.form.values())

    # Convert numeric values
    values[0] = float(values[0])  # area
    values[1] = float(values[1])  # bedrooms
    values[2] = float(values[2])  # bathrooms
    values[3] = float(values[3])  # stories
    values[5] = float(values[5])  # parking

    # Encode airconditioning
    values[4] = label.transform([values[4]])[0]

    features = [np.array(values)]

    # Predictions
    linear_pred = linear_model.predict(features)
    ridge_pred = ridge_model.predict(features)
    svm_pred = svm_model.predict(features)

    linear_output = round(linear_pred[0],2)
    ridge_output = round(ridge_pred[0],2)
    svm_output = round(svm_pred[0],2)

    return render_template(
        'index.html',
        prediction_text1=f'Linear Price: {linear_output}',
        prediction_text2=f'Ridge Price: {ridge_output}',
        prediction_text3=f'SVM Price: {svm_output}'
    )

if __name__ == "__main__":
    app.run(debug=True)