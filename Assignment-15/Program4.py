"""
using reduce accept list of numbers and returns addition of numbers
"""

from functools import reduce


def main():
    size = int(input("Enter the number of elements"))
    list = []
    for i in range(size):
        list.append(int(input("Enter the number : ")))
    print("Original list : ", list)
    print("Addition of number in list : ",reduce(lambda no1,no2: no1+no2, list))

if __name__ == "__main__":
    main()