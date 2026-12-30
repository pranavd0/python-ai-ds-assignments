# problem : define function named Add and print and returns addition of that 2 numbers

def Add(iNo1, iNo2):
    iResult = 0

    iResult = iNo1 + iNo2

    return iResult
    

def main():
    iRet = 0

    No1 = int(input("Enter The First Number : "))
    No2 = int(input("Enter The Second Number : "))

    iRet = Add(No1, No2)

    print("Addition is : ", iRet)

if __name__ == "__main__":
    main()