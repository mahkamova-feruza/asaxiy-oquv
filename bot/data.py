KATEGORIYALAR = {
    1: "Kitoblar",
    2: "Maishiy texnika",
    3: "Noutbuklar",
    4: "Smartfonlar",
}

MAHSULOTLAR = {
    1: ("Clean Code (Robert Martin)", 120000, 10, 1),
    2: ("Python Asoslari", 95000, 15, 1),
    3: ("Samsung Changyutgich", 1850000, 5, 2),
    4: ("MacBook Pro 16 M3 Max", 45000000, 4, 3),
    5: ("Lenovo Legion 5", 13500000, 10, 3),
    6: ("iPhone 15 Pro", 14200000, 7, 4),
}

def kategoriyalarni_olish() -> list[tuple[int, str]]:
    return list(KATEGORIYALAR.items())

def mahsulotlarni_olish(kat_id: int) -> list[tuple[int, str, int, int]]:
    return [
        (m_id, nomi, narxi, qoldiq)
        for m_id, (nomi, narxi, qoldiq, k_id) in MAHSULOTLAR.items()
        if k_id == kat_id
    ]

def mahsulotni_olish(mah_id: int) -> tuple[str, int, int] | None:
    malumot = MAHSULOTLAR.get(mah_id)
    if malumot is None:
        return None
    nomi, narxi, qoldiq, _ = malumot
    return nomi, narxi, qoldiq

def savat_mazmuni(savat: dict[str, int]) -> tuple[list[str], int]:
    qatorlar: list[str] = []
    jami = 0
    for mahsulot_id, soni in savat.items():
        mahsulot = mahsulotni_olish(int(mahsulot_id))
        if mahsulot is None:
            continue
        nomi, narxi, _ = mahsulot
        qatorlar.append(f"{nomi} — {soni} x {narxi:,} = {soni * narxi:,} so'm")
        jami += soni * narxi
    return qatorlar, jami