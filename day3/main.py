
def findJoltage(bank):
    tensDigit = 0
    onesDigit = 0
    
    for i in range(0,len(bank)):
        digit = int(bank[i])
        if(digit > tensDigit and i != len(bank)-1):
            tensDigit = digit
            onesDigit = 0
            continue
        if(digit > onesDigit):
            onesDigit = digit
    return str(tensDigit)+str(onesDigit)

def findJotlageOfVariableBatteries(bank,batteries):
    digits = ["0"]*batteries
    for i in range(0,len(bank)):
        digit = int(bank[i])
        for place in range(0,len(digits)):
            if(i > len(bank)-(batteries-place)):
                continue    
            if(digit > int(digits[place])):
                digits[place] = str(digit)
                digits = digits[0:place+1] + ["0"]*(len(digits)-1-place)
                break
   
    return digits

def part1(filename):
    with open(filename,"r") as file:
        total = 0 
        for line in file:
            joltage = findJoltage(line.strip("\n"))
            total += int(joltage)
            print("joltage : " + joltage)        
        print("answer: "+str(total))
        
        
def part2(filename):
    with open(filename,"r") as file:
        total = 0 
        for line in file:   
            joltage = findJotlageOfVariableBatteries(line.strip("\n"),12)
     
            total += int("".join(joltage))
            print(f"joltage {"".join(joltage)}")   
        print(f"answer {total}")
if __name__ == "__main__":
    part2("input.txt")