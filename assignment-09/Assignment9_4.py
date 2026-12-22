#problem: define function which prints cube of given number

def Cube(A):
    Ans = A*A*A
    print("Cube of",A,"is :",Ans)

def main():
    iNo = int(input("Enter The Number:"))

    Cube(iNo)

if __name__ =="__main__" :
    main()