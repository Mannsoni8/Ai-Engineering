import math
pi = math.pi
def circle_stats(r):
    area = pi * r*r
    circumference = 2 * pi *  r
    
    return area,circumference
a,c = circle_stats(3)

print("Area: ",round(a,2),"Circumference: ",round(c,2))