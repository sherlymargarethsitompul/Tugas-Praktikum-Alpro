import interest
import display

def main():
    print("=== Program Kalkulator Bunga Tabungan ===")
    
    principal = float(input("Masukkan saldo awal (contoh: 80000): "))
    rate = float(input("Masukkan bunga mejemuk/tahunan (misal 5% -> 0.05): "))
    years = float(input("Masukkan lama menabung (tahun): "))
    
    # Menghitung nilai bunga majemuk dan sederhana
    ci = interest.compound_interest(principal, rate, years)
    si = interest.simple_interest(principal, rate, years)
    
    # Menampilkan hasil
    display.print_result(principal, rate, years, ci, si)

if __name__ == "__main__":
    main()