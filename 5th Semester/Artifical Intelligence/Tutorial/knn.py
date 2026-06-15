import math

data1 = (2,4)
data2 = (3,9)

value = ((data2[0] - data1[0]) * (data2[0] - data1[0])) + ((data2[1] - data1[1]) * (data2[1] - data1[1]))

knn = math.sqrt(value)

print(knn)