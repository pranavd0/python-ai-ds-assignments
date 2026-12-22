#problem: define function which prints square of given number

def Square(A):
    Ans = A*A
    print("Square of",A,"is :",Ans)

def main():
    iNo = int(input("Enter The Number:"))

    Square(iNo)

if __name__ =="__main__" :
    main()