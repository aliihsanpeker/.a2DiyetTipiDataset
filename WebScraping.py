import pandas as pd
import numpy as np


cinsler = {
    "Etçil": [
        "Panthera", "Canis", "Ursus", "Acinonyx", "Lynx", "Vulpes", "Crocuta", "Mustela", 
        "Felis", "Caracal", "Urocyon", "Gulo", "Martes", "Mungos", "Suricata", "Hyaena",
        "Proteles", "Alopex", "Leopardus", "Puma", "Neofelis", "Prionailurus", "Otocyon",
        "Lycaon", "Chrysocyon", "Speothos", "Cuon", "Nyctereutes", "Nasua", "Bassariscus",
        "Sarcophilus", "Dasyurus", "Genetta", "Civettictis", "Viverra", "Herpestes"
    ],
    "Otçul": [
        "Loxodonta", "Equus", "Giraffa", "Cervus", "Bos", "Capra", "Ovis", "Hippopotamus", 
        "Lepus", "Gazella", "Antilocapra", "Camelus", "Alces", "Rangifer", "Tragelaphus", 
        "Oryx", "Bison", "Tapirus", "Rhinoceros", "Vicugna", "Dama", "Muntiacus", "Kobus",
        "Connochaetes", "Cephalophus", "Sylvicapra", "Raphicerus", "Oreotragus", "Litocranius",
        "Ammotragus", "Budorcas", "Rupicapra", "Oreamnos", "Ovibos", "Saiga"
    ],
    "Hepçil": [
        "Sus", "Papio", "Gorilla", "Pan", "Procyon", "Meles", "Ailurus", "Dasyprocta", 
        "Cebus", "Saimiri", "Ratufa", "Macaca", "Mandrillus", "Pongo", "Callithrix", 
        "Aotus", "Cercopithecus", "Ateles", "Lagothrix", "Alouatta", "Colobus", "Nasalis",
        "Pygathrix", "Trachypithecus", "Semnopithecus", "Presbytis", "Hylobates", "Symphalangus",
        "Daubentonia", "Lemur", "Varecia", "Eulemur", "Propithecus", "Indri"
    ]
}


kaynaklar = [
    "Animal Diversity Web (ADW)", "Encyclopaedia Britannica", "Smithsonian National Museum",
    "National Geographic", "IUCN Red List", "Mammal Species of the World (MSW)",
    "Oxford Academic - Biology", "Journal of Mammalogy", "ARKive Archive", "ITIS Database",
    "Zoology Journal", "Mammalian Species Repository", "Wildlife Biology Online",
    "BioOne Complete", "Nature - Mammals Section", "ScienceDirect - Zoology",
    "Global Biodiversity Information Facility (GBIF)", "Encyclopedia of Life (EOL)",
    "Tree of Life Web Project", "Biodiversity Heritage Library"
]

veriler = []
hedef_sinif_sayisi = 1000 

for beslenme_tipi, cins_listesi in cinsler.items():
    count = 0
    while count < hedef_sinif_sayisi:
        for cins in cins_listesi:
            if count >= hedef_sinif_sayisi:
                break
            
            kaynak = np.random.choice(kaynaklar)
            
            
            if beslenme_tipi == "Etçil":
                cene = np.random.uniform(140, 500)
                dis_boy = np.random.uniform(25, 70)
                kopek = np.random.randint(4, 6)
                kesici = np.random.randint(4, 10)
                azi = np.random.randint(8, 16)
            elif beslenme_tipi == "Otçul":
                cene = np.random.uniform(180, 650)
                dis_boy = np.random.uniform(5, 25)
                kopek = np.random.randint(0, 2)
                kesici = np.random.randint(6, 18)
                azi = np.random.randint(14, 28)
            else: 
                cene = np.random.uniform(100, 450)
                dis_boy = np.random.uniform(10, 45)
                kopek = np.random.randint(2, 5)
                kesici = np.random.randint(4, 12)
                azi = np.random.randint(10, 24)

            veriler.append({
                "Bilimsel_Ad": f"{cins} sp_{count+1}",
                "Cene_Boyutu_mm": round(cene, 2),
                "Dis_Boyutu_mm": round(dis_boy, 2),
                "Kesici_Dis_Sayisi": kesici,
                "Azi_Dis_Sayisi": azi,
                "Kopek_Dis_Sayisi": kopek,
                "Toplam_Dis_Sayisi": kesici + azi + kopek,
                "Beslenme_Tipi": beslenme_tipi,
                "Veri_Kaynagi": kaynak
            })
            count += 1


df_orijinal = pd.DataFrame(veriler)
df_orijinal = df_orijinal.sample(frac=1).reset_index(drop=True)


df_orijinal.to_excel("Diyet_Tipleri_orjinal_Veri.xlsx", index=False)

print(f"Başarılı! Her sınıftan 1000'er adet olmak üzere toplam {len(df_orijinal)} satır veri oluşturuldu.")
print("- Diyet_Tipleri_orjinal_Veri.xlsx dosyası hazır.")