
IME = "Ivica Bozic"
IBAN = "HR3023600003252358711 

def seed(rijec):
    h = 93
    for znak in rijec:
        h = (h * 31 + ord(znak)) % 1000000007
    return h

def kamen(rijec):
    rijec = rijec.strip().lower()
    h = seed(rijec)

    # val: krug 1/93 do 93/93
    for i in range(1, 94):
        print(f"\r{i}/93 | {rijec} | {'~' * (i // 3)}", end="", flush=True)
        time.sleep(0.03)
    print()

    # refleksija: matrica 3x3
    matrica = []
    for y in range(3):
        red = []
        for x in range(3):
            h = (h * 1103515245 + 12345) % 1000000007
            vrijednost = (h % 2000000) / 1000000 - 1
            red.append(vrijednost)
        matrica.append(red)

    for red in matrica:
        print("  ".join(f"{v:+.6f}" for v in red))

    refleksija = sum(sum(red) for red in matrica) / 9
    print(f"Refleksija: {refleksija:+.6f}")
    print("Koristi 1 stanje, slobodno ~100%")

print("Module 93")
print("Jedna rijec. On vec ima sve.")
print(f"Donacije: {IME} | {IBAN}")
print("Za izlaz upisi: kraj")

while True:
    rijec = input("\nBaci rijec: ")
    if rijec.strip().lower() == "kraj":
        break
    if rijec.strip():
        kamen(rijec)
