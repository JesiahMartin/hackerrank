def getMinimumTotalCost(numItems:int, itemID:list[int], cost:list[int]):
    hash = {}

    for i in range(numItems):
        if itemID[i] in hash:
            hash[itemID[i]].append(cost[i])
        else:
            hash[itemID[i]] = [cost[i]]
    total = 0
    for item in range(numItems):
        if hash[itemID[item]]:
            total += min(hash[itemID[item]])
        elif hash[itemID[item]] == []:
            return -1
    return total
        