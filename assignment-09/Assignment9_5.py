#problem: check whther given number is divisibe by 3 and 5

def checkDiv(A):
    if A%3==0 & A%5==0 :
        print(A,"is Divisible By 3 and 5.")
    else:
        print(A,"is Not Divisible By 3 and 5.")

def main():
    iNo = int(input("Enter The Number:"))

    checkDiv(iNo)

if __name__ =="__main__" :
    main()