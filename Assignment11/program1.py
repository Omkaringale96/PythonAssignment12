def Prime(No):

    Count = 0
    if(No<=1):
       return "Not Prime"
    else:
        for i in range(1,No+1,1):
            if(No%i==0):
                Count +=1

        if (Count==2):
                return "Prime"

        else:
                return "Not Prime" 
            


def main():
    num = int(input("Enter Number :"))

    Result = Prime(num)

    print(Result)
if __name__=="__main__":
    main()