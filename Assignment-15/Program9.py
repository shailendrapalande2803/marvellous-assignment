"""
Using reduce accept list of numbers and returns product of elements
"""

from functools import reduce

def main():
    size = int(input("Enter the number of elements : "))
    list = []
    for i in range(size):
        list.append(int(input("Enter the number : ")))
    print("Original list : ", list)
    print("productt of elements : ",reduce(lambda no1,no2 : no1*no2, list))

if __name__ == "__main__":
    main()