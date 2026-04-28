num = int(input("The program will figure out the fibbonacci series of the number you enter"))
n1 = 0
n2 = 1
count_from = 0

if num <= 0:
    print("Error, Your Number isn't valid")

elif num == 1:
    print(f"Fibbonacci Series up to {num}")
    print(n1)

else:
    print("Fibbonacci Series:")
    while count_from < num:
        print(n1, end=" ")
        nth = n1 + n2

        n1 = n2
        n2 = nth
        count_from += 1

print("Btw I tok help from google and wrote the code (Didnt copy and paste) just wanted the logic etc")