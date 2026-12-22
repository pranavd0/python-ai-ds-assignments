#problem: Write a lambda function using reduce() which accepts a list of numbers
#         and returns Maximum Element

from functools import reduce

Maximum = lambda A,B : A if A > B else B

def main():
    iList = list()

    iSize = int(input("Enter the Number of Elements : "))

    for i in range(1,iSize+1):
        iList.append(int(input("Enter the Element : ")))

    iRet = reduce(Maximum,iList)

    print("Maximum Element After reduce :",iRet)

if __name__ == "__main__":
    main()