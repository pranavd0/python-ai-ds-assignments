# Problem: Write a program that accepts one number from the user
#          and displays the following star (*) pattern.
#          Example:
#          Input: 5
#          Output:
#          *   *   *   *   *
#          *   *   *   *   *
#          *   *   *   *   *
#          *   *   *   *   *
#          *   *   *   *   *

def display(iNo):
    for i in range(iNo):
        for j in range(iNo):
            print("*   ", end='')
        print()
    
def main():
    iNo = int(input("Enter the Nummber : "))

    display(iNo)

if __name__ == "__main__":
    main()