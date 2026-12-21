def findGrade(marks):
    if(marks >100):
        return "Marks shoud be less than or equal to 100"
    elif (marks >=75):
        return "Distinction"
    elif (marks>=60):
        return "First Class"
    elif(marks>=50):
        return "Second Class"
    else:
        return "Fail"

def main(): 
    print("Grade is : ", findGrade(int(input("Enter the Marks : "))))

if __name__ == "__main__":
    main()