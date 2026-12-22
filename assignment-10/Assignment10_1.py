#problem: Accept one number and print its multiplication table

def MultTable(A):
    for i in range(1,11):
        print(i*A)

def main():
    iNo = int(input("Enter The Number:"))

    MultTable(iNo)

if __name__ =="__main__" :
    main()