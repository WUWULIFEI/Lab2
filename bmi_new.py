weight=57
height=1.73

def calculate_bmi(height, weight):
    print("Height = " + str(height))
    print("Weight = " + str(weight))
    Heightcal = height * height
    BMIcal = weight / Heightcal
    if BMIcal < 18.5:
        return -1
    elif BMIcal >= 18.5 and BMIcal <= 25.0:
        return 0
    elif BMIcal > 25.0:
        return 1


