import random
import time

def getRandomDate(startDate, endDate):
    print("\nPrinting random dates between", startDate, "and", endDate)
    randomGenerator = random.random()
    dateFormat = '%m/%d/%Y'
    startTime = time.mktime(time.strptime(startDate, dateFormat))
    endTime = time.mktime(time.strptime(endDate, dateFormat))
    
    randomTime = startTime + randomGenerator * (endTime - startTime)
    randomDate = time.strftime(dateFormat, time.localtime(randomTime))
    
    return randomDate

print("\nRandom Date =", getRandomDate("04/02/2025", "08/07/2025"), "\n")