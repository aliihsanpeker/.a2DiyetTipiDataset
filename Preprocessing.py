import pandas as pd
from sklearn.preprocessing import LabelEncoder


df = pd.read_excel("Diyet_Tipleri_orjinal_Veri.xlsx")


df_analiz = df.drop(['Bilimsel_Ad', 'Veri_Kaynagi'], axis=1)


# Etçil, Otçul, Hepçil -> 0, 1, 2 şeklinde kodlanır
le = LabelEncoder()
df_analiz['Beslenme_Tipi'] = le.fit_transform(df_analiz['Beslenme_Tipi'])


df_analiz.to_excel("Diyet_Tipleri_verisi.xlsx", index=False)