"""
Accept number from user and return number of digits in that number
"""
import math

#Exact for any size
def noDigitUsingStr(no):
    return len(str(abs(no)))

#Exact for any size
def noDigitUsingLop(no):
    count = 0
    no = abs(no)
    if(no == 0):
        count = 1
    else:
        while(no>0):
            no = no//10
            count = count + 1
    return count


# Inaccurate past 14–15 digits for nunmber - 9999999999999999
#1. The Input: 9999999999999999 (16 digits).
#2. The Cast: To run math.log10(), Python converts the int to a 64-bit float. Because 64-bit floats cannot distinguish between \(10^{16} - 1\) and \(10^{16}\), the value rounds up to 10000000000000000.0.
#3. The Result: \(\log_{10}(10^{16})\) evaluates to 16.0. Taking floor(16.0) + 1 yields 17 instead of 16.
def noDigitUsinglog10(no):
    return 1 if no == 0 else math.floor(math.log10(abs(no))) + 1 
def main():
    no = int(input("Enter the number : "))
    print("Number of digit in number using string conversion : ",noDigitUsingStr(no))
    print("Number of digit in number using Loop : ",noDigitUsingLop(no))
    print("Number of digit in number using math.log10 : ",noDigitUsinglog10(no))

if __name__ == "__main__":
    main()