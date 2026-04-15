# Talitha Novelia Salsabila (H1D024122) | Shift F

kerusakan_db = {
    "RAM Rusak": {
        "gejala": ["sering_restart", "blue_screen", "lemot"],
        "solusi": "Bersihkan pin RAM atau ganti RAM."
    },
    "PSU Lemah": {
        "gejala": ["tidak_nyala", "restart_sendiri", "kipas_mati"],
        "solusi": "Periksa atau ganti power supply."
    },
    "Overheat Prosesor": {
        "gejala": ["cepat_panas", "shutdown_sendiri", "kipas_kencang"],
        "solusi": "Bersihkan kipas dan ganti thermal paste."
    },
    "VGA Bermasalah": {
        "gejala": ["layar_blank", "artefak", "no_signal"],
        "solusi": "Periksa kabel VGA atau ganti VGA."
    },
    "Hardisk Rusak": {
        "gejala": ["boot_lama", "bunyi_aneh", "data_hilang"],
        "solusi": "Backup data dan ganti hardisk."
    }
}

def input_gejala():
    print("=== INPUT GEJALA ===")
    gejala_input = []

    semua_gejala = set()
    for k in kerusakan_db.values():
        semua_gejala.update(k["gejala"])

    semua_gejala = list(semua_gejala)

    for g in semua_gejala:
        jawab = input(f"Apakah terjadi {g}? (y/t): ").lower()
        if jawab == 'y':
            gejala_input.append(g)

    return gejala_input

def diagnosa(gejala_input):
    hasil = []
    
    for nama, data in kerusakan_db.items():
        cocok = 0
        for g in data["gejala"]:
            if g in gejala_input:
                cocok += 1
        
        skor = cocok / len(data["gejala"])
        
        if skor > 0:
            hasil.append((nama, skor, data["solusi"]))
    
    return sorted(hasil, key=lambda x: x[1], reverse=True)

def tampilkan(hasil):
    if not hasil:
        print("\nTidak terdeteksi kerusakan.")
        return

    print("\n=== HASIL DIAGNOSA ===")
    for nama, skor, solusi in hasil:
        print(f"\nKerusakan: {nama}")
        print(f"Tingkat Keyakinan: {round(skor*100)}%")
        print(f"Solusi: {solusi}")

def main():
    while True:
        gejala = input_gejala()
        hasil = diagnosa(gejala)
        tampilkan(hasil)

        ulang = input("\nUlangi? (y/t): ")
        if ulang != 'y':
            break

if __name__ == "__main__":
    main()