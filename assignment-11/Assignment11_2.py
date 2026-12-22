#problem: Accept one number and count number of digits in it

def countDigits(A):
    iCount=0

    while(A>0):
        A=int(A/10)
        iCount= iCount+1
        
    return iCount

def main():
    iRet = 0
    
    iNo = int(input("Enter The Number: "))

    iRet = countDigits(iNo)

    print("Number of Digits in",iNo,"is :",iRet)

if __name__ =="__main__" :
    main()