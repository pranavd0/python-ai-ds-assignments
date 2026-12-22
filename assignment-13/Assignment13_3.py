#problem: Accept one number and check whether its perfect or not

def chckPerfect(A):
    iSum = 0

    for i in range(1,int(A+1/2)):
        if A%i==0 :
            iSum=iSum+i

    return iSum == A

def main():
    iNo = int(input("Enter The Number: "))

    bRet = chckPerfect(iNo)

    if bRet :
        print(iNo,"is Perfect Number")
    else :
        print(iNo,"is Not Perfect Number")

if __name__ =="__main__" :
    main()