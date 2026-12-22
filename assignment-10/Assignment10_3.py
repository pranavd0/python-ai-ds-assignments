#problem: Accept one number and print its Factorial

def factorial(A):
    iMult = 1

    for i in range(1,A+1):
        iMult=iMult*i

    return iMult

def main():
    iRet = 0

    iNo = int(input("Enter The Number: "))

    iRet = factorial(iNo)

    print("Factorial of",iNo,"is :",iRet)

if __name__ =="__main__" :
    main()