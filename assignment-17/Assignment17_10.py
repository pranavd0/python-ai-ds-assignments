# Problem: Write a program that accepts one number from the user and return the addition of number of digits in that number

def digSum(iNo):
    iSum = 0

    while(iNo > 0):
        iSum = iSum + iNo % 10
        iNo = iNo // 10

    return iSum
    
def main():
    iRet = 0

    iNo = int(input("Enter the Number : "))

    iRet = digSum(iNo)

    print("Summation of digits is : ", iRet)

if __name__ == "__main__":
    main()