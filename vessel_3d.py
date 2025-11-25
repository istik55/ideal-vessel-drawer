import numpy as np
from stl import mesh
import math

def generate_vessel_3d(length=50, diameter=5, angle=20, points=200, segments=20):
    """
    İdealize 3D damar tüpü STL oluşturur.
    length: damar uzunluğu (mm)
    diameter: iç çap (mm)
    angle: eğim açısı (derece)
    points: merkez hattındaki nokta sayısı
    segments: tüpün çevresel çözünürlüğü
    """

    # Açıyı radyana çevir
    theta = math.radians(angle)

    # Merkez hattı (x,y,z)
    x_center = np.linspace(0, length, points)
    y_center = np.tan(theta) * x_center
    z_center = np.zeros(points)

    # Yarıçap
    r = diameter / 2

    # Tüp oluşturmak için açı aralığı
    angles = np.linspace(0, 2*np.pi, segments)

    vertices = []
    faces = []

    # Tüp yüzeyini oluştur
    for i in range(points):
        for ang in angles:
            # Her merkez noktasına dairesel kesit ekle
            x = x_center[i]
            y = y_center[i] + r * np.cos(ang)
            z = z_center[i] + r * np.sin(ang)
            vertices.append([x, y, z])

    vertices = np.array(vertices)

    # Yüzleri oluştur (her iki segment arasında dörtgen → iki üçgen)
    for i in range(points-1):
        for j in range(segments-1):
            p1 = i*segments + j
            p2 = p1 + 1
            p3 = (i+1)*segments + j
            p4 = p3 + 1

            faces.append([p1, p2, p3])
            faces.append([p2, p4, p3])

    # STL mesh oluştur
    vessel_mesh = mesh.Mesh(np.zeros(len(faces), dtype=mesh.Mesh.dtype))
    for i, f in enumerate(faces):
        for j in range(3):
            vessel_mesh.vectors[i][j] = vertices[f[j], :]

    # Dosyayı kaydet
    vessel_mesh.save("vessel_3d.stl")
    print("STL dosyası kaydedildi → vessel_3d.stl")


if __name__ == "__main__":
    print("3D Damar STL Oluşturucu")

    L = float(input("Damar uzunluğu (mm): "))
    D = float(input("Damar iç çapı (mm): "))
    A = float(input("Açı (derece): "))

    generate_vessel_3d(L, D, A)
