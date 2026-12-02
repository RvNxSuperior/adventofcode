

path = '2026/day02/input.txt'

with open(path) as file:
    data = file.read()

dataDict = dict()



for i in range(len(data)):

    temp = data[i]

    if temp in dataDict:

        dataDict[temp] += 1

    elif temp != '\n':

        dataDict.update({temp: 1})


order = 'roygbv'
position = 0

count = 0

for i in range(len(dataDict)):

    for pos in range(6):

        if order[position - pos] in dataDict:

            position = (position - pos) % 5

            count 
