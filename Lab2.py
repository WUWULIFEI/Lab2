#print("ET0735 (DevOps for AIoT) - Lab 2 - Introduction to Python")
#Heightcal=0.0
#BMIcal=0.0
#def calculate_bmi(height, weight):
   # print("Height = " + str(height))
  #  print("Weight = " + str(weight))
    #Heightcal=height*height
  # # BMIcal=weight/Heightcal
  #  print(BMIcal)

#calculate_bmi(1.73,57)
float_list = []
i=0
all=0
temp=0
max=0
min=0

def display_main_menu():
    print("display_main_menu")

def get_user_input():
    user_input=input()
    string_list= user_input.split(",")
   
    for number in string_list:
        float_list.append(float(number))

  #  return float_list

def calc_average():
    global i,all
    for numbers in float_list:
        i=i+1
        all=all+numbers

    average=all/i
    print(average)
    return average

def find_min_max():
    global temp, max,min
    for number in float_list:
        if number>temp:
            temp=number
    max=temp

    temp=float_list[0]
    for numbers in float_list:
       if number<temp:
        temp=number
    min=temp

    print(max,min)



def main():
    display_main_menu()
    get_user_input()
    calc_average()
    find_min_max()
    
if __name__ == "__main__":
    main()
