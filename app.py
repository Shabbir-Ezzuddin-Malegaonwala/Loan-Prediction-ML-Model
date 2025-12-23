from flask import Flask, render_template, request
import pandas as pd
import pickle
import os

# Initialize Flask application
app = Flask(__name__)

def evaluate_loan_eligibility(applicant_data):
    """
    Evaluate loan eligibility using voting classifier
    
    Args:
        applicant_data (DataFrame): Loan applicant information
    
    Returns:
        str: Loan eligibility result
    """
    try:
        # Load pre-trained models
        transformer_path = os.path.join(os.path.dirname(__file__), "columntrans.pkl")
        classifier_path = os.path.join(os.path.dirname(__file__), "model.pkl")
        
        column_transformer = pickle.load(open(transformer_path, "rb"))
        voting_classifier = pickle.load(open(classifier_path, "rb"))

        # Transform and predict
        transformed_data = column_transformer.fit_transform(applicant_data)
        prediction = voting_classifier.predict(transformed_data)[0]

        if prediction == 1:
            return "✅ Congratulations! You are eligible for the loan. Your application shows strong credentials. 🎉"
        else:
            return "⚠️ Unfortunately, based on current information, loan approval may be challenging. Consider improving your credit profile. 📊"
    
    except Exception as e:
        return f"Error in evaluation: {str(e)}"
    
@app.route("/")
def home():
    """Render the home page"""
    return render_template("home.html")

@app.route("/predict", methods=["POST"])
def process_application():
    """Process loan application and return eligibility result"""
    try:
        # Extract applicant information
        gender = request.form.get("Gender")
        married_status = request.form.get("Married")
        dependents_count = float(request.form.get("Dependents"))
        education_level = request.form.get("Education")
        self_employed = request.form.get("Self_Employed")
        applicant_income = float(request.form.get("ApplicantIncome"))
        coapplicant_income = float(request.form.get("CoapplicantIncome"))
        loan_amount = float(request.form.get("LoanAmount"))
        loan_term = float(request.form.get("Loan_Amount_Term"))
        credit_history = float(request.form.get("Credit_History"))
        property_area = request.form.get("Property_Area")

        # Create DataFrame with applicant data
        applicant_df = pd.DataFrame(
            data=[[gender, married_status, dependents_count, education_level, self_employed, 
                   applicant_income, coapplicant_income, loan_amount, loan_term, credit_history, property_area]],
            columns=['Gender', 'Married', 'Dependents', 'Education', 'Self_Employed',
                    'ApplicantIncome', 'CoapplicantIncome', 'LoanAmount',
                    'Loan_Amount_Term', 'Credit_History', 'Property_Area']
        )

        # Get eligibility result
        result = evaluate_loan_eligibility(applicant_df)
        return render_template("display.html", data=result)
    
    except Exception as e:
        error_msg = f"An error occurred while processing your application: {str(e)}"
        return render_template("display.html", data=error_msg)

if __name__ == "__main__":
    app.run(debug=True, host='0.0.0.0', port=5004)


    


