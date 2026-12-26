"""
Check if number is positive,negative or zero
"""

def fun(no):
    if(no == 0):
        return "Zero"
    elif(no > 0):
        return "Positive"
    else:
        return "Negative"

def main():
    print(fun(int(input("Enter the number : "))))

if __name__ == "__main__":
    main()