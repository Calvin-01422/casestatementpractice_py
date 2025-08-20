x = int(input("Enter the number whose type you want to know :"))
match x:
   
    case 0:
        print(" your entered number is 0 ")
    
    case _ if( x%2==0):
            print("the number is divivsible by 2")
    case _ if(x%3==0):
            print("the umber is divisible by 3 ")
    case _:
            print("your entered number is a prime number")

              
        
            


