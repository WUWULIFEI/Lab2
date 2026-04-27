#print("ET0735 (DevOps for AIoT) - Lab 2 - Introduction to Python")
Heightcal=0.0
BMIcal=0.0
def calculate_bmi(height, weight):
    print("Height = " + str(height))
    print("Weight = " + str(weight))
    Heightcal=height*height
    BMIcal=weight/Heightcal
    print(BMIcal)

calculate_bmi(1.73,57)