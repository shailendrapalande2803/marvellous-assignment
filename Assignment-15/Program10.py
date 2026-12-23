"""
Using filter accept list of numbers and returns count of even numbers
"""

from functools import reduce

def main():
    size = int(input("Enter the number of elements : "))
    userlist = []
    for i in range(size):
        userlist.append(int(input("Enter the number : ")))
    print("Original list : ", userlist)
    print("count of even numbers : ",len(list(filter(lambda no1 : no1%2==0, userlist))))

if __name__ == "__main__":
    main()