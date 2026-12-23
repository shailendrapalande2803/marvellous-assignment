"""
Using filter accept list of numbers and returns list of numbers divisible by both 3 and 5
"""

def main():
    size = int(input("Enter the number of elements : "))
    list = []
    for i in range(size):
        list.append(int(input("Enter the number : ")))
    print("Original list : ", list)
    print("numbers divisible by both 3 and 5 : ",*filter(lambda no : (no %3==0 and no%5==0), list))

if __name__ == "__main__":
    main()