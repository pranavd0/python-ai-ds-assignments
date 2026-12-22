#problem: Accept one number and convert it to binary

def cnvrtBinary(A):
    iSum = 0
    iPlace = 1

    while(A>0):
        no = A % 2
        iSum=iPlace * no + iSum
        iPlace = iPlace*10
        A = A // 2

    return iSum

def main():
    iRet = 0

    iNo = int(input("Enter The Number: "))

    iRet = cnvrtBinary(iNo)

    print("Binary Equivalent of",iNo,"is :",iRet)

if __name__ =="__main__" :
    main()