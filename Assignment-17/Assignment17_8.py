
def display(no):
    for i in range(1,no+1):
        for j in range(1,i+1):
            print(j,end=" ")
        print()

def main():
    display(int(input("Enter the number : ")))

if __name__ == "__main__":
    main()