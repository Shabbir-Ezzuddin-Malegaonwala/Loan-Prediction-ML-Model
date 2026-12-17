"""The questions on the form. The same list drives training, checks and the page."""

FIELDS = [
    {
        "name": "Gender",
        "label": "Gender",
        "kind": "choice",
        "options": {
            "Female": "Female",
            "Male": "Male",
        },
        "default": "Female",
    },
    {
        "name": "Married",
        "label": "Married",
        "kind": "choice",
        "options": {
            "Yes": "Yes",
            "No": "No",
        },
        "default": "Yes",
    },
    {
        "name": "Dependents",
        "label": "Dependents",
        "kind": "choice",
        "options": {
            "0": "None",
            "1": "1",
            "2": "2",
            "3+": "3 or more",
        },
        "default": "0",
    },
    {
        "name": "Education",
        "label": "Education",
        "kind": "choice",
        "options": {
            "Graduate": "Graduate",
            "Not Graduate": "Not Graduate",
        },
        "default": "Graduate",
    },
    {
        "name": "Self_Employed",
        "label": "Self-employed",
        "kind": "choice",
        "options": {
            "No": "No",
            "Yes": "Yes",
        },
        "default": "No",
    },
    {
        "name": "ApplicantIncome",
        "label": "Applicant monthly income",
        "kind": "number",
        "min": 0,
        "max": 100000,
        "step": 1,
        "default": 5000,
    },
    {
        "name": "CoapplicantIncome",
        "label": "Co-applicant monthly income",
        "kind": "number",
        "min": 0,
        "max": 100000,
        "step": 1,
        "default": 1500,
    },
    {
        "name": "LoanAmount",
        "label": "Loan amount (thousands)",
        "kind": "number",
        "min": 5,
        "max": 1000,
        "step": 1,
        "default": 130,
    },
    {
        "name": "Loan_Amount_Term",
        "label": "Loan term (months)",
        "kind": "number",
        "min": 12,
        "max": 480,
        "step": 1,
        "default": 360,
    },
    {
        "name": "Credit_History",
        "label": "Past loans repaid on time",
        "kind": "choice",
        "options": {
            "1": "Yes",
            "0": "No",
        },
        "default": "1",
    },
    {
        "name": "Property_Area",
        "label": "Property area",
        "kind": "choice",
        "options": {
            "Rural": "Rural",
            "Semiurban": "Semiurban",
            "Urban": "Urban",
        },
        "default": "Urban",
    },
]

COLUMNS = [field["name"] for field in FIELDS]
CHOICES = [field["name"] for field in FIELDS if field["kind"] == "choice"]
NUMBERS = [field["name"] for field in FIELDS if field["kind"] == "number"]
