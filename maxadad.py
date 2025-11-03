
a = int(input("adad:"))

max = 0

while a > 0:
    b = a % 10        
    if b > max: 
        max = b
    a = a // 10       

print(max)
