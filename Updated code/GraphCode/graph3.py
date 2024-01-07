import matplotlib.pyplot as plt

signal_value = {
    'P': [49, 49, 49, 49],
    'Q': [38, 38, 38, 38],
    'R': [96, 96, 96, 96],
    'S': [33, 33, 33, 33],
    'T': [48, 48, 48, 48]

}

new_signal = {}

# Increase 'P' by 0.2 and store previous P values as P1 and P2
new_signal['P1'] = [round(val, 2) for val in signal_value['P']]
new_signal['P2'] = [round(val, 2) for val in signal_value['P']]

# Store P2 value as P
signal_value['P'] = new_signal['P2'][:]

# Increase P2 by 0.2 two times and store as P3 and P4
new_signal['P3'] = [round(val + 0.6, 2) for val in new_signal['P2']]
# new_signal['P4'] = [round(val + 0.6, 2) for val in new_signal['P3']]

# Update signal_value['P'] with the P4 values
signal_value['P'] = [round(val + 0.2, 2) for val in new_signal['P3']]

# Repeat the process for 'T'
new_signal['T1'] = [round(val, 2) for val in signal_value['T']]
new_signal['T2'] = [round(val, 2) for val in signal_value['T']]
signal_value['T'] = new_signal['T2'][:]
new_signal['T3'] = [round(val + 0.6, 2) for val in new_signal['T2']]
# new_signal['T4'] = [round(val + 0.6, 2) for val in new_signal['T3']]
signal_value['T'] = [round(val + 0.2, 2) for val in new_signal['T3']]


# Copy the rest of the values to new_signal
for key, value in signal_value.items():
    new_signal[key] = [round(v, 2) for v in value]

sequence = ['P1', 'P2', 'P3', 'P',  'P3', 'P2', 'P1', 'Q',
            'R', 'S', 'T1', 'T2', 'T3', 'T','T3', 'T2', 'T1'] # Repeat sequence twice

continuous_sequence = []
for i in range(len(new_signal['P'])):
    for param in sequence:
        continuous_sequence.append(new_signal[param][i])

x = list(range(len(continuous_sequence)))

required_width_pixels = 20
dpi = plt.rcParams['figure.dpi']
required_width_inches = required_width_pixels / dpi

# Adjust the x-axis to show one square for each unit increment
plt.figure(figsize=(required_width_inches, 4))

plt.plot(x, continuous_sequence, linestyle='-', color='red', zorder=2, linewidth=0.8)

for i, param in enumerate(sequence):
    if param in ['P', 'Q', 'R', 'S', 'T']:  # Check if the parameter is in the desired list
        for j in range(len(new_signal[param])):
            value = new_signal[param][j]
            if value != 0:
                plt.text(i + j * len(sequence), value, param, color='black', fontsize=10, ha='center', va='bottom')

# Show grid lines
plt.grid(True)
plt.box(False)
# plt.xlabel('Time')
# plt.ylabel('Amplitude')
# plt.axis('off')
# Hide ticks on both axes
plt.tick_params(axis='both', which='both', bottom=False, left=False)

# Set x-axis ticks for one square per unit increment
plt.xticks(range(0, len(continuous_sequence) + len(sequence), len(sequence)), range(len(continuous_sequence) // len(sequence) + 1))

plt.show()