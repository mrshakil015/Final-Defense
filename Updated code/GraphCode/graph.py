# import matplotlib.pyplot as plt

# # Provided signal_value points
# signal_value = {
#     'P': [44, 47,43,50,46],
#     'Q': [32, 34,31,35,33],
#     'R': [80, 86,78,90,84],
#     'S': [28, 30,27,34,32],
#     'T': [40, 43,39,46,43]
# }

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

# for i in range(len(signal_value['P'])):
#     for param in sequence:
#         continuous_sequence.append(signal_value[param][i])

# # Generating x values for the waveform
# x = list(range(len(continuous_sequence)))

# plt.figure(figsize=(8, 4))

# # Plotting the line connecting the points
# plt.plot(x, continuous_sequence, linestyle='-', color='red', zorder=1)

# # Plotting each point with its respective color and circle marker in front of the curve (if value != 0)
# for i, param in enumerate(sequence):
#     color = color_map[param]
#     for j in range(len(signal_value[param])):
#         value = signal_value[param][j]
#         if value != 0:
#             # plt.scatter(i + j * len(sequence), value, color=color, marker='o', zorder=2)
#             # Adding text to the markers
#             plt.text(i + j * len(sequence), value, param, color='black', fontsize=10, ha='center', va='bottom',zorder=2)

# plt.title('ECG Heart Signal')
# plt.xlabel('Time')
# plt.ylabel('Amplitude')
# plt.grid(True)

# import matplotlib.pyplot as plt
# # Signal Generation Logic
# signal_value = {
#     'P': [44, 47,43,50,46],
#     'Q': [32, 34,31,35,33],
#     'R': [80, 86,78,90,84],
#     'S': [28, 30,27,34,32],
#     'T': [40, 43,39,46,43]
# }

# sequence = ['P', 'Q', 'R', 'S', 'T']

# # Create a list to store the continuous sequence of points
# continuous_sequence = []
# for i in range(len(signal_value['P'])):
#     for param in sequence:
#         continuous_sequence.append(signal_value[param][i])

# # Generating x values for the waveform
# x = list(range(len(continuous_sequence)))

# plt.figure(figsize=(8, 4))

# # Plotting the line connecting the points
# plt.plot(x, continuous_sequence, linestyle='-', color='red', zorder=2, linewidth=0.5)

# # Plotting each point with its respective color and circle marker in front of the curve
# for i, param in enumerate(sequence):
#     for j in range(len(signal_value[param])):
#         value = signal_value[param][j]
#         if value != 0:
#             #plt.scatter(i+j * len(sequence), value, color = color, marker='o', zorder =2, s=20)
#             plt.text(i+j * len(sequence), value, param, color = 'black', fontsize = 5, ha='center', va ='bottom')
#             #plt.scatter(x[i], point, color='blue', marker='o', zorder=2)
# plt.xlabel('Time')
# plt.ylabel('Amplitude')
# plt.grid(True)
# plt.show()



# import matplotlib.pyplot as plt

# signal_value = {
#     # 'P': [44, 47, 43, 50, 46],
#     # 'P1': [44, 47, 43, 50, 46],
#     # 'P2': [44.5, 47.5, 43.5, 50.5, 46.5],
#     # 'P3': [45, 48, 44, 51, 47],
#     # 'P4': [45.5, 48.5, 44.5, 51.5, 47.5],
#     # 'Q': [32, 34, 31, 35, 33],
#     # 'R': [80, 86, 78, 90, 84],
#     # 'S': [28, 30, 27, 34, 32],
#     # 'T': [40, 43, 39, 46, 43]
#     'P1': [44, 47,43,50,46],
#     'P2': [44, 47,43,50,46],
#     'P3': [44.5, 47.5,43.5,50.5,46.5],
#     'P4': [45, 48,44,51,47],
#     'P': [45.5, 48.5,44.5,51.5,47.5],
#     'Q': [32, 34,31,35,33],
#     'R': [80, 86,78,90,84],
#     'S': [28, 30,27,34,32],
#     'T': [40, 43,39,46,43]
# }

# # sequence = ['P','Q', 'R', 'S', 'T', 'P1','P2','P3','P4','P3','P2','P1']  # Include 'P1' and 'P2' in the sequence
# sequence = ['P','P4','P3','Q', 'R', 'S', 'T','P1','P2','P3','P4','P']

# continuous_sequence = []
# for i in range(len(signal_value['P'])):
#     for param in sequence:
#         continuous_sequence.append(signal_value[param][i])

# x = list(range(len(continuous_sequence)))

# plt.figure(figsize=(8, 4))

# plt.plot(x, continuous_sequence, linestyle='-', color='red', zorder=2, linewidth=0.5)

# for i, param in enumerate(sequence):
#     for j in range(len(signal_value[param])):
#         value = signal_value[param][j]
#         if value != 0:
#             plt.text(i + j * len(sequence), value, param, color='black', fontsize=5, ha='center', va='bottom')

# plt.xlabel('Time')
# plt.ylabel('Amplitude')
# plt.grid(True)
# plt.show()



# import matplotlib.pyplot as plt

# signal_value = {
#     'P1': [44, 47,43,50,46],
#     'P2': [44, 47,43,50,46],
#     'P3': [44.5, 47.5,43.5,50.5,46.5],
#     'P4': [45, 48,44,51,47],
#     'P': [45.5, 48.5,44.5,51.5,47.5],
#     'Q': [32, 34,31,35,33],
#     'R': [80, 86,78,90,84],
#     'S': [28, 30,27,34,32],
#     'T': [40, 43,39,46,43]
# }

# sequence = ['P','Q', 'R', 'S', 'T', 'P1','P2','P3','P4','P3','P2','P1']  # Include 'P1' and 'P2' in the sequence

# continuous_sequence = []
# for i in range(len(signal_value['P'])):
#     for param in sequence:
#         continuous_sequence.append(signal_value[param][i])

# x = list(range(len(continuous_sequence)))

# plt.figure(figsize=(8, 4))

# plt.plot(x, continuous_sequence, linestyle='-', color='red', zorder=2, linewidth=0.5)

# for i, param in enumerate(sequence):
#     for j in range(len(signal_value[param])):
#         value = signal_value[param][j]
#         if value != 0:
#             plt.text(i + j * len(sequence), value, param, color='black', fontsize=5, ha='center', va='bottom')

# plt.xlabel('Time')
# plt.ylabel('Amplitude')
# plt.grid(True)
# plt.show()
import matplotlib.pyplot as plt

signal_value ={
    'P1': [75, 75, 75, 75, 70, 75, 75, 75, 75, 74, 75, 75, 75, 75, 75, 75, 75, 74, 75, 75], 
    'P2': [75, 75, 75, 75, 70, 75, 75, 75, 75, 74, 75, 75, 75, 75, 75, 75, 75, 74, 75, 75], 
    'P3': [75.6, 75.6, 75.6, 75.6, 70.6, 75.6, 75.6, 75.6, 75.6, 74.6, 75.6, 75.6, 75.6, 75.6, 75.6, 75.6, 75.6, 74.6, 75.6, 75.6], 
    'P4': [76.2, 76.2, 76.2, 76.2, 71.2, 76.2, 76.2, 76.2, 76.2, 75.2, 76.2, 76.2, 76.2, 76.2, 76.2, 76.2, 76.2, 75.2, 76.2, 76.2], 
    'T1': [71, 71, 72, 71, 67, 72, 71, 72, 71, 70, 71, 72, 72, 72, 72, 71, 71, 71, 71, 71], 
    'T2': [71, 71, 72, 71, 67, 72, 71, 72, 71, 70, 71, 72, 72, 72, 72, 71, 71, 71, 71, 71], 
    'T3': [71.6, 71.6, 72.6, 71.6, 67.6, 72.6, 71.6, 72.6, 71.6, 70.6, 71.6, 72.6, 72.6, 72.6, 72.6, 71.6, 71.6, 71.6, 71.6, 71.6], 
    'T4': [72.2, 72.2, 73.2, 72.2, 68.2, 73.2, 72.2, 73.2, 72.2, 71.2, 72.2, 73.2, 73.2, 73.2, 73.2, 72.2, 72.2, 72.2, 72.2, 72.2], 
    'P': [76.2, 76.2, 76.2, 76.2, 71.2, 76.2, 76.2, 76.2, 76.2, 75.2, 76.2, 76.2, 76.2, 76.2, 76.2, 76.2, 76.2, 75.2, 76.2, 76.2], 
    'Q': [57, 57, 57, 57, 54, 57, 57, 57, 57, 56, 57, 57, 57, 57, 57, 57, 57, 57, 57, 57], 
    'R': [143, 143, 144, 143, 135, 144, 142, 144, 143, 141, 143, 144, 144, 144, 144, 143, 143, 142, 143, 143], 
    'S': [50, 50, 50, 50, 47, 50, 50, 50, 50, 49, 50, 50, 50, 50, 50, 50, 50, 49, 50, 50], 
    'T': [72.2, 72.2, 73.2, 72.2, 68.2, 73.2, 72.2, 73.2, 72.2, 71.2, 72.2, 73.2, 73.2, 73.2, 73.2, 72.2, 72.2, 72.2, 72.2, 72.2]}
# {
#     'P1': [82, 82, 82, 81, 82, 81, 82, 82, 82, 81, 81, 81, 81, 81, 81, 82, 81, 82, 82, 81], 
#     'P2': [82, 82, 82, 81, 82, 81, 82, 82, 82, 81, 81, 81, 81, 81, 81, 82, 81, 82, 82, 81], 
#     'P3': [82.2, 82.2, 82.2, 81.2, 82.2, 81.2, 82.2, 82.2, 82.2, 81.2, 81.2, 81.2, 81.2, 81.2, 81.2, 82.2, 81.2, 82.2, 82.2, 81.2], 
#     'P4': [82.4, 82.4, 82.4, 81.4, 82.4, 81.4, 82.4, 82.4, 82.4, 81.4, 81.4, 81.4, 81.4, 81.4, 81.4, 82.4, 81.4, 82.4, 82.4, 81.4], 
#     'T1': [74, 74, 74, 74, 74, 74, 74, 74, 74, 74, 74, 74, 73, 74, 74, 74, 74, 74, 74, 74], 
#     'T2': [74, 74, 74, 74, 74, 74, 74, 74, 74, 74, 74, 74, 73, 74, 74, 74, 74, 74, 74, 74], 
#     'T3': [74.2, 74.2, 74.2, 74.2, 74.2, 74.2, 74.2, 74.2, 74.2, 74.2, 74.2, 74.2, 73.2, 74.2, 74.2, 74.2, 74.2, 74.2, 74.2, 74.2], 
#     'T4': [74.4, 74.4, 74.4, 74.4, 74.4, 74.4, 74.4, 74.4, 74.4, 74.4, 74.4, 74.4, 73.4, 74.4, 74.4, 74.4, 74.4, 74.4, 74.4, 74.4], 
#     'P': [82.4, 82.4, 82.4, 81.4, 82.4, 81.4, 82.4, 82.4, 82.4, 81.4, 81.4, 81.4, 81.4, 81.4, 81.4, 82.4, 81.4, 82.4, 82.4, 81.4], 
#     'Q': [59, 59, 59, 59, 59, 59, 59, 59, 59, 59, 59, 59, 59, 59, 59, 59, 59, 59, 59, 59], 
#     'R': [149, 149, 149, 148, 149, 148, 149, 149, 149, 148, 148, 148, 147, 148, 148, 149, 148, 149, 149, 148], 
#     'S': [52, 52, 52, 52, 52, 52, 52, 52, 52, 51, 51, 52, 51, 52, 52, 52, 52, 52, 52, 51], 
#     'T': [74.4, 74.4, 74.4, 74.4, 74.4, 74.4, 74.4, 74.4, 74.4, 74.4, 74.4, 74.4, 73.4, 74.4, 74.4, 74.4, 74.4, 74.4, 74.4, 74.4]
# }
# {'P1': [82, 82, 82, 81, 82, 81, 82, 82, 82, 81, 81, 81, 81, 81, 81, 82, 81, 82, 82, 81], 'P2': [82.2, 82.2, 82.2, 81.2, 82.2, 81.2, 82.2, 82.2, 82.2, 81.2, 81.2, 81.2, 81.2, 81.2, 81.2, 82.2, 81.2, 82.2, 82.2, 81.2], 'P3': [82.4, 82.4, 82.4, 81.4, 82.4, 81.4, 82.4, 82.4, 82.4, 81.4, 81.4, 81.4, 81.4, 81.4, 81.4, 82.4, 81.4, 82.4, 82.4, 81.4], 'P4': [82.6, 82.6, 82.6, 81.6, 82.6, 81.6, 82.6, 82.6, 82.6, 81.6, 81.6, 81.6, 81.6, 81.6, 81.6, 82.6, 81.6, 82.6, 82.6, 81.6], 'T1': [74, 74, 74, 74, 74, 74, 74, 74, 74, 74, 74, 74, 73, 74, 74, 74, 74, 74, 74, 74], 'T2': [74.2, 74.2, 74.2, 74.2, 74.2, 74.2, 74.2, 74.2, 74.2, 74.2, 74.2, 74.2, 73.2, 74.2, 74.2, 74.2, 74.2, 74.2, 74.2, 74.2], 'T3': [74.4, 74.4, 74.4, 74.4, 74.4, 74.4, 74.4, 74.4, 74.4, 74.4, 74.4, 74.4, 73.4, 74.4, 74.4, 74.4, 74.4, 74.4, 74.4, 74.4], 'T4': [74.6, 74.6, 74.6, 74.6, 74.6, 74.6, 74.6, 74.6, 74.6, 74.6, 74.6, 74.6, 73.6, 74.6, 74.6, 74.6, 74.6, 74.6, 74.6, 74.6], 'P': [82.6, 82.6, 82.6, 81.6, 82.6, 81.6, 82.6, 82.6, 82.6, 81.6, 81.6, 81.6, 81.6, 81.6, 81.6, 82.6, 81.6, 82.6, 82.6, 81.6], 'Q': [59, 59, 59, 59, 59, 59, 59, 59, 59, 59, 59, 59, 59, 59, 59, 59, 59, 59, 59, 59], 'R': [149, 149, 149, 148, 149, 148, 149, 149, 149, 148, 148, 148, 147, 148, 148, 149, 148, 149, 149, 148], 'S': [52, 52, 52, 52, 52, 52, 52, 52, 52, 51, 51, 52, 51, 52, 52, 52, 52, 52, 52, 51], 'T': [74.6, 74.6, 74.6, 74.6, 74.6, 74.6, 74.6, 74.6, 74.6, 74.6, 74.6, 74.6, 73.6, 74.6, 74.6, 74.6, 74.6, 74.6, 74.6, 74.6]}

sequence = ['P1', 'P2', 'P3', 'P4','P', 'P4', 'P3', 'P2', 'P1', 'Q',
            'R', 'S', 'T1', 'T2', 'T3', 'T4', 'T', 'T4' ,'T3', 'T2', 'T1'] # Repeat sequence twice

continuous_sequence = []
for i in range(len(signal_value['P'])):
    for param in sequence:
        continuous_sequence.append(signal_value[param][i])

x = list(range(len(continuous_sequence)))

plt.figure(figsize=(8, 4))

plt.plot(x, continuous_sequence, linestyle='-', color='red', zorder=2, linewidth=0.5)

for i, param in enumerate(sequence):
    if param in ['P', 'Q', 'R', 'S', 'T']:  # Check if the parameter is in the desired list
        for j in range(len(signal_value[param])):
            value = signal_value[param][j]
            if value != 0:
                plt.text(i + j * len(sequence), value, param, color='black', fontsize=7, ha='center', va='bottom')

plt.xlabel('Time')
plt.ylabel('Amplitude')
plt.grid(True)
plt.show()



