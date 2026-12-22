#problem: Write a lambda function using map() which accepts a list of numbers
#         and returns a list of squares of each number

Square = lambda A : A*A

def main():
    iList = list()

    iSize = int(input("Enter the Number of Elements : "))

    for i in range(1,iSize+1):
        iList.append(int(input("Enter the Element : ")))

    lRet = list(map(Square,iList))

    print("list of Squares is :",lRet)

if __name__ == "__main__":
    main()