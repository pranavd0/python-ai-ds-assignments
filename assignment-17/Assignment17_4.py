# Problem: Write a program that accepts one number from the user and return addition of its factors

def factSum(iNo):
    iSum = 0

    for i in range(1, iNo+1//2):
        if(iNo % i == 0):
            iSum = iSum + i

    return iSum
    
def main():
    iRet = 0

    iNo = int(input("Enter the Number : "))

    iRet = factSum(iNo)

    print("Summation of factors is : ", iRet)

if __name__ == "__main__":
    main()