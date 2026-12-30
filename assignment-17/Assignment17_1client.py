# problem : Accept user input and call all four functions to display the results from other client file.

import Assignment17_1 as A17

def main():

    iNo1 = int(input("Enter First Number : "))
    iNo2 = int(input("Enter Second Number : "))

    print("Addition is : ",A17.Add(iNo1, iNo2))
    print("Subtraction is : ",A17.Sub(iNo1, iNo2))
    print("Multiplication is : ",A17.Mult(iNo1, iNo2))
    print("Division is : ",A17.Div(iNo1, iNo2))

if(__name__ == "__main__"):
    main()