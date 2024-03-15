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
totalST = 0
totalQTC = 0

# Sample data structure to store generated data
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
    'ST': [],
    'QTc': []
}
prevR=0
prevRR=0
defRRavg = 0
pass_count = 0
iteration = 20
function_active = False
data_entry1= {}
W1=W2=W3=W4=W5=0
RRavg1=RRavg2=RRavg3=RRavg4=RRavg5=0
OW1=OW2=OW3=OW4=OW5=0
signal_value = {
    'P': [],
    'Q': [],
    'R': [],
    'S': [],
    'T': []
}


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
    new_signal = {}

    # Increase 'P' by 0.2 and store previous P values as P1 and P2
    new_signal['P1'] = [round(val, 2) for val in signal_value['P']]
    new_signal['P2'] = [round(val, 2) for val in signal_value['P']]

    # Store P2 value as P
    signal_value['P'] = new_signal['P2'][:]

    # Increase P2 by 0.2 two times and store as P3 and P4
    new_signal['P3'] = [round(val + 0.6, 2) for val in new_signal['P2']]
    #new_signal['P4'] = [round(val + 0.6, 2) for val in new_signal['P3']]

    # Update signal_value['P'] with the P4 values
    signal_value['P'] = [round(val + 0.2, 2) for val in new_signal['P3']]

    # Repeat the process for 'T'
    new_signal['T1'] = [round(val, 2) for val in signal_value['T']]
    new_signal['T2'] = [round(val, 2) for val in signal_value['T']]
    signal_value['T'] = new_signal['T2'][:]
    new_signal['T3'] = [round(val + 0.6, 2) for val in new_signal['T2']]
    #new_signal['T4'] = [round(val + 0.6, 2) for val in new_signal['T3']]
    signal_value['T'] = [round(val + 0.2, 2) for val in new_signal['T3']]


    # Copy the rest of the values to new_signal
    for key, value in signal_value.items():
        new_signal[key] = [round(v, 2) for v in value]

    sequence = ['P1', 'P2', 'P3','P', 'P3', 'P2', 'P1', 'Q',
                'R', 'S', 'T1', 'T2', 'T3', 'T','T3', 'T2', 'T1'] # Repeat sequence twice

    continuous_sequence = []
    for i in range(len(new_signal['P'])):
        for param in sequence:
            continuous_sequence.append(new_signal[param][i])

    x = list(range(len(continuous_sequence)))

    plt.figure(figsize=(8, 4))

    plt.plot(x, continuous_sequence, linestyle='-', color='red', zorder=2, linewidth=0.5)

    for i, param in enumerate(sequence):
        if param in ['P', 'Q', 'R', 'S', 'T']:  # Check if the parameter is in the desired list
            for j in range(len(new_signal[param])):
                value = new_signal[param][j]
                if value != 0:
                    plt.text(i + j * len(sequence), value, param, color='black', fontsize=7, ha='center', va='bottom')

    plt.title(f'ECG Heart Signal\n Patient ID: {patient_id}, Name: {patient_name}, Age: {patient_age}')
    plt.xlabel('Time(s)')
    plt.ylabel('Amplitude(mV)')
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
    sheet_name = "NewSheet"
    sheet_data = fetch_data_from_google_sheets(sheet_id, sheet_name)
    return render_template('newinterface.html', sheet_data=sheet_data)

