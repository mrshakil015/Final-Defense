from flask import Flask, render_template, request, jsonify
import random

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('interface.html')

def get_random_data():
    # Generate random data here (modify as per your requirements)
    return {
        "P": round(random.uniform(0, 1), 2),
        "Q": round(random.uniform(0, 1), 2),
        "R": round(random.uniform(0, 1), 2),
        "S": round(random.uniform(0, 1), 2),
        "T": round(random.uniform(0, 1), 2),
        "PR": round(random.uniform(0, 1), 2),
        "QRS": round(random.uniform(0, 1), 2),
        "RR": round(random.uniform(0, 1), 2),
        "QT": round(random.uniform(0, 1), 2),
        "QTc": round(random.uniform(0, 1), 2),
    }

@app.route('/submit', methods=['POST'])
def submit():
    if request.method == 'POST':
        # Extract form data
        patient_id = request.form.get('patientid')
        patient_name = request.form.get('patientname')
        patient_age = request.form.get('patientage')
        gender = request.form.get('gender')

        # Process the data and return a response
        response_data = {
            "patientId": patient_id,
            "patientName": patient_name,
            "patientAge": patient_age,
            "gender": gender,
            "data": get_random_data(),
        }

        return jsonify(response_data)

if __name__ == '__main__':
    app.run(debug=True)
