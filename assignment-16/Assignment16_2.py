# problem : define function named chkNum and print whther its even or odd

def chkNum(iNo):
    if(iNo % 2 == 0):
        print("Even Number")
    else:
        print("Odd Number")

def main():
    No = int(input("Enter The Number : "))

    chkNum(No)

if __name__ == "__main__":
    main()