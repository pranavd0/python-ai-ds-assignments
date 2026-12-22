#problem: Accept one number and print 1 to N numbers

def DisplayN(A):
    for i in range(1,A+1):
        print(i)

def main():
    iNo = int(input("Enter The Number: "))

    DisplayN(iNo)

if __name__ =="__main__" :
    main()