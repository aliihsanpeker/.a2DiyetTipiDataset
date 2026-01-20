import pandas as pd
from sklearn.model_selection import cross_val_predict, KFold
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score, precision_recall_fscore_support
from sklearn.ensemble import RandomForestClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.naive_bayes import GaussianNB


try:
    df = pd.read_excel("Diyet_Tipleri_verisi.xlsx")
    X = df.drop('Beslenme_Tipi', axis=1) 
    y = df['Beslenme_Tipi'] 
except FileNotFoundError:
    print("Hata: 'xxx_verisi.xlsx' bulunamadı. Lütfen önce veri temizleme adımını yapın.")
    exit()


kf = KFold(n_splits=10, shuffle=True, random_state=42)


modeller = {
    "Naive Bayes": GaussianNB(),
    "Random Forest": RandomForestClassifier(n_estimators=100, random_state=42),
    "kNN": KNeighborsClassifier(n_neighbors=5)
}

print("\n" + "="*50)
print("   VERİ MADENCİLİĞİ FİNAL ÖDEVİ ANALİZ SONUÇLARI   ")
print("="*50 + "\n")


for isim, model in modeller.items():
   
    y_pred = cross_val_predict(model, X, y, cv=kf)
    
    
    acc = accuracy_score(y, y_pred)
    prec, rec, f1, _ = precision_recall_fscore_support(y, y_pred, average='weighted')
    cm = confusion_matrix(y, y_pred)
    
   
    print(f"--- {isim.upper()} ALGORİTMASI SONUÇLARI ---")
    print(f"Doğruluk (Accuracy) : %{acc*100:.2f}")
    print(f"Kesinlik (Precision): %{prec*100:.2f}")
    print(f"Duyarlılık (Recall) : %{rec*100:.2f}")
    print(f"F1-Skor            : %{f1*100:.2f}")
    
    print("\nKarmaşıklık Matrisi (Confusion Matrix):")
   
    cm_df = pd.DataFrame(cm, 
                         index=['Gerçek_Sınıf_1', 'Gerçek_Sınıf_2', 'Gerçek_Sınıf_3'], 
                         columns=['Tahmin_Sınıf_1', 'Tahmin_Sınıf_2', 'Tahmin_Sınıf_3'])
    print(cm_df)
    print("\n" + "-"*40 + "\n")

print("Analiz Başarıyla Tamamlandı. Lütfen sonuçları raporunuza aktarınız.")