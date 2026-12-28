"""
Accept n number from user and store it into list.
Return addition of all elements in that list
"""

def add(list):
    sum = 0
    for i in list:
        sum = sum + i 
    return sum

def main():
    size = int(input("Enter the size of list"))
    list = []
    for i in range(size):
        list.append(int(input("Enter the number")))
    print("Addition of numbers in list : ",add(list))

if __name__ == "__main__":
    main()

