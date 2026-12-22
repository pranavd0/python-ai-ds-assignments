#problem: Accept one number and print N to 1 numbers

def DisplayN(A):
    for i in range(A,0,-1):
        print(i)

def main():
    iNo = int(input("Enter The Number: "))

    DisplayN(iNo)

if __name__ =="__main__" :
    main()