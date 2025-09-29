a=(input("Add meg a háromszög A oldalát: "))
b=(input("Add meg a háromszög B oldalát: "))
c=(input("Add meg a háromszög C oldalát: "))

if a+b>c:
    print("Alkothatnak háromszöget")
elif a+c>b:
    print("Alkothatnak háromszöget")
elif c+b>a:
    print("Alkothatnak háromszöget")