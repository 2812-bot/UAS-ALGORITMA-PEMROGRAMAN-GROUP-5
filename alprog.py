import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime

# ==========================================
# LOAD DATA
# ==========================================

FILE_NAME = "sustainability_data.csv"

try:
    df = pd.read_csv(FILE_NAME)
except FileNotFoundError:
    print(f"File '{FILE_NAME}' tidak ditemukan!")
    exit()

# ==========================================
# TAMPILKAN DATA
# ==========================================

def tampilkan_data():

    print("\n===== INFORMASI DATASET =====")
    print(f"Jumlah Data  : {len(df)}")
    print(f"Jumlah Kolom : {len(df.columns)}")

    print("\nNama Kolom:")
    print(df.columns.tolist())

    jumlah = int(
        input("\nBerapa baris yang ingin ditampilkan? ")
    )

    data_tampil = df.head(jumlah).copy()

    # Ubah index menjadi 1,2,3,...
    data_tampil.index = range(
        1,
        len(data_tampil) + 1
    )

    print("\n===== DATA =====")
    print(data_tampil)

# ==========================================
# STATISTIK PARAMETER
# ==========================================

def statistik_parameter():

    print("\n===== STATISTIK PARAMETER =====")

    for p in df["parameter"].unique():

        data = df[df["parameter"] == p]["nilai"]

        print(f"\nParameter : {p}")
        print(f"Mean : {data.mean():.2f}")
        print(f"Max  : {data.max():.2f}")
        print(f"Min  : {data.min():.2f}")
        print(f"Std  : {data.std():.2f}")

# ==========================================
# CARI GEDUNG
# ==========================================

def cari_gedung():

    nama = input("\nMasukkan nama gedung : ")

    hasil = df[
        df["lokasi"].str.lower() ==
        nama.lower()
    ]

    if hasil.empty:
        print("Gedung tidak ditemukan.")
    else:
        print("\nData Gedung:")
        print(hasil.head(20))

# ==========================================
# ANALISIS GEDUNG
# ==========================================

def analisis_gedung():

    nama = input("\nMasukkan nama gedung : ")

    data = df[
        df["lokasi"].str.lower() ==
        nama.lower()
    ]

    if data.empty:
        print("Gedung tidak ditemukan.")
        return

    pivot = data.pivot_table(
        index="lokasi",
        columns="parameter",
        values="nilai",
        aggfunc="mean"
    )

    print("\n===== RATA-RATA GEDUNG =====")
    print(pivot.round(2))

# ==========================================
# HITUNG SUSTAINABILITY INDEX
# ==========================================

def hitung_index():

    pivot = df.pivot_table(
        index="lokasi",
        columns="parameter",
        values="nilai",
        aggfunc="mean"
    )

    pivot["Energy_Score"] = (
        100 -
        (pivot["Energy"] /
         pivot["Energy"].max() * 100)
    )

    pivot["Water_Score"] = (
        100 -
        (pivot["Water"] /
         pivot["Water"].max() * 100)
    )

    pivot["CO2_Score"] = (
        100 -
        (pivot["CO2"] /
         pivot["CO2"].max() * 100)
    )

    pivot["Waste_Score"] = (
        100 -
        (pivot["Waste"] /
         pivot["Waste"].max() * 100)
    )

    pivot["Sustainability_Index"] = (
        pivot["Energy_Score"] +
        pivot["Water_Score"] +
        pivot["CO2_Score"] +
        pivot["Waste_Score"]
    ) / 4

    return pivot

# ==========================================
# RANKING
# ==========================================

def sustainability_ranking():

    ranking = hitung_index().sort_values(
        by="Sustainability_Index",
        ascending=False
    )

    print("\n===== TOP 10 GEDUNG PALING SUSTAINABLE =====")

    for i, (nama, row) in enumerate(
        ranking.head(10).iterrows(),
        start=1
    ):
        print(
            f"{i}. {nama} "
            f"({row['Sustainability_Index']:.2f})"
        )

# ==========================================
# TOP ENERGY
# ==========================================

def top_energy():

    energy = df[
        df["parameter"] == "Energy"
    ]

    ranking = (
        energy.groupby("lokasi")["nilai"]
        .mean()
        .sort_values()
    )

    print("\n===== TOP 5 HEMAT ENERGI =====")

    for i, (gedung, nilai) in enumerate(
        ranking.head(5).items(),
        start=1
    ):
        print(
            f"{i}. {gedung} "
            f"({nilai:.2f} kWh)"
        )

# ==========================================
# TOP WATER
# ==========================================

