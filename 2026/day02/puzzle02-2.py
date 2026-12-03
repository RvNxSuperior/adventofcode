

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

print(dataDict)

for i in range(len(dataDict)):

    for pos in range(6):

        field = order[(position - pos) % 5]

        if field in dataDict:

            count += dataDict[field] * 6
            count += (pos - position) % 5

            position = (position - pos) % 5
            dataDict.pop(field)


print(f'Solution: {count}')

print(227*6 + 5 + (151-1)*6 + 4 + (219-1)*6 + 5 + (278-1)*6 + 5 + (203-1)*6)

#well shit, didn't really solve it the right way hehe
#gotta fix that later