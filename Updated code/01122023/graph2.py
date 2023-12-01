
#-------------Single wave with specific color---------------
# import matplotlib.pyplot as plt

# # Provided data points
# data = {
#     'P': 80,
#     'Q': 58,
#     'R': 146,
#     'S': 51,
#     'T': 73
# }

# # Generating x and y values for the waveform
# x = ['P', 'Q', 'R', 'S', 'T']
# y = [data['P'], data['Q'], data['R'], data['S'], data['T']]

# # Defining colors for each point
# colors = ['orange', 'green', 'blue', 'purple', 'cyan']

# plt.figure(figsize=(8, 4))
# # Plotting each point with its respective color
# for i in range(len(x)):
#     plt.scatter(x[i], y[i], color=colors[i], label=f'{x[i]}')

#     # Adding text indicating the next point
#     if i < len(x) - 1:
#         plt.text(x[i], y[i], f"{x[i+1]}", fontsize=8, verticalalignment='bottom', horizontalalignment='right')

# plt.plot(x, y, linestyle='-', color='red')  # Connecting points with a line
# plt.title('ECG Waveform')
# plt.xlabel('Time')
# plt.ylabel('Amplitude')
# plt.legend()
# plt.grid(True)
# plt.show()



#---------graph with marker point------------
import matplotlib.pyplot as plt

# Provided data points
data = {
    'P_wave': [44, 47, 43,46, 47, 43],
    'Q_wave': [32, 34, 31,34, 34, 31],
    'R_wave': [80, 86, 78,82, 86, 78],
    'S_wave': [28, 30, 27,30, 30, 27],
    'T_wave': [40, 43, 39,42, 43, 39]
}

# Define the sequence of the waveform
sequence = ['P_wave', 'Q_wave', 'R_wave', 'S_wave', 'T_wave']

# Create a list to store the continuous sequence of points
continuous_sequence = []

for i in range(len(data['P_wave'])):
    for param in sequence:
        continuous_sequence.append(data[param][i])

# Generating x values for the waveform
x = list(range(len(continuous_sequence)))

plt.figure(figsize=(8, 4))

# Plotting the line connecting the points
plt.plot(x, continuous_sequence, linestyle='-', color='red', zorder=1)

# Plotting each point with its respective color and circle marker in front of the curve (if value != 0)
for i, point in enumerate(continuous_sequence):
    if point != 0:
        plt.scatter(x[i], point, color='blue', marker='o', zorder=2)

plt.title('Continuous ECG Waveform')
plt.xlabel('Time')
plt.ylabel('Amplitude')
plt.grid(True)
plt.show()




#---------------With specific maker color-------
# import matplotlib.pyplot as plt

# # Provided data points
# data = {
#     'P': [44, 47, 43],
#     'Q': [32, 34, 31],
#     'R': [80, 86, 78],
#     'S': [28, 30, 27],
#     'T': [40, 43, 39]
# }

# print("Type of: ", type(data))
# # Define the sequence of the waveform
# sequence = ['P', 'Q', 'R', 'S', 'T']

# # Create a list to store the continuous sequence of points
# continuous_sequence = []

# # Mapping colors to parameters
# color_map = {
#     'P': 'cyan',
#     'Q': 'orange',
#     'R': 'green',
#     'S': 'purple',
#     'T': 'blue'
# }

# for i in range(len(data['P'])):
#     for param in sequence:
#         continuous_sequence.append(data[param][i])

# # Generating x values for the waveform
# x = list(range(len(continuous_sequence)))

# plt.figure(figsize=(8, 4))

# # Plotting the line connecting the points
# plt.plot(x, continuous_sequence, linestyle='-', color='red', zorder=1)

# # Plotting each point with its respective color and circle marker in front of the curve
# for i, param in enumerate(sequence):
#     color = color_map[param]
#     for j in range(len(data[param])):
#         plt.scatter(i + j * len(sequence), data[param][j], color=color, marker='o', zorder=2)

# plt.title('ECG Heart Signal')
# plt.xlabel('Time')
# plt.ylabel('Amplitude')
# plt.grid(True)
# plt.show()


#-------------- Add the parameters name with the marker---------
import matplotlib.pyplot as plt

# Provided data points
data = {
    'P': [44, 47, 43],
    'Q': [32, 34, 31],
    'R': [80, 86, 78],
    'S': [28, 30, 27],
    'T': [40, 43, 39]
}

print("Type of: ", type(data))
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

for i in range(len(data['P'])):
    for param in sequence:
        continuous_sequence.append(data[param][i])

# Generating x values for the waveform
x = list(range(len(continuous_sequence)))

plt.figure(figsize=(8, 4))

# Plotting the line connecting the points
plt.plot(x, continuous_sequence, linestyle='-', color='red', zorder=1)

# Plotting each point with its respective color and circle marker in front of the curve
for i, param in enumerate(sequence):
    color = color_map[param]
    for j in range(len(data[param])):
        plt.scatter(i + j * len(sequence), data[param][j], color=color, marker='o', zorder=2)
        # Adding text to the markers
        plt.text(i + j * len(sequence), data[param][j], param, color='black', fontsize=10, ha='center', va='bottom')

plt.title('ECG Heart Signal')
plt.xlabel('Time')
plt.ylabel('Amplitude')
plt.grid(True)
plt.show()


#----------------Some perfection-------------
import matplotlib.pyplot as plt

# Provided data points
data = {
    'P': [44, 47, 43],
    'Q': [32, 34, 31],
    'R': [80, 86, 78],
    'S': [28, 30, 27],
    'T': [40, 43, 39]
}

print("Type of: ", type(data))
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

for i in range(len(data['P'])):
    for param in sequence:
        continuous_sequence.append(data[param][i])

# Generating x values for the waveform
x = list(range(len(continuous_sequence)))

plt.figure(figsize=(8, 4))

# Plotting the line connecting the points
plt.plot(x, continuous_sequence, linestyle='-', color='red', zorder=1)

# Plotting each point with its respective color and circle marker in front of the curve
for i, param in enumerate(sequence):
    color = color_map[param]
    for j in range(len(data[param])):
        plt.scatter(i + j * len(sequence), data[param][j], color=color, marker='o', zorder=2)
        # Adding text to the markers
        plt.text(i + j * len(sequence), data[param][j], param, color='black', fontsize=10, ha='center', va='bottom')

        # Adding vertical lines for 'Q' and 'S' points
        if param in ['Q', 'S']:
            plt.axvline(x=i + j * len(sequence), color='black', linestyle='-.', linewidth=1.5, alpha=0.5, zorder=2)

plt.title('ECG Heart Signal')
plt.xlabel('Time')
plt.ylabel('Amplitude')
plt.grid(True)
plt.show()

#----------For the zero value not add marker point--------
import matplotlib.pyplot as plt

# Provided signal_value points
signal_value = {
    'P': [44, 47, 43,50,46],
    'Q': [32, 34, 31,35,33],
    'R': [80, 86, 78,90,84],
    'S': [28, 30, 27,34,32],
    'T': [40, 43, 39,46,43]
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
            plt.scatter(i + j * len(sequence), value, color=color, marker='o', zorder=2)
            # Adding text to the markers
            plt.text(i + j * len(sequence), value, param, color='black', fontsize=10, ha='center', va='bottom')

plt.title('ECG Heart Signal')
plt.xlabel('Time')
plt.ylabel('Amplitude')
plt.grid(True)
plt.show()
