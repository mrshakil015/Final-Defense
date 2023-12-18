import matplotlib.pyplot as plt

patient_id = 2001
patient_name = 'Md Shakil'
patient_age = 24

signal_value = {'P': [75, 75, 75, 75, 70, 75, 75, 75, 75, 74, 75, 75, 75, 75, 75, 75, 75, 74, 75, 75], 'Q': [57, 57, 57, 57, 54, 57, 57, 57, 57, 56, 57, 57, 57, 57, 57, 57, 57, 57, 57, 57], 'R': [143, 143, 144, 143, 135, 144, 142, 144, 143, 141, 143, 144, 144, 144, 144, 143, 143, 142, 143, 143], 'S': [50, 50, 50, 50, 47, 50, 50, 50, 50, 49, 50, 50, 50, 50, 50, 50, 50, 49, 50, 50], 'T': [71, 71, 72, 71, 67, 72, 71, 72, 71, 70, 71, 72, 72, 72, 72, 71, 71, 71, 71, 71]}

new_signal = {}

# Increase 'P' by 0.2 and store previous P values as P1 and P2
new_signal['P1'] = [round(val, 2) for val in signal_value['P']]
new_signal['P2'] = [round(val, 2) for val in signal_value['P']]

# Store P2 value as P
signal_value['P'] = new_signal['P2'][:]

# Increase P2 by 0.2 two times and store as P3 and P4
new_signal['P3'] = [round(val + 0.6, 2) for val in new_signal['P2']]
new_signal['P4'] = [round(val + 0.6, 2) for val in new_signal['P3']]

# Update signal_value['P'] with the P4 values
signal_value['P'] = [round(val + 0.2, 2) for val in new_signal['P4']]

# Repeat the process for 'T'
new_signal['T1'] = [round(val, 2) for val in signal_value['T']]
new_signal['T2'] = [round(val, 2) for val in signal_value['T']]
signal_value['T'] = new_signal['T2'][:]
new_signal['T3'] = [round(val + 0.6, 2) for val in new_signal['T2']]
new_signal['T4'] = [round(val + 0.6, 2) for val in new_signal['T3']]
signal_value['T'] = [round(val + 0.2, 2) for val in new_signal['T4']]


# Copy the rest of the values to new_signal
for key, value in signal_value.items():
    new_signal[key] = [round(v, 2) for v in value]

sequence = ['P1', 'P2', 'P3', 'P4','P', 'P4', 'P3', 'P2', 'P1', 'Q',
            'R', 'S', 'T1', 'T2', 'T3', 'T4', 'T', 'T4' ,'T3', 'T2', 'T1'] # Repeat sequence twice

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
plt.xlabel('Time')
plt.ylabel('Amplitude')
plt.grid(True)
plt.show()



