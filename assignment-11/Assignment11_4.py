#problem: Accept one number and print that number in reverse order

def reverse(A):
    sAns = ''

    while(A>0):
        no = A%10
        sAns += str(no)
        A = A // 10
        
    return sAns

def main():
    sRet = ''
    
    iNo = int(input("Enter The Number: "))

    sRet = reverse(iNo)

    print("reverse of Digits of",iNo,"is :",sRet)

if __name__ =="__main__" :
    main()