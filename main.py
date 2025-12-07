#1-misol
summa = int(input("Summa kirit: "))

if summa > 1000000:
    print("20% chegirma bor!")
elif 500000 <= summa <= 1000000:
    print("10% chegirma bor!")
elif 100000 <= summa <= 500000:
    print("5% chegirma bor!")
elif summa < 100000:
    print("Chegirma yo'q!")


#2-misol
soat = int(input("Soatni kiriting (0-23): "))

if 6 <= soat < 12:
    print("Ertalab, kofe iching!")
elif 12 <= soat < 18:
    print("Tushlik vaqti!")
elif 18 <= soat < 23:
    print("Kechki ovqat va dam olish vaqti")


#3-misol
foiz = int(input("Batareya foizini kiriting (0-100): "))

if foiz > 80:
    print("Batareya yaxshi holatda!")
elif 50 < foiz <= 80:
    print("Batareya o‘rtacha, ehtiyot bo‘ling.")
elif 20 < foiz <= 50:
    print("Batareya kam, zaryad qiling!")
else:
    print("Batareya juda kam, darhol zaryad qiling!")A
