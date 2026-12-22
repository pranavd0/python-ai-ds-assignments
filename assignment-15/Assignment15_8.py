#problem: Write a lambda function using filter() which accepts a list of numbers
#         and returns a list of numbers divisible by both 3 and 5

chkDiv = lambda A : A % 3 == 0 and A % 5 == 0

def main():
    iList = list()

    iSize = int(input("Enter the Number of Elements : "))

    for i in range(1,iSize+1):
        iList.append(int(input("Enter the Element : ")))

    iRet = list(filter(chkDiv,iList))

    print("Elements Divisible 3 and 5(filter) :",iRet)

if __name__ == "__main__":
    main()