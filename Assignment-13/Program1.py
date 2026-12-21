
def areaOfRectangle(w,l):
    return w * l

def main():
    w = int(input("Enter the width of rectangle : "))
    l = int(input("Enter the length of rectangle : "))
    print("Area of rectangle is : ", areaOfRectangle(w,l))

if __name__ == "__main__":
    main()