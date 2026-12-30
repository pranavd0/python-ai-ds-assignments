# Problem: Write a program that accepts one number from the user and check whther number is prime or not
def chkPrime(iNo):
    iSum = 0

    for i in range(2, iNo+1//2):
        if(iNo % i == 0):
            iSum = iSum + i

    return iSum == 0
    
def main():
    bRet = False

    iNo = int(input("Enter the Number : "))

    iRet = chkPrime(iNo)

    if(iRet):
        print("Prime Number")
    else:
        print("Not Prime Number")
    
if __name__ == "__main__":
    main()