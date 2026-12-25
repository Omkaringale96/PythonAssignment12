def Palindrome(No):

    Temp = No
    Rev = 0
    
    while(No>0):
            Digit = No%10

            Rev =(Rev * 10)+Digit

            No = No//10

    if Temp == Rev:
         return "Palindrome"
    else:
         return "Not Palindrome"


    

def main():
    Num=int(input("Enter Number"))

    Result= Palindrome(Num)

    print(Result)

if __name__=="__main__":
    main()