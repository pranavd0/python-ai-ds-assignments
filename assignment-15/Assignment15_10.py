#problem: Write a lambda function using filter() which accepts a list of numbers
#         and returns the count of even numbers

chkEven = lambda A : A%2==0

def main():
    iList = list()

    iSize = int(input("Enter the Number of Elements : "))

    for i in range(1,iSize+1):
        iList.append(int(input("Enter the Element : ")))

    Ret = list(filter(chkEven,iList))

    print("Count of Even Elments After Filter:",len(Ret))

if __name__ == "__main__":
    main()