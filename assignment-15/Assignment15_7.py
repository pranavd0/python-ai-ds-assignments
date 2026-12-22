#problem: Write a lambda function using filter() which accepts a list of strings
#         and returns a list having length greater than 5

chkLength = lambda A : len(A) > 5

def main():
    sList = list()

    iSize = int(input("Enter the Number of Elements : "))

    for i in range(1,iSize+1):
        sList.append(input("Enter the String : "))

    sRet = list(filter(chkLength,sList))

    print("Strings Having Length greater than 5(filter) :",sRet)

if __name__ == "__main__":
    main()