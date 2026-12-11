# Temperature table

def o_fahrenheit(celsius):
    return (celsius * 9/5) + 32

print(f"Celsius   Fahrenheit")
for celsius in range(0, 101, 20):
    fahrenheit = o_fahrenheit(celsius)
    print(f"{celsius:2}   {fahrenheit:10.1f}")