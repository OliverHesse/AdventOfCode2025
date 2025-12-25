
def part1(filename):
    
    with open(filename,"r") as data:
        value = 50
        found = 0
        for line in data:
            direction = line[0]
            amount = line[1:]
            if(direction == "L"):
                direction = -1
            else:
                direction = 1
            value += direction*int(amount)
            value = value%100
            if value == 0:
                found += 1
            print(f"rotating in direction ({direction}) with size {amount}. result: {value}")
        print("found: "+str(found))
def part2(filename):

    with open(filename,"r") as data:
        
        value = 50
        found = 0
        for line in data:
            print("")
            direction = line[0]
            amount = line[1:]
            if(direction == "L"):
                direction = -1
            else:
                direction = 1
            
            newValue = value+ direction*int(amount)
            newValue = newValue%100
            
            if newValue != 0 and value != 0 and ((direction == -1 and newValue > value) or(direction == 1 and newValue<value)):
                print("points at 0 an extra time")
                found += 1

  
            found += int(amount)//100
            value = newValue
            if value == 0:
                found += 1
            print(f"rotating in direction ({direction}) with size {amount}. result: {value}")
        print("found: "+str(found))
if __name__ == "__main__":
    part2("input.txt")