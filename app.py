# app.py
from flask import Flask, render_template

app = Flask(__name__)

# Sample accounting data
transactions = [
    {
        "date": "2026-05-01",
        "description": "Website Design Payment",
        "category": "Income",
        "amount": 2500
    },
    {
        "date": "2026-05-02",
        "description": "Office Supplies",
        "category": "Expense",
        "amount": -120
    },
    {
        "date": "2026-05-03",
        "description": "Rent",
        "category": "Expense",
        "amount": -950
    },
    {
        "date": "2026-05-04",
        "description": "Consulting Invoice",
        "category": "Income",
        "amount": 1800
    }
]

@app.route("/")
def home():
    pass

@app.route("/income")
def income():
    pass

@app.route("/expenses")
def expenses():
    pass

if __name__ == "__main__":
    app.run(debug=True)