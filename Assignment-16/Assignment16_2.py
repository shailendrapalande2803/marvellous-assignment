"""
Display even or odd on console
"""
def ChkNum(no):
    return (no%2==0)

def main():
    if(ChkNum(int(input("Enter the number : ")))):
        print("Even Number")
    else:
        print("Odd Number")

if __name__ == "__main__":
    main()