path = '2026\day01\input.txt'

with open(path) as file:

    data = file.read().splitlines()


resultsDict = dict()

for entry in data:

    if entry in resultsDict:

        resultsDict[entry] += 1

    else:

        resultsDict.update({entry: 1})


resultsDictSorted = {k: v for k, v in sorted(resultsDict.items(), key=lambda item: item[1], reverse=False)}

resultsList = list(resultsDictSorted)

result = int(resultsList[0]) * int(resultsList[1]) * int(resultsList[2])

print(resultsDictSorted)

print(rf'Solution: {result}')