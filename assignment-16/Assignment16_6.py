# problem : define function which checks whether the number is positive negative or zero

def chkNum(No):
    if No > 0:
        print("positive number")
    elif(No < 0):
        print("Negative number")
    else:
        print("Zero")
    
def main():
    No = int(input("Enter The Number : "))
    
    chkNum(No)

if __name__ == "__main__":
    main()