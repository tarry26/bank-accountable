from bank_account import BankAcct

print("Aplikasi Perbankan Sederhana")

bank = BankAcct()

saldo_awal = float(input("Masukkan saldo awal: "))
bank.set_saldo(saldo_awal)

deposit = float(input("Masukkan jumlah setoran: "))
bank.deposit(deposit)

withdraw = float(input("Masukkan jumlah penarikan: "))
hasil = bank.withdraw(withdraw)

if hasil == "Saldo tidak mencukupi":
    print(hasil)
else:
    print("Saldo sekarang:", bank.get_saldo())