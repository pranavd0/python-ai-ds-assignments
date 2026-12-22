#problem: Write a lambda function using reduce() which accepts a list of numbers
#         and returns the product of all elements

from functools import reduce

Multiplication = lambda A,B : A * B

def main():
    iList = list()

    iSize = int(input("Enter the Number of Elements : "))

    for i in range(1,iSize+1):
        iList.append(int(input("Enter the Element : ")))

    iRet = reduce(Multiplication,iList)

    print("Multiplication of All Elments after reduce :",iRet)

if __name__ == "__main__":
    main()