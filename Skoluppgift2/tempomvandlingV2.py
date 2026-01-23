# Program som kan omvandla en temperatur i grader Celsius till grader Fahrenheit.

celciusgrader = float(input("Skriv in en temperatur i grader celcius: "))
fahrenheit = 1.8 * celciusgrader + 32
print("Det blir", fahrenheit, "grader fahrenheit.")
celcius = (fahrenheit - 32) / 1.8

print("  ")


# Fråga användare om man vill ge temperatur i celcius eller fahrenheit

val = input("Vill du ange temperatur i Celsius (c) eller Fahrenheit (f)?: ")
if val == "c":
    celsius = input("Skriv in temperatur i grader celsius:")
    print("Det blir", fahrenheit, "grader fahrenheit." )

elif val == "f":
    fahrenheit = input("Skriv in temperatur i grader fahrenheit:")
    print("Det blir", celcius, "grader celsius.")


# version 3 svår.... 