def reset_data():
    global  signal_value,csv_data, function_active, pass_count,defRRavg, prevR,prevRR, totalP, totalQ, totalR, totalS, totalT, totalRR, totalPR, totalQRS, totalQT, totalQTC
    
    signal_value = {    
        'P': [],
        'Q': [],
        'R': [],
        'S': [],
        'T': []
        # Add other keys as needed
    }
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
    'ST': [],
    'QTc': []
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
    totalST = 0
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
    ecgmood = 4
    
    global data_entry1,W1,W2,W3,W4,W5,RRavg1,RRavg2,RRavg3,RRavg4,RRavg5, OW1, OW2, OW3, OW4, OW5, function_active, pass_count, defRRavg, prevR, prevRR, totalP, totalQ, totalR, totalS, totalT, totalRR, totalPR, totalQRS, totalQT, totalQTC
    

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
            #print ('AIN = ', ecg4)
        if ecgmood >= 1:
            ecg_Av = (int)((ecg1 + ecg2 + ecg3 + ecg4) / ecgmood)
            #print ('ecg_Av = ', ecg_Av)
            rowData = ecg_Av / 7
            p = int(rowData * 1.03)
            #print("Only P: ",p)
            q = int(rowData * 0.8)
            r = int(rowData * 2.0)
            s = int(rowData * 0.7)
            t = int(rowData * 1.0)
            rr = round(((prevR + r) / 300),2)
            pR = round(((r - p) / 300),2)
            qrs = round(abs(((s - q + 0.1) / 100)),2)
            qt = round((((t + rr * 0.13) - q + 5) / 50),2)
            st = round((t - s)/100)
            prevR=r
            prevRR=rr
            
            if pR != 0:
                qtc = round((qt / (100 * math.sqrt(pR)) * 100),2)
            else:
                qtc = 0
        else:
            ecg_Av = 0
        
        #-----------Logic-----------
        if ecg1!=0 and ecg2!=0 and ecg3!=0 and ecg4!=0:
        # if ec1==1 and ec2==1 and ec3==1 and ec4==1:
            if p !=0:
                print("Main logic working perfectly:")
                #---------Toal P,Q,R,S..............
                totalP = totalP+p
                totalQ = totalQ+q
                totalR = totalR+r
                totalS = totalS+s
                totalT = totalT+t
                totalRR = totalRR+rr
                totalPR = totalPR+pR
                totalQRS = totalQRS+qrs
                totalQT = totalQT + qt
                totalST = totalST + st
                totalQTC +=qtc
                print("Total: ",totalP, totalQ, totalR)
                
                #--------Store w value-----------
                if pass_count >=0 and pass_count <4:
                    W1 = W1 + rr
                    print("it work: ", W1)
                elif pass_count >=4 and pass_count <8:
                    W2 = W2 + rr
                elif pass_count >=8 and pass_count <12:
                    W3 = W3 + rr
                elif pass_count >=12 and pass_count <16:
                    W4 = W4 + rr
                elif pass_count >=16 and pass_count <20:
                    W5 = W5 + rr
                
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
                    'ST': st,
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
                    'ST': totalST,
                    'QTc': totalQTC,
                }
                
                patient_data = {
                    'Patient ID': patient_id,
                    'Name': patient_name,
                    'Age': patient_age,
                    'Gender': gender
                    }
                print("Data entry1:", sheet_data)
                
                #-----append data_entry value on the csv_data file----
                csv_data['P'].append(p)
                csv_data['Q'].append(q)
                csv_data['R'].append(r)
                csv_data['S'].append(s)
                csv_data['T'].append(t)
                csv_data['RR'].append(rr)
                csv_data['PR'].append(pR)
                csv_data['QRS'].append(qrs)
                csv_data['QT'].append(qt)
                csv_data['ST'].append(st)
                csv_data['QTc'].append(qtc)
                
                #------Store values in the signal_value dictionary for signal--------
                signal_value['P'].append(p)
                signal_value['Q'].append(q)
                signal_value['R'].append(r)
                signal_value['S'].append(s)
                signal_value['T'].append(t)

                previous = r
            #     print ("know")
                pass_count+=1
                time.sleep(1)
                
                
                if pass_count ==iteration:
                    print("Stoped")
                    print("W1 value: ", W1)
                    print("W2 value: ", W2)
                    print("W3 value: ", W3)
                    RRavg1 = round(W1/4, 2)
                    RRavg2 = round(W2/4, 2)
                    RRavg3 = round(W3/4, 2)
                    RRavg4 = round(W4/4, 2)
                    RRavg5 = round(W5/4, 2)
                    
                    #--- Define Overall Window (OW)---
                    OW1 = round((RRavg1 - defRRavg)/50, 2)
                    OW2 = round((RRavg2 - RRavg1)/50, 2)
                    OW3 = round((RRavg3 - RRavg2)/50, 2)
                    OW4 = round((RRavg4 - RRavg3)/50, 2)
                    OW5 = round((RRavg5 - RRavg4)/50, 2)
                    
                    function_active = True
                    pass_count=0
                    image_path = generate_ecg_signal(signal_value, patient_id, patient_name, patient_age)
                    print("Image path: ", image_path)
                    
                    # Authentication and authorization
                    scope = ["https://www.googleapis.com/auth/spreadsheets"]
                    credentials = ServiceAccountCredentials.from_json_keyfile_name("keys.json", scope)
                    gc = gspread.authorize(credentials)

                    # Spreadsheet information
                    sheet_id = "1tFyVri61di5JBs5icIPlG9pRSjcNDEm4XwNl6YrVBMU"
                    sheet_name = "NewSheet"

                    sheet_url = f"https://docs.google.com/spreadsheets/d/{sheet_id}/edit"
                    sheet = gc.open_by_url(sheet_url).worksheet(sheet_name)
                    
                    average_data = {key: value /iteration for key, value in sheet_data.items()}
                    combined_data = {**patient_data, **average_data,"W1":W1,"W2":W2,"W3":W3,"W4":W4,"W5":W5,"RRavg1":RRavg1,"RRavg2":RRavg2,"RRavg3":RRavg3,"RRavg4":RRavg4,"RRavg5":RRavg5,"OW1":OW1,"OW2":OW2,"OW3":OW3,"OW4":OW4,"OW5":OW5 }
                    print("Average data: ", average_data)

                    # Extract values from the dictionary and prepare for update
                    values = [combined_data[key] for key in ['Patient ID','Name','Age','Gender','P', 'Q', 'R', 'S', 'T', 'RR', 'PR', 'QRS', 'QT','ST', 'QTc','W1','W2','W3','W4','W5','RRavg1','RRavg2','RRavg3','RRavg4','RRavg5', 'OW1','OW2','OW3','OW4','OW5']]

                    # Append the values as a new row
                    sheet.append_row(values)
                    W1=W2=W3=W4=W5=0
                    RRavg1=RRavg2=RRavg3=RRavg4=RRavg5=0
                    OW1=OW2=OW3=OW4=OW5=0
                    #Store sheet data on the csv
                    
                    data_file_name = f"{patient_id}-{patient_name}.csv"
                    csv_file_path = os.path.join('static','data', data_file_name)
                    
                    with open(csv_file_path, 'w',newline='') as csvfile:
                        writer = csv.writer(csvfile)
                        writer.writerow(csv_data.keys())
                        rows =zip(*csv_data.values())
                        writer.writerows(rows)
                    reset_data()
                    
                    return jsonify(data_entry)
                
                print("Pass count: ", pass_count)
                return jsonify(data_entry)
            else:
                pass_count+=0
                function_active = False
        else:
            print("Main Logic Not Work")
            function_active = False
    return render_template("newinterface.html")

if __name__ == '__main__':
    app.run(debug=0)
