# Problem: Write a program that accepts n numbers from user store it into a list 
#          and return addition of prime numbers

import MarvellousNum as mn

def ListPrime(data):
    Result = list()

    for i in range(len(data)):
        if(mn.chkPrime(data[i])):
            Result.append(data[i])

    return Result
    
def main():
    iArr = list()
    data = list()
    iRet = 0

    iSize = int(input("Enter the Number of Elements : "))

    for i in range(iSize):
        iNo = int(input("Enter the Number : "))
        data.append(iNo)

    iArr = ListPrime(data)

    for no in iArr:
        iRet += no

    print("Prime Numbers Are: ",iArr)
    print("Summation of Prime Number is : ", iRet)

if __name__ == "__main__":
    main()
