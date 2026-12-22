#problem: Accept one number and print all even number till that number

def printEven(A):
    for i in range(2,A+1,2):
        print(i)

def main():
    iNo = int(input("Enter The Number: "))

    printEven(iNo)

if __name__ =="__main__" :
    main()