"""
Accept one number and return addition of it's factor 
e.g 12 
output = 16 (1+2+3+4+6)
"""

def fact(no):
    sum = 0;
    for i in range(1,no):
        if(no % i == 0):
            sum = sum + i
    return sum

def main():
    print("Addition of factors : ",fact(int(input("Enter the number : "))))

if __name__ == "__main__":
    main()