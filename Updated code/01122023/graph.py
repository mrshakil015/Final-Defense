import matplotlib.pyplot as plt

# Provided signal_value points
signal_value = {
    'P': [44, 47, 0,43,50,46],
    'Q': [32, 34, 0,31,35,33],
    'R': [80, 86, 0,78,90,84],
    'S': [28, 30, 0,27,34,32],
    'T': [40, 43, 0,39,46,43]
}

# Define the sequence of the waveform
sequence = ['P', 'Q', 'R', 'S', 'T']

# Create a list to store the continuous sequence of points
continuous_sequence = []

# Mapping colors to parameters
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
plt.plot(x, continuous_sequence, linestyle='-', color='red', zorder=1)

# Plotting each point with its respective color and circle marker in front of the curve (if value != 0)
for i, param in enumerate(sequence):
    color = color_map[param]
    for j in range(len(signal_value[param])):
        value = signal_value[param][j]
        if value != 0:
            # plt.scatter(i + j * len(sequence), value, color=color, marker='o', zorder=2)
            # Adding text to the markers
            plt.text(i + j * len(sequence), value, param, color='black', fontsize=10, ha='center', va='bottom',zorder=2)

plt.title('ECG Heart Signal')
plt.xlabel('Time')
plt.ylabel('Amplitude')
plt.grid(True)
plt.show()
