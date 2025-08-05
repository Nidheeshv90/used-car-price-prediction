
from flask import Flask, render_template, request, redirect, url_for
import joblib
import pandas as pd

app = Flask(__name__)
model = joblib.load('model/car_price_model.pkl')

@app.route('/')
def login():
    return render_template('login.html')

@app.route('/login', methods=['POST'])
def check_login():
    if request.form['email'] == 'admin@example.com' and request.form['password'] == 'password123':
        return redirect(url_for('input_form'))
    return "Invalid Credentials"

@app.route('/input')
def input_form():
    return render_template('input.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        year = int(request.form['year'])
        km_driven = int(request.form['km_driven'])
        fuel = request.form['fuel']
        seller_type = request.form['seller_type']
        transmission = request.form['transmission']
        owner = request.form['owner']

        # Compute car_age as used during training
        current_year = 2025
        car_age = current_year - year

        # DataFrame with training-compatible format
        input_df = pd.DataFrame([{
            'km_driven': km_driven,
            'fuel': fuel,
            'seller_type': seller_type,
            'transmission': transmission,
            'owner': owner,
            'car_age': car_age
        }])

        # Predict
        prediction = model.predict(input_df)[0]
        return render_template("result.html", price=round(prediction, 2))


    except Exception as e:
        return f"<h3>Error: {str(e)}</h3>"

if __name__ == '__main__':
    app.run(port=5002)

