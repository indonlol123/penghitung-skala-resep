"""CLI Python penghitung skala resep: ubah takaran bahan mengikuti jumlah porsi baru."""
import argparse
def skala(bahan,porsi_awal,porsi_baru):
    faktor=porsi_baru/porsi_awal
    hasil=[]
    for b in bahan:
        nama,jml=b.rsplit(":",1); hasil.append((nama,float(jml)*faktor))
    return hasil
def main():
    p=argparse.ArgumentParser(description="Skala resep"); p.add_argument("awal",type=int); p.add_argument("baru",type=int); p.add_argument("bahan",nargs="+",help="nama:jumlah"); a=p.parse_args()
    for n,j in skala(a.bahan,a.awal,a.baru): print(f"{n}: {j:g}")
if __name__=="__main__": main()
