
def display(no):
    for i in range(no,0,-1):
        for j in range(i):
            print("*",end=" ")
        print()

def main():
    display(int(input("Enter the number : ")))

if __name__ == "__main__":
    main()