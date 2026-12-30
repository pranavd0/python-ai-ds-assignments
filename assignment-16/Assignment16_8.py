# problem : define function which takes n as a input and print * n number of times

def display(No):
    for i in range(No):
        print("*" , end=' ')
        
    print()
    
def main():
    No = int(input("Enter The Number : "))
    
    display(No)

if __name__ == "__main__":
    main()