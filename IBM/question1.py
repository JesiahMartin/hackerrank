import math
def getHighLoadTimestamps(load : list[int]) ->  list[int]:
    avgServerLoad = 0
    count = 0
    overLoadIndex = []
    for i in range (0, len(load)):
        avgServerLoad += load[i]
        count += 1

    avgServerLoad = math.floor(avgServerLoad / count)


    for j in range (0, len(load)):
        if load[j] > avgServerLoad * 2:
            overLoadIndex.append(j)
    
    return overLoadIndex

        


