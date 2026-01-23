# För att få åka Balder behöver man vara minst 130cm lång

print("För att få åka balder behöver du vara 130cm lång. ")
length = input("Hur lång är du?: ")


allowedlenght = 130

if length >= str(allowedlenght):
    print("Du får åka! ")
else:
    print("Du får inte åka")

# elif length < str(allowedlenght):
# print("Du får inte åka")