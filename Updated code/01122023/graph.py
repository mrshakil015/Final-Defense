import matplotlib.pyplot as plt

# Provided signal_value points
signal_value = {
    'P': [44, 47, 43,0],
    'Q': [32, 34, 31,0],
    'R': [80, 86, 78,0],
    'S': [28, 30, 27,0],
    'T': [40, 43, 39,0]
}

print("Type of: ", type(signal_value))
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

# Plotting each point with its respective color and circle marker in front of the curve
for i, param in enumerate(sequence):
    color = color_map[param]
    for j in range(len(signal_value[param])):
        plt.scatter(i + j * len(sequence), signal_value[param][j], color=color, marker='o', zorder=2)
        # Adding text to the markers
        plt.text(i + j * len(sequence), signal_value[param][j], param, color='black', fontsize=10, ha='center', va='bottom')

plt.title('ECG Heart Signal')
plt.xlabel('Time')
plt.ylabel('Amplitude')
plt.grid(True)
plt.show()
