# Student Grade & Statistics Management Desktop Application (`Lycee Ibn Rachik`)

A desktop application built with **Python 3, PyQt5, NumPy, Pickle, and Qt Designer** for managing student records (`eleve.dat`) at *Lycée Ibn Rachik*. The interface supports initializing the binary student file, registering students with input validation (4-digit numeric ID, alphabetic full name, grade average in $[0, 20]$, city selection, and gender), displaying all records in a table widget, filtering admitted students ($\text{moyenne} \ge 10$), ranking students by average (`Classement concours`), and computing class-wide grade statistics (`Statistiques`).

---

## Project Structure

* **`interface.ui`** — Qt Designer XML layout defining the main form (`Form`) with inputs (`a1` for ID, `a2` for full name, `a3` for average, `r1`/`r2` for gender, `cb` for city), action buttons (`b1`–`b7`), records table (`tw`), and summary list (`lw`).
* **`Interface_2.py`** — Main Python application loading `interface.ui` and implementing `cree()`, `ajouter()`, `affiche()`, `admis()`, `classement()`, `statistiques()`, and `clear()`.
* **`phrases_2.txt`** — Draft text copy of the Python implementation.
* **`README.md`** — Project documentation.

---

## Prerequisites & Usage

1. Install **Python 3**, **PyQt5**, and **NumPy**:
   ```bash
   pip install PyQt5 numpy
   ```
2. Place `interface.ui` and `Interface_2.py` in the same directory.
3. Run the application:
   ```bash
   python Interface_2.py
   ```
4. Click **Creation fichier eleves.dat** (`b5`) to initialize `eleve.dat`, fill in student details and click **Ajouter** (`b1`), then use **Affichage des éleves** (`b3`), **Liste admis** (`b4`), **Classement concours** (`b6`), or **Statistiques** (`b7`).
