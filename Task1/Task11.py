import os
import time
def display_gear(gear_number):
    if(gear_number=='0'):
        print("####")
        print("#  #")
        print("#  #") 
        print("####") 
            
    elif(gear_number == '1'):
        for i in range(4):
          print( "   #")
    elif(gear_number == '2'):
        print("####")
        print("   #")
        print("####")
        print("#")
        print("####")
    elif(gear_number=='3'):
        print("####")
        print("   #")
        print("####")
        print("   #")
        print("####")
    elif(gear_number=='4'):
        print("#   #")
        print("####")
        print("   #")
        print("   #")
    elif(gear_number=='5'):
        print("####")
        print("#")
        print("####")
        print("   #")   
        print("####")
    elif(gear_number=='6'):
        print("####")
        print("#   ")
        print("####") 
        print("#  #")
        print("####")    
    elif(gear_number=='7'):
        print("####")
        print("   #")
        print("   #") 
        print("   #")   
    elif(gear_number=='8'):
        print("####")
        print("#  #")
        print("####")
        print("#  #") 
        print("####")       

def animate_shift(from_gear, to_gear):
    display_gear(from_gear)
    time.sleep(0.5)
    os.system('cls')
    display_gear(to_gear)


animate_shift('0','8')