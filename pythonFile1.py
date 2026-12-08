def addNums():
    return lambda takeName : takeName.upper()
multplyBy = addNums()
print(multplyBy("Funny")) # 11