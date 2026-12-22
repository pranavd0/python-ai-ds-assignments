#problem: perform addition, multiplication,division and substraction

def Algebra(A,B):
    print("Addition is :",A+B)
    print("Multiplication is :",A*B)
    print("Division is :",A/B)
    print("Substraction is :",A-B)

def main():
    iNo1 = int(input("Enter First Number:"))
    iNo2 = int(input("Enter Second Number:"))

    Algebra(iNo1, iNo2)

if __name__ =="__main__" :
    main()