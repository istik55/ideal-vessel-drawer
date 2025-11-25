# 🩸 Ideal Vessel Drawer  
### 2D Dam ar Çizimi + 3D STL Damar Modeli Üretimi

Bu proje, idealize edilmiş bir damar geometrisini hem **2D** olarak görsel şekilde oluşturmayı, hem de **3D STL formatında damar tüpü üretmeyi** sağlar.  
Amaç; 3D Slicer, FreeCAD, Blender veya CFD (OpenFOAM) gibi yazılımlara aktarılabilir **ideal, temiz ve parametrik bir damar modeli** elde etmektir.

---

## 🚀 Özellikler

### ✔ 2D Damar Çizim Aracı (`vessel_drawer.py`)
- Damar **uzunluğu (mm)**  
- **İç çap (mm)**  
- **Açı (derece)**  
parametrelerine göre 2D damar kesiti çizer.

### ✔ 3D STL Damar Üretici (`vessel_3d.py`)
- Aynı parametrelerle **3D tüp damar modeli** üretir.
- Çıktı: `vessel_3d.stl`
- STL dosyası şu yazılımlarla uyumludur:
  - **3D Slicer**
  - **FreeCAD**
  - **Blender**
  - **OpenFOAM (mesh dönüşümü için)**

---

## 📦 Kurulum

### 1) Sanal ortam oluştur (önerilir)

```bash
python3 -m venv venv
source venv/bin/activate
2) Gerekli paketleri yükle
pip install -r requirements.txt


▶️ Kullanım
🔹 2D Damar Çizimi
python3 vessel_drawer.py
Terminal sizden:

Damar uzunluğu

İç çap

Açı

değerlerini ister → grafik olarak gösterir.

🔹 3D STL Damar Oluşturma
python3 vessel_3d.py

Çalıştırdıktan sonra aynı 3 parametreyi girersiniz ve proje şu dosyayı üretir:
vessel_3d.stl
📁 Proje Yapısı
ideal-vessel-drawer/
│── vessel_drawer.py        # 2D damar çizici
│── vessel_3d.py            # 3D STL damar üretici
│── requirements.txt        # Kütüphaneler
│── README.md               # Bu belge
└── venv/                   # Sanal ortam (GitHub'a dahil edilmez)


🔧 Kullanılan Teknolojiler

Python 3.12+

Matplotlib

NumPy

numpy-stl (STL üretimi)

3D Slicer / FreeCAD uyumluluğu

🧪 Örnek Parametreler
Uzunluk : 50 mm  
İç Çap  : 5 mm  
Açı     : 20°

Bu parametre ile hafif eğimli bir arter modeli oluşur.

🎯 Gelecek Özellikler (Planlanan)

S-şekilli ve kıvrımlı damar oluşumu

Bifurkasyon (dallanmış arter) modeli

Kateter geometrisi ekleme

STL → OpenFOAM mesh pipeline

Dış damar duvarı ve lumen ayrımı


👩‍💻 Geliştirici

Melek Iştık
Biomedical Engineering Student

