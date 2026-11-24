import numpy as np
readings =np.array([ [20,22,24,23,25],[30,32,31,29,35],[15,17,16,18,20] ])
#average reading for each sensors
avg_sens= np.mean(readings,axis=1)
print("i:",avg_sens)
#time average reading accross all sensors
avg_time=np.mean(readings,axis=0)
print("ii:",avg_time)
#maximum reading 
maxi_sens=np.max(readings,axis=1)
print("iii:",maxi_sens)
#overall maximum reading
overall_max=np.max(readings)
print("iv:",overall_max)
#normalize
norm=readings-avg_sens[:, np.newaxis]
print("v:",norm)