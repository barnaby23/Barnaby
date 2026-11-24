import numpy as np
voltage = np.array([1.2,2.4,3.1,4.5,5.0,6.2])
# converting volts to millivolts
result = voltage * 1000
print(result)
# addition of 50mv
add = result + 50
# average voltage
avg = sum(voltage)/len(voltage)
print(avg)
#highest voltage
highest =np.max(voltage)
print(highest)
#lowest voltage
lowest = np.min(voltage)
print(lowest)
