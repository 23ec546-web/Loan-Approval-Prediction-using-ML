from flask import Flask, render_template, request
import joblib

# Create Flask App
app = Flask(__name__)

# Load Trained Model
model = joblib.load("loan_model.pkl")


# Home Page
@app.route('/')
def home():
    return render_template('index.html')


# Prediction Page
@app.route('/predict', methods=['POST'])
def predict():

    try:
        # Get values from form

        dependents = int(request.form['dependents'])
        education = int(request.form['education'])
        self_employed = int(request.form['self_employed'])
        income = float(request.form['income'])
        loan_amount = float(request.form['loan_amount'])
        loan_term = float(request.form['loan_term'])
        cibil = float(request.form['cibil'])
        residential = float(request.form['residential'])
        commercial = float(request.form['commercial'])
        luxury = float(request.form['luxury'])
        bank = float(request.form['bank'])

        # Create feature list

        features = [[
            dependents,
            education,
            self_employed,
            income,
            loan_amount,
            loan_term,
            cibil,
            residential,
            commercial,
            luxury,
            bank
        ]]

        # Predict

        prediction = model.predict(features)

        # Result

        if prediction[0] == 1:
            result = "Loan Approved"
        else:
            result = "Loan Rejected"

        return render_template(
            'index.html',
            prediction=result
        )

    except Exception as e:
        return render_template(
            'index.html',
            prediction=f"Error : {str(e)}"
        )


# Run Application

if __name__ == '__main__':
    app.run(debug=True)