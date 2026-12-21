
def areaOfCircle(radius,pi=3.14):
    return radius * radius * pi

def main():
    radius= int(input("Enter the radius"))
    print("Area of circle is : ",areaOfCircle(radius))

if __name__ == "__main__":
    main()