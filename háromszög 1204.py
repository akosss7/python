from typing import Tuple

def beolvas_pozitiv_egesz(nev: str, koord: str) -> int:

    while True:
        try:
            s = input(f"{nev}.{koord} = ").strip()
            value = int(s)
            if value <= 0:
                print("Hiba: csak pozitív egész számot adj meg (>= 1).")
                continue
            return value
        except ValueError:
            print("Hiba: érvénytelen számformátum. Próbáld újra (pl. 3, 17, 42).")

def beolvas_pont(nev: str) -> Tuple[int, int]:
    
    x = beolvas_pozitiv_egesz(nev, "x")
    y = beolvas_pozitiv_egesz(nev, "y")
    return (x, y)

def haromszog_terulet_shoelace(A: Tuple[int, int],
                               B: Tuple[int, int],
                               C: Tuple[int, int]) -> float:
   
    xA, yA = A
    xB, yB = B
    xC, yC = C


    if (A == B) or (B == C) or (A == C):
        return 0.0

    det = (xA * yB + xB * yC + xC * yA) - (yA * xB + yB * xC + yC * xA)
    return abs(det) / 2.0

def main():
    print("Add meg a három pontot (pozitív egész koordináták):")
    A = beolvas_pont("A")
    B = beolvas_pont("B")
    C = beolvas_pont("C")

    terulet = haromszog_terulet_shoelace(A, B, C)

    print(f"\nA megadott pontok: A={A}, B={B}, C={C}")
    if terulet == 0.0:
        print("Figyelem: a három pont egy egyenesbe esik, vagy két pont azonos → a terület 0.")
    print(f"Háromszög területe: {terulet}")

if __name__ == "__main__":
    main()


