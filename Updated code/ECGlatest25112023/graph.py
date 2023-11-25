import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import matplotlib.animation as animation
from datetime import datetime

fig = plt.figure()
rect = fig.patch
rect.set_facecolor('#0079E7')
timeCS = list()
def animate(i):
    ftemp = 'ecg.csv'
    fh = open(ftemp)
    ecg = list()
    timeCS = list()
    for line in fh:
        pieces = line.split(',')
        degree = pieces[0]
        timeB=  pieces[1]
        timeA= timeB[:8]
            #print timeA
        time_string = datetime.strptime(timeA,'%H:%M:%S')
        #print time_string
        try:
            ecg.append(float(degree))
            timeCS.append(time_string)
        except:
            print ("dont know")
        

        ax1 = fig.add_subplot(1,1,1)
        ax1.xaxis.set_major_formatter(mdates.DateFormatter('%H:%M:%S'))
        ax1.clear()
        ax1.plot(timeCS,ecg, 'c', linewidth = 0.5)
        plt.title('ECG')
        plt.xlabel('Time')
        
ani = animation.FuncAnimation(fig, animate, interval = 6000)   
plt.show()
# plt.savefig("ecg.png")