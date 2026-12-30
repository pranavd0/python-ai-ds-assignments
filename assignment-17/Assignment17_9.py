# Problem: Write a program that accepts one number from the user and return the number of digits in that number

def countDig(iNo):
    iCount = 0

    while(iNo > 0):
        iNo = iNo // 10
        iCount = iCount + 1

    return iCount
    
def main():
    iRet = 0

    iNo = int(input("Enter the Number : "))

    iRet = countDig(iNo)

    print("Number digits are : ", iRet)

if __name__ == "__main__":
    main()