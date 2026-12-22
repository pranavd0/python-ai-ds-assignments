#problem: define function which prints greater between 2 numbers

def chkGreater(A,B):
    if A>B:
        print(A,"is Greater")
    elif B>A:
        print(B,"is Greater")
    else:
        print("Both are equal")

def main():
    iNo1 = int(input("Enter First Number:"))
    iNo2 = int(input("Enter Second Number:"))

    chkGreater(iNo1, iNo2)

if __name__ =="__main__" :
    main()