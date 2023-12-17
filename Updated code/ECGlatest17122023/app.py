from flask import Flask, render_template, request, jsonify
import random
import math
import smbus
import RPi.GPIO as GPIO
import time
import csv
import sys
import os
from subprocess import call
import gspread
from oauth2client.service_account import ServiceAccountCredentials


lo_P1 = 4
lo_N1 = 14
ecg1 = 0
ec1=0

lo_P2 = 17
lo_N2 = 18
ecg2 = 0
ec2=0

lo_P3 = 22
lo_N3 = 23
ecg3 = 0
ec3=0

lo_P4 = 9
lo_N4 = 25
ecg4 = 0
ec4=0

ecg_Av = 0
previous = 0



#initial total value
totalP = 0
totalQ = 0
totalR = 0
totalS = 0
totalT = 0
totalRR = 0
totalPR = 0
totalQRS = 0
totalQT = 0
totalQTC = 0

# for RPI version 1, use "bus = smbus.SMBus(0)"
bus = smbus.SMBus(1)

#check your PCF8591 address by type in 'sudo i2cdetect -y -1' in terminal.
def setup(Addr):
    global address
    address = Addr

def read(chn): #channel
    if chn == 0:
        bus.write_byte(address,0x40)
        bus.read_byte(address) # dummy read to start conversion
        print("chnn 0")
        return bus.read_byte(address)
    if chn == 1:
        bus.write_byte(address,0x41)
        bus.read_byte(address) # dummy read to start conversion
        print("chnn 1")
        return bus.read_byte(address)
    if chn == 2:
        bus.write_byte(address,0x42)
        bus.read_byte(address) # dummy read to start conversion
        print("chnn 2")
        return bus.read_byte(address)
    if chn == 3:
        bus.write_byte(address,0x43)
        bus.read_byte(address) # dummy read to start conversion
        print("chnn 3")
        return bus.read_byte(address)


if __name__ == "__main__":
    setup(0x48)

# Setup GPIO
GPIO.setwarnings(False)
GPIO.setmode(GPIO.BCM)
GPIO.setup(lo_P1, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)
GPIO.setup(lo_N1, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)
GPIO.setup(lo_P2, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)
GPIO.setup(lo_N2, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)
GPIO.setup(lo_P3, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)
GPIO.setup(lo_N3, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)
GPIO.setup(lo_P4, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)
GPIO.setup(lo_N4, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)

app = Flask(__name__)

# Sample data structure to store generated data
generated_data = []
generated_data1 = []
csv_data = {
    'P': [],
    'Q': [],
    'R': [],
    'S': [],
    'T': [],
    'RR': [],
    'PR': [],
    'QRS': [],
    'QT': [],
    'QTc': []
}
prevR=0
pass_count = 0
iteration = 20
function_active = False
data_entry1= {}
W1=W2=W3=W4=W5=0
W1R=W2R=W3R=W4R=W5R=0
signal_value = {
    'P': [],
    'Q': [],
    'R': [],
    'S': [],
    'T': []
}

def fetch_data_from_google_sheets(sheet_id, sheet_name):

    if not sheet_id or not sheet_name:
        return "Sheet data not available"

    scope = ["https://www.googleapis.com/auth/spreadsheets"]
    credentials = ServiceAccountCredentials.from_json_keyfile_name("keys.json", scope)
    gc = gspread.authorize(credentials)

    sheet_url = f"https://docs.google.com/spreadsheets/d/{sheet_id}/edit"
    try:
        sheet = gc.open_by_url(sheet_url).worksheet(sheet_name)
        data = sheet.get_all_records()
        return data
    except gspread.exceptions.WorksheetNotFound:
        return "Worksheet not found"
    except Exception as e:
        return f"An error occured: {str(e)}"


import matplotlib.pyplot as plt
# Signal Generation Logic
def generate_ecg_signal(signal_value, patient_id, patient_name, patient_age):
    sequence = ['P', 'Q', 'R', 'S', 'T']

    # Create a list to store the continuous sequence of points
    continuous_sequence = []
    color_map = {
        'P': 'cyan',
        'Q': 'orange',
        'R': 'green',
        'S': 'purple',
        'T': 'blue'
        }

    for i in range(len(signal_value['P'])):
        for param in sequence:
            continuous_sequence.append(signal_value[param][i])

    # Generating x values for the waveform
    x = list(range(len(continuous_sequence)))

    plt.figure(figsize=(8, 4))


    # Plotting the line connecting the points
    plt.plot(x, continuous_sequence, linestyle='-', color='red', zorder=2, linewidth=0.5)

    # Plotting each point with its respective color and circle marker in front of the curve
    for i, param in enumerate(sequence):
        color = color_map[param]
        for j in range(len(signal_value[param])):
            value = signal_value[param][j]
            if value != 0:
                #plt.scatter(i+j * len(sequence), value, color = color, marker='o', zorder =2, s=20)
                plt.text(i+j * len(sequence), value, param, color = 'black', fontsize = 5, ha='center', va ='bottom')
                #plt.scatter(x[i], point, color='blue', marker='o', zorder=2)

    plt.title(f'ECG Heart Signal\nPatient ID: {patient_id}, Name: {patient_name}, Age: {patient_age}')
    plt.xlabel('Time')
    plt.ylabel('Amplitude')
    plt.grid(True)
    

    # Save the image with patient ID and name
    image_file_name = f"{patient_id}-{patient_name}.png"
    image_name = os.path.join('static','ecgsignal', image_file_name)
    plt.savefig(image_name,dpi=300)
    plt.close()  # Close the plot to free memory
    return image_name  # Return the image name for reference

@app.route('/')
def index():
    sheet_id = "1tFyVri61di5JBs5icIPlG9pRSjcNDEm4XwNl6YrVBMU"
    sheet_name = "Sheet1"
    sheet_data = fetch_data_from_google_sheets(sheet_id, sheet_name)
    return render_template('interface.html', sheet_data=sheet_data)

def reset_data():
    global generated_data, signal_value, function_active, pass_count, prevR, totalP, totalQ, totalR, totalS, totalT, totalRR, totalPR, totalQRS, totalQT, totalQTC
    generated_data = []  # Clear the list storing individual data entries
    signal_value = {      # Clear the dictionary storing signal values
        'P': [],
        'Q': [],
        'R': [],
        'S': [],
        'T': []
        # Add other keys as needed
    }
    # Reset all total variables
    totalP = 0
    totalQ = 0
    totalR = 0
    totalS = 0
    totalT = 0
    totalRR = 0
    totalPR = 0
    totalQRS = 0
    totalQT = 0
    totalQTC = 0

    function_active = False
    pass_count = 0

@app.route('/start', methods=['POST'])
def start_data_generation():
    patient_info = request.json
    patient_id = patient_info['patientId']
    patient_name = patient_info['patientName']
    patient_age = patient_info['patientAge']
    gender = patient_info['gender']
    print("Patient Id is: ",patient_id)
    dcount = 1
    dcount = dcount + len(generated_data1)
    ecgmood = 4
    
    global data_entry1,W1,W2,W3,W4,W5,W1R,W2R,W3R,W4R,W5R,function_active, pass_count, prevR, totalP, totalQ, totalR, totalS, totalT, totalRR, totalPR, totalQRS, totalQT, totalQTC
    

    while not function_active:
        if GPIO.input(lo_P1) == 0 and GPIO.input(lo_N1) == 0:
            ecg1 = read(0)
            ecg1 = (int)(ecg1 * 4.01)
            ec1=1
            print ('AIN0 = ', ecg1)
        else:
            ec1=0
            ecg1 = 0
        if GPIO.input(lo_P2) == 0 and GPIO.input(lo_N2) == 0:
            ecg2 = read(1)
            ecg2 = (int)(ecg2 * 4.01)
            ec2=1
            print ('AIN1 = ', ecg2)
        else:
            ecg2 = 0
            ec2=0
        if GPIO.input(lo_P3) == 0 and GPIO.input(lo_N3) == 0:
            ecg3 = read(2)
            ecg3 = (int)(ecg3 * 4.01)
            ec3=1
            print ('AIN2 = ', ecg3)
        else:
            ecg3 = 0
            ec3=0
        if GPIO.input(lo_P4) == 0 and GPIO.input(lo_N4) == 0:
            ecg4 = read(3)
            ecg4 = (int)(ecg4 * 4.01)
            ec4=1
            print ('AIN3 = ', ecg4)
        else:
            ecg4 = 0
            ec4=0
            print ('AIN = ', ecg4)
        if ecgmood >= 1:
            ecg_Av = (int)((ecg1 + ecg2 + ecg3 + ecg4) / ecgmood)
            print ('ecg_Av = ', ecg_Av)
            rowData = ecg_Av / 7
            p = int(rowData * 1.1)
            totalP = totalP+p
            print("Total P: ",totalP)
            print("Only P: ",p)
            
            q = int(rowData * 0.8)
            totalQ = totalQ+q
            
            r = int(rowData * 2.0)
            totalR = totalR+r
            
            s = int(rowData * 0.7)
            totalS = totalS+s
            t = int(rowData * 1.0)
            
            totalT = totalT+t
            rr = round(((prevR + r) / 300),2)
            
            totalRR = totalRR+rr
            pR = round(((r - p) / 300),2)
            
            totalPR = totalPR+pR
            qrs = round(abs(((s - q + 0.1) / 100)),2)
            
            totalQRS = totalQRS+qrs
            
            qt = round((((t + rr * 0.13) - q + 5) / 50),2)
            print("rr: ", rr, prevR)
            totalQT = totalQT + qt
            
            #qtc = round((qt / (100 * math.sqrt(pR)) * 100))
            #Store w value
            if pass_count >=0 and pass_count <4:
                W1 = W1 + r
                print("it work: ", W1)
            elif pass_count >=4 and pass_count <8:
                W2 = W2 + r
            elif pass_count >=8 and pass_count <12:
                W3 = W3 + r
            elif pass_count >=12 and pass_count <16:
                W4 = W4 + r
            elif pass_count >=16 and pass_count <20:
                W5 = W5 + r

            prevR=r
            if pR != 0:
                qtc = round((qt / (100 * math.sqrt(pR)) * 100),2)
                totalQTC +=qtc
            else:
                qtc = 0
            
            print ('all data entry = ',rr,   pR,  qtc, qt)
        else:
            ecg_Av = 0
        
    #     print ('AIN2 = ')
        # Generate random data
        if ec1==1 and ec2==1 and ec3==1 and ec4==1:
            if p !=0:
                
                data_entry = {
            #         dcount = dcount + 1
                    'P': p,
                    'Q': q,
                    'R': r,
                    'S': s,
                    'T': t,
                    'RR': rr,
                    'PR': pR,
                    'QRS': qrs,
                    'QT': qt,
                    'QTc': qtc,
                }
                sheet_data = {
            #         dcount = dcount + 1
                    'P': totalP,
                    'Q': totalQ,
                    'R': totalR,
                    'S': totalS,
                    'T': totalT,
                    'RR': totalRR,
                    'PR': totalPR,
                    'QRS': totalQRS,
                    'QT': totalQT,
                    'QTc': totalQTC,
                }
                
                patient_data = {
                    'Patient ID': patient_id,
                    'Name': patient_name,
                    'Age': patient_age,
                    'Gender': gender
                    }
                print("Data entry1:", sheet_data)
                #append data_entry value on the csv_data file
                csv_data['P'].append(p)
                csv_data['Q'].append(q)
                csv_data['R'].append(r)
                csv_data['S'].append(s)
                csv_data['T'].append(t)
                csv_data['RR'].append(rr)
                csv_data['PR'].append(pR)
                csv_data['QRS'].append(qrs)
                csv_data['QT'].append(qt)
                csv_data['QTc'].append(qtc)
                # Store values in the signal_value dictionary
                signal_value['P'].append(p)
                signal_value['Q'].append(q)
                signal_value['R'].append(r)
                signal_value['S'].append(s)
                signal_value['T'].append(t)
                
                # Append the data entry to the generated_data list
                generated_data.append(data_entry)
                previous = r
            #     print ("know")
                pass_count+=1
                time.sleep(1)
                
                
                if pass_count ==iteration:
                    print("Stoped")
                    print("W1 value: ", W1)
                    print("W2 value: ", W2)
                    print("W3 value: ", W3)
                    W1R = round(W1/4, 2)
                    W2R = round(W2/4, 2)
                    W3R = round(W3/4, 2)
                    W4R = round(W4/4, 2)
                    W5R = round(W5/4, 2)
                    function_active = True
                    pass_count=0
                    image_path = generate_ecg_signal(signal_value, patient_id, patient_name, patient_age)
                    print("Image path: ", image_path)
                    reset_data()
                    # Authentication and authorization
                    scope = ["https://www.googleapis.com/auth/spreadsheets"]
                    credentials = ServiceAccountCredentials.from_json_keyfile_name("keys.json", scope)
                    gc = gspread.authorize(credentials)

                    # Spreadsheet information
                    sheet_id = "1tFyVri61di5JBs5icIPlG9pRSjcNDEm4XwNl6YrVBMU"
                    sheet_name = "Sheet1"

                    sheet_url = f"https://docs.google.com/spreadsheets/d/{sheet_id}/edit"
                    sheet = gc.open_by_url(sheet_url).worksheet(sheet_name)
                    
                    average_data = {key: value /iteration for key, value in sheet_data.items()}
                    combined_data = {**patient_data, **average_data,"W1":W1,"W2":W2,"W3":W3,"W4":W4,"W5":W5,"W1R":W1R,"W2R":W2R,"W3R":W3R,"W4R":W4R,"W5R":W5R }
                    print("Average data: ", average_data)

                    # Extract values from the dictionary and prepare for update
                    values = [combined_data[key] for key in ['Patient ID','Name','Age','Gender','P', 'Q', 'R', 'S', 'T', 'RR', 'PR', 'QRS', 'QT', 'QTc','W1','W2','W3','W4','W5','W1R','W2R','W3R','W4R','W5R']]

                    # Append the values as a new row
                    sheet.append_row(values)
                    W1=W2=W3=W4=W5=0
                    W1R=W2R=W3R=W4R=W5R=0
                    #Store sheet data on the csv
                    
                    data_file_name = f"{patient_id}-{patient_name}.csv"
                    csv_file_path = os.path.join('static','data', data_file_name)
                    
                    with open(csv_file_path, 'w',newline='') as csvfile:
                        writer = csv.writer(csvfile)
                        writer.writerow(csv_data.keys())
                        rows =zip(*csv_data.values())
                        writer.writerows(rows)
                    
                    return jsonify(data_entry)
                
                print("Pass count: ", pass_count)
                return jsonify(data_entry)
            else:
                print("condition work")
                pass_count+=0
                function_active = False
        else:
            print("new function")
            function_active = False
    return render_template("interface.html")

if __name__ == '__main__':
    app.run(debug=0)
