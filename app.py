from flask import Flask, render_template, request, jsonify
import random

app = Flask(__name__)

# Sample data structure to store generated data
generated_data = []

@app.route('/')
def index():
    return render_template('interface.html')

@app.route('/start', methods=['POST'])
def start_data_generation():
    # Generate random data
    data_entry = {
        'P': random.randint(1, 100),
        'Q': random.randint(1, 100),
        'R': random.randint(1, 100),
        'S': random.randint(1, 100),
        'T': random.randint(1, 100),
        'PR': random.randint(1, 100),
        'QRS': random.randint(1, 100),
        'RR': random.randint(1, 100),
        'QT': random.randint(1, 100),
        'QTc': random.randint(1, 100),
    }

    # Append the data entry to the generated_data list
    generated_data.append(data_entry)

    # Limit the data entries to a maximum of 10
    if len(generated_data) > 10:
        generated_data.pop(0)  # Remove the oldest entry if there are more than 10

    return jsonify(data_entry)

if __name__ == '__main__':
    app.run(debug=True)
