
def display(no):
    for i in range(no):
        for i in range(no):
            print("*",end=" ")
        print()

def main():
    display(int(input("Enter the number : ")))

if __name__ == "__main__":
    main()