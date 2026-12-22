#problem: Write a lambda function using filter() which accepts a list of numbers
#         and returns a list of even numbers

chckEven = lambda A : A % 2 == 0

def main():
    iList = list()

    iSize = int(input("Enter the Number of Elements : "))

    for i in range(1,iSize+1):
        iList.append(int(input("Enter the Element : ")))

    lRet = list(filter(chckEven,iList))

    print("list of Numbers after even filter is :",lRet)

if __name__ == "__main__":
    main()