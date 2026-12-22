#problem: Accept one number and print sum of first n natural numbers

def Sum(A):
    sum = 0
    for i in range(1,A+1):
        sum=sum+i

    return sum

def main():
    iRet = 0

    iNo = int(input("Enter The Number: "))

    iRet = Sum(iNo)

    print("Sum is :",iRet)

if __name__ =="__main__" :
    main()