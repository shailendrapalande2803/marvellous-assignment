"""
Accept number from user and print number of *
"""

def fun(no):
    for i in range(no):
        print(f"*",end=" ")
    print()
def main():
    fun(int(input("Enter the number : ")))

if __name__ == "__main__":
    main()