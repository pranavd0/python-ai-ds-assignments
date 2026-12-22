#problem: Accept one number and check whether its prime or not

def chckPrime(A):
    bFlag = True

    for i in range(2,int(A+1/2)):
        if A%i==0 :
            bFlag=False
            break

    return bFlag

def main():
    iNo = int(input("Enter The Number: "))

    bRet = chckPrime(iNo)

    if bRet :
        print("Number is Prime")
    else :
        print("NUmber is Not Prime")

if __name__ =="__main__" :
    main()