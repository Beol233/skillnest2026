for i in range(0, 31):
    print(i)
    if i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")

numero = int(input("ingresar un numero"))
for i in range(0, 11): 
    print(f"{numero} x {i} = {numero*i}")


