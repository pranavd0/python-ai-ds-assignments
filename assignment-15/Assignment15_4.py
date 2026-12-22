#problem: Write a lambda function using reduce() which accepts a list of numbers
#         and returns Addition of All Elements

from functools import reduce

Addition = lambda A,B : A + B

def main():
    iList = list()

    iSize = int(input("Enter the Number of Elements : "))

    for i in range(1,iSize+1):
        iList.append(int(input("Enter the Element : ")))

    iRet = reduce(Addition,iList)

    print("Additon of Numbers After reduce :",iRet)

if __name__ == "__main__":
    main()