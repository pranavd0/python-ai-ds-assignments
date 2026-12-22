#problem: Accept one number and print all of its factors

def PrintFactors(A):

    for i in range(1,int(A+1/2)):
        if A%i==0 :
            print(i)

    print(A)

def main():
    iNo = int(input("Enter The Number: "))

    PrintFactors(iNo)

if __name__ =="__main__" :
    main()