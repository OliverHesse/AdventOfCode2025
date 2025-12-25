
def isIdValid(id):
    stringList = str(id)
    #the patter window
    for windowSize in range(1,len(stringList)//2 + 1):
    
       
        pattern = stringList[0:windowSize]
       
        continuesPattern = True
        for i in range(windowSize,len(stringList),windowSize):
         
            if(pattern != stringList[i:i+windowSize]):
                continuesPattern = False
       
        if(continuesPattern):
            return False
    return True

def part1(filename):

    with open(filename,"r") as data:

        for line in data:
            sum = 0
            for numberRange in line.split(","):
                print("starting range: "+numberRange)
                start = int(numberRange.split("-")[0])
                end = int(numberRange.split("-")[1])
                for i in range(start,end+1):
                    if(isIdValid(i) == False):
                        sum += i
                        print("found invalid id: "+str(i))
            print("answer: " +str(sum) )

if __name__ == "__main__":
    part1("input.txt")