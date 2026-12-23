"""
Using filter accept list of strings and returns list of string having length greater than 5
"""

def main():
    size = int(input("Enter the number of strings"))
    list = []
    for i in range(size):
        list.append(input("Enter the string : "))
    print("Original list : ", list)
    print("String having len greter than 5 : ",*filter(lambda str :len(str)>5, list))

if __name__ == "__main__":
    main()