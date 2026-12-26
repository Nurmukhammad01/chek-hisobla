def jami_hisobla():
    narxlar = [10000, 5000, 20000]
    sonlar = [2, 1, 3]
    jami = sum(narx * son for narx, son in zip(narxlar, sonlar))
    return jami


def qqs_hisobla(jami):
    qqs = jami * 0.12
    return qqs


def chegirma_hisobla(jami, foiz):
    chegirma = jami * (foiz / 100)
    return chegirma



def chek_chiqar():
    jami = jami_hisobla()
    qqs = qqs_hisobla(jami)
    chegirma = chegirma_hisobla(jami, 10)
    umumiy = jami - chegirma + qqs

    print("========== CHEK ==========")
    print("Do'kon:      Tong Supermarket")
    print(f"Jami:        {jami} so'm")
    print(f"QQS (12%):   {qqs:.0f} so'm")
    print(f"Chegirma:    {chegirma:.0f} so'm")
    print(f"Umumiy:      {umumiy:.0f} so'm")
    print("==========================")


if __name__ == "__main__":
    chek_chiqar()
