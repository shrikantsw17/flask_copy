from flask import Flask, render_template, request
from tax_logic import calculate_tax  # if you separate logic


app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        income = float(request.form['income'])
        deductions = float(request.form['deductions'])
        tax = calculate_tax(income, deductions)
        return render_template('result.html', tax=tax)
    return render_template('index.html')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port='5000',debug=True)