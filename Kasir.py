total_belanja = int(input("Masukkan total belanja :"))
ongkir = int(input("Masukkan ongkir :"))
member_premium = input("Member premium (True/False) :") == "True"
hari = input("Masukkan hari :")

if total_belanja >= 400000:
    gratis_ongkir = 1.0
elif total_belanja >= 250000:
    gratis_ongkir = 0.75
elif total_belanja >= 150000:
    gratis_ongkir = 0.5
else :
    gratis_ongkir = 0

potongan_ongkir = ongkir * gratis_ongkir
hasil_ongkir = ongkir - potongan_ongkir

if total_belanja >= 300000:
    cashback = 0.1
elif total_belanja >= 200000:
    cashback = 0.07
elif total_belanja >= 100000:
    cashback = 0.05
else :
    cashback = 0

if member_premium:
    cashback += 0.05
if hari == "Sabtu":
    cashback += 0.03
elif cashback >15:
    cashback = 0.15

total_cashback = cashback * total_belanja

print("Gratis ongkir", potongan_ongkir)
print("Harga ongkir", hasil_ongkir)
print("Cashback", total_cashback, cashback)
print("Total bayar", total_belanja + hasil_ongkir)