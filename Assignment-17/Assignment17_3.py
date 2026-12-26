"""
Accept one number and return factorial
"""

def fact(no): 
    factorial = 1;
    for i in range(1,no+1):
        factorial = i * factorial 
    return factorial

def main():
    print("Factorial of number : ",fact(int(input("Enter the number : "))))

if __name__ == "__main__":
    main()