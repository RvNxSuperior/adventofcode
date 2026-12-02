

path = '2026/day02/input.txt'

with open(path) as file:
    data = file.read()


order = 'roygbv'
position = 0
count = 0

for i in range(len(data)):

    positionTemp = order.find(data[i])

    if positionTemp > position and positionTemp >= 0:

        count += positionTemp - position
        position = positionTemp

    elif positionTemp >= 0:

        count += positionTemp - position + 6
        position = positionTemp


print(f'Solution: {count}')