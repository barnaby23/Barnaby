import numpy as np
temperature = np .array([18,22,31,27,35,24,])
#converting temperature to Fahrenheit
fahren=(temperature * 9/5)+32
print(fahren)
#tempereture above 20
abv = temperature > 30
print(abv,"C")
#tempereture balow 20
bew=temperature < 20
print(bew)
#location on each acceptable range
condition= temperature > 25
locat = np.where (condition , "normal" , "low")
print(locat)
#count the number of location
loc=len(temperature)
print(loc)
