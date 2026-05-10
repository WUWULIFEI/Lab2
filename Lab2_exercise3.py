i=0

float_list = []
sort_list=[]
def calc_median_temperature(float_list):
    sort_list=sorted(float_list)
    n=len(sort_list)
    if n%2 == 1:
        median=sort_list[n//2]
    elif n%2==0:
        median=(sort_list[n//2]+sort_list[n//2-1])/2

    print(median)
    return median
    
    """
def get_user_input():
    user_input=input()
    string_list= user_input.split(",")
   
    for number in string_list:
        float_list.append(float(number))

def main():
   get_user_input()
   calc_median_temperature(float_list)
   """
if __name__ == "__main__":
    main()