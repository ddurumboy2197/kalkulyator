def kalkulyator():
    print("Kalkulyator dasturi")
    print("1. Qo'shish")
    print("2. Ayirish")
    print("3. Ko'paytirish")
    print("4. Bo'lish")

    tanlov = int(input("Istalgan amalni tanlang: "))

    if tanlov == 1:
        son1 = float(input("Birinchi sonni kiriting: "))
        son2 = float(input("Ikkinchi sonni kiriting: "))
        print(f"Natija: {son1 + son2}")
    elif tanlov == 2:
        son1 = float(input("Birinchi sonni kiriting: "))
        son2 = float(input("Ikkinchi sonni kiriting: "))
        print(f"Natija: {son1 - son2}")
    elif tanlov == 3:
        son1 = float(input("Birinchi sonni kiriting: "))
        son2 = float(input("Ikkinchi sonni kiriting: "))
        print(f"Natija: {son1 * son2}")
    elif tanlov == 4:
        son1 = float(input("Birinchi sonni kiriting: "))
        son2 = float(input("Ikkinchi sonni kiriting: "))
        if son2 != 0:
            print(f"Natija: {son1 / son2}")
        else:
            print("Bo'lishga bo'linmaning 0 ga teng bo'lishi mumkin emas!")
    else:
        print("Istalgan amalni tanlang!")

kalkulyator()
