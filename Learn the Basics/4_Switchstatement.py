#switch stament doesnot exist in python its always MATCH-CASE

day = 1

match day:
    case 1:
        print("monday")
    case 2:
        print("tuesday")
    case 3:
        print("wednesday")
    case 4:
        print("thursday")
    case 5:
        print("friday")
    case 6:
        print("saturday")
    case 7:
        print("sunday")
    case _:
        print("Please enter a valid date")

#---------------------------------------------------------------------------
num = 2

match num:
    case 1 | 3 | 5:
        print("Odd number")
    case 2 | 4 | 6:
        print("Even number")
    case _:
        print("Number not supported")

