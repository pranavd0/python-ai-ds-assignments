# Problem: Write a program that accepts one number from the user and return its factorial

def factorial(iNo):
    iFact = 1

    for i in range(1,iNo+1):
        iFact = iFact * i

    return iFact
    
def main():
    iRet = 0

    iNo = int(input("Enter the Number : "))

    iRet = factorial(iNo)

    print("Factorial is : ", iRet)

if __name__ == "__main__":
    main()