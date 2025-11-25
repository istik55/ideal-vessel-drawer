# 🩸 Ideal Vessel Drawer (2D + 3D STL Generator)

This project generates **idealized blood vessel geometry** in both **2D (for visualization)** and **3D (for STL export)**.  
It is designed for biomedical engineering students and researchers working with:

- **3D Slicer**
- **OpenFOAM CFD simulations**
- **CT/MRA vascular modeling**
- **Custom catheter design studies**
- **Computational anatomy**

---

## 🚀 Features

### ✔ 2D Vessel Drawer (`vessel_drawer.py`)
- Generates an idealized vessel using:
  - Length (mm)
  - Diameter (mm)
  - Angle (degrees)
- Visualizes upper/lower vessel walls using Matplotlib.

### ✔ 3D STL Vessel Generator (`vessel_3d.py`)
- Creates a 3D cylindrical vessel aligned to a rotated centerline.
- Outputs **vessel_3d.stl**, compatible with:
  - 3D Slicer  
  - FreeCAD  
  - Blender  
  - OpenFOAM meshing  
- Adjustable resolution (cross-section + length density).

---

## 📦 Installation

### 1) Create virtual environment (recommended)




### 2) Install dependencies



---

## ▶️ Usage

### 🖼 2D Vessel Plot

The STL file will be saved as:


---

## 🧪 Example Input


---

## 🧵 File Structure


---

## 👩‍💻 Developer
**Melek ıstık**
Biomedical Engineering

---

## 📘 Future Features (Planned)
- S-shaped curved vessels  
- Multi-branch arterial trees  
- Catheter geometry generator  
- Automatic FreeCAD export  
- STL → OpenFOAM mesh pipeline  

