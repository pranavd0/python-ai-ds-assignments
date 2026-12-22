#problem: Accept one number and check whether its palindrome or not

def chckPal(A):
    sAns = ''
    iTemp = A

    while(A>0):
        no = A%10
        sAns += str(no)
        A = A // 10
        
    if int(sAns) == iTemp :
        return True

    return False

def main():
    iNo = int(input("Enter The Number: "))
    
    bRet = chckPal(iNo)

    if bRet :
        print(iNo,"is PalinDrome")
    else :
        print(iNo,"is Not PalinDrome")

if __name__ =="__main__" :
    main()