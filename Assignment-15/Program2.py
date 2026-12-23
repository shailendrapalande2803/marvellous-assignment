"""
using filter accept list of numbers and returns list of even numbers
"""



def main():
    size = int(input("Enter the number of elements"))
    list = []
    for i in range(size):
        list.append(int(input("Enter the number : ")))
    print("Original list : ", list)
    print("Even number in list : ",*filter(lambda no: no%2==0, list))

if __name__ == "__main__":
    main()