def top_water():

    water = df[
        df["parameter"] == "Water"
    ]

    ranking = (
        water.groupby("lokasi")["nilai"]
        .mean()
        .sort_values()
    )

    print("\n===== TOP 5 PENGGUNAAN AIR TERENDAH =====")

    for i, (gedung, nilai) in enumerate(
        ranking.head(5).items(),
        start=1
    ):
        print(
            f"{i}. {gedung} "
            f"({nilai:.2f} L)"
        )

# ==========================================
# GRAFIK SUSTAINABILITY
# ==========================================

def grafik_sustainability():

    pivot = hitung_index()

    pivot["Sustainability_Index"] \
        .sort_values() \
        .plot(
            kind="barh",
            figsize=(10,6)
        )

    plt.title(
        "Sustainability Index per Gedung"
    )
    plt.xlabel("Score")
    plt.tight_layout()
    plt.show()

# ==========================================
# GRAFIK TREN
# ==========================================

def grafik_tren():

    parameter = input(
        "\nMasukkan parameter "
        "(Energy/Water/CO2/Waste): "
    )

    data = df[
        df["parameter"] == parameter
    ]

    if data.empty:
        print("Parameter tidak ditemukan.")
        return

    trend = (
        data.groupby("tanggal")["nilai"]
        .mean()
    )

    plt.figure(figsize=(12,6))
    plt.plot(
        trend.index,
        trend.values,
        marker="o"
    )

    plt.title(f"Trend {parameter}")
    plt.xlabel("Tanggal")
    plt.ylabel("Nilai")
    plt.xticks(rotation=45)

    plt.tight_layout()
    plt.show()

# ==========================================
# EXPORT REPORT
# ==========================================

def export_report():

    now = datetime.now()

    filename = "sustainability_report.txt"

    with open(
        filename,
        "w",
        encoding="utf-8"
    ) as f:

        f.write(
            "SUSTAINABLE CAMPUS BUILDING REPORT\n"
        )
        f.write("=" * 60 + "\n")

        f.write(
            f"Generated : "
            f"{now.strftime('%d-%m-%Y %H:%M:%S')}\n\n"
        )

        for p in df["parameter"].unique():

            data = df[
                df["parameter"] == p
            ]["nilai"]

            f.write(
                f"\nParameter : {p}\n"
            )

            f.write(
                f"Mean : "
                f"{data.mean():.2f}\n"
            )

            f.write(
                f"Max  : "
                f"{data.max():.2f}\n"
            )

            f.write(
                f"Min  : "
                f"{data.min():.2f}\n"
            )

            f.write(
                f"Std  : "
                f"{data.std():.2f}\n"
            )

        ranking = (
            hitung_index()
            .sort_values(
                by="Sustainability_Index",
                ascending=False
            )
        )

        f.write(
            "\n\nTOP 10 SUSTAINABLE BUILDINGS\n"
        )

        f.write(
            "=" * 35 + "\n"
        )

        for i, (
            nama,
            row
        ) in enumerate(
            ranking.head(10).iterrows(),
            start=1
        ):

            f.write(
                f"{i}. {nama} "
                f"({row['Sustainability_Index']:.2f})\n"
            )

    print(
        f"\nReport berhasil disimpan "
        f"sebagai '{filename}'"
    )

# ==========================================
# MENU
# ==========================================

while True:

    print("\n")
    print("=" * 60)
    print("SUSTAINABLE CAMPUS BUILDING ANALYSIS SYSTEM")
    print("=" * 60)

    print("1. Tampilkan Data")
    print("2. Statistik Parameter")
    print("3. Cari Gedung")
    print("4. Analisis Gedung")
    print("5. Ranking Sustainability")
    print("6. Top 5 Hemat Energi")
    print("7. Top 5 Penggunaan Air Terendah")
    print("8. Grafik Sustainability")
    print("9. Grafik Tren Parameter")
    print("10. Export Report")
    print("11. Exit")

    pilihan = input("\nPilih menu : ")

    if pilihan == "1":
        tampilkan_data()

    elif pilihan == "2":
        statistik_parameter()

    elif pilihan == "3":
        cari_gedung()

    elif pilihan == "4":
        analisis_gedung()

    elif pilihan == "5":
        sustainability_ranking()

    elif pilihan == "6":
        top_energy()

    elif pilihan == "7":
        top_water()

    elif pilihan == "8":
        grafik_sustainability()

    elif pilihan == "9":
        grafik_tren()

    elif pilihan == "10":
        export_report()

    elif pilihan == "11":
        print("\nTerima kasih.")
        break

    else:
        print("Pilihan tidak valid!")