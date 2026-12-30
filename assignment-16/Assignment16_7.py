# problem : define function which checks whether the number is divisible 5 or not

def chkNum(No):
    if No % 5 == 0:
        return True
    else:
        return True
    
def main():
    bRet = False

    No = int(input("Enter The Number : "))
    
    iRet = chkNum(No)

    if(iRet):
        print("Divisible")
    else:
        print("Not Divisible")

if __name__ == "__main__":
    main()