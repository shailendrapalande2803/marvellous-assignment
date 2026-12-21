
from sys import getsizeof

def countDigit(values):
    return len(values)

def main():
    list = [int(d) for d in input("Enter the number : ")]
    print("Number of digit in the number are : ",countDigit(list))
if __name__ == "__main__":
    main()