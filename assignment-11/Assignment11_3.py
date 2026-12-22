#problem: Accept one number and count sum of its digits

def countDigits(A):
    iSum=0

    while(A>0):
        no = A%10
        iSum = iSum + no
        A=int(A/10)
        
    return iSum

def main():
    iRet = 0
    
    iNo = int(input("Enter The Number: "))

    iRet = countDigits(iNo)

    print("Summation of Digits of",iNo,"is :",iRet)

if __name__ =="__main__" :
    main()