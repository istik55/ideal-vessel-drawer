import numpy as np
import matplotlib.pyplot as plt

def draw_vessel(length=50, diameter=5, angle=20):
    """
    Idealize bir damar segmenti çizer.
    length  : damarın uzunluğu (mm)
    diameter: iç çap (mm)
    angle   : eğim açısı (derece)
    """

    # Açıyı radyana çevir
    theta = np.radians(angle)

    # Damarın merkez hattı (orta çizgi)
    x_center = np.linspace(0, length, 200)
    y_center = np.tan(theta) * x_center

    # Üst ve alt damar duvarlarını oluştur (yarıçap = diameter/2)
    r = diameter / 2
    x_upper = x_center
    y_upper = y_center + r

    x_lower = x_center
    y_lower = y_center - r

    # Çizim
    plt.figure(figsize=(8, 4))
    plt.plot(x_center, y_center, '--', color='gray', label='Merkez hattı')
    plt.plot(x_upper, y_upper, color='red', label='Damar duvarı (üst)')
    plt.plot(x_lower, y_lower, color='red', label='Damar duvarı (alt)')

    plt.title(f"İdealize Damar (Uzunluk={length} mm, Çap={diameter} mm, Açı={angle}°)")
    plt.xlabel("Uzunluk (mm)")
    plt.ylabel("Yükseklik (mm)")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()


# Terminalden doğrudan çalıştırma
if __name__ == "__main__":
    print("İdealize damar çizim aracı")
    L = float(input("Damar uzunluğu (mm): "))
    D = float(input("Damar iç çapı (mm): "))
    A = float(input("Açı (derece): "))
    draw_vessel(L, D, A)
