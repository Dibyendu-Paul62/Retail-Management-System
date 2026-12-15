<div align="center">

# 🛒 Retail Business Management System

**Smart Bazar: a desktop billing, inventory and staff management application**

![Python](https://img.shields.io/badge/Python-3.8+-3776AB?logo=python&logoColor=white)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-orange)
![SQLite](https://img.shields.io/badge/Database-SQLite3-003B57?logo=sqlite&logoColor=white)
![Project](https://img.shields.io/badge/Project-Diploma%20Minor%202025-success)

[Features](#-features) • [Screenshots](#-screenshots) • [Installation](#-installation) • [Workflow](#-workflow) • [Team](#-team)

</div>

---

## 📖 Overview

Manual billing and stock keeping are slow and error-prone. This application brings billing, inventory, employee records and bill history into one local desktop system, with separate workspaces for **employees** and **administrators**. It is aimed at small and medium retail stores.

## ✨ Features

| Module | Capabilities |
|---|---|
| 🧾 **Billing** | Category-wise product selection, live stock display, cart, total, bill generation, stock deduction, bill search |
| 📦 **Inventory** | Search, add, update and delete products |
| 👥 **Employees** | Search, add, update and delete staff records |
| 🗂️ **Invoices** | Search, view and delete past bills |
| 🔐 **Access** | ID and password login; admin area restricted to the Admin role |
| ℹ️ **About Us** | Store information and links |

## 📸 Screenshots

### Home
![Home](screenshots/home.png)

| Employee Login | Billing |
|:---:|:---:|
| ![Login](screenshots/employee-login.png) | ![Billing](screenshots/billing.png) |
| **Admin Dashboard** | **Inventory** |
| ![Admin](screenshots/admin-dashboard.png) | ![Inventory](screenshots/inventory.png) |

<details>
<summary><b>About Us window</b></summary>

![About Us](screenshots/about-us.png)

</details>

## 🔄 Workflow

```mermaid
flowchart LR
    A([Start]) --> B{Login as}
    B -->|Employee| C[Enter customer details]
    C --> D[Add products to cart]
    D --> E[Generate bill]
    E --> F[(SQLite database)]
    B -->|Admin| G[Admin dashboard]
    G --> H[Inventory]
    G --> I[Employees]
    G --> J[Invoices]
    H & I & J --> F
```

## 🧰 Tech Stack

- **Language:** Python 3
- **GUI:** Tkinter and ttk
- **Database:** SQLite3
- **Image handling:** Pillow
- **Tools:** Visual Studio Code, Windows 10/11

## 🚀 Installation

**Requirements:** Python 3.8 or higher with Tkinter, and a display of at least 1366 × 768. For the intended look, install the fonts in `fonts/`.

```bash
git clone https://github.com/Dibyendu-Paul62/Retail-Management-System.git
cd Retail-Management-System
pip install pillow
python main.py
```

Run it from the project root, as file paths are relative.

**Demo admin account:** ID `EMP0000`, password `admin1` (local demonstration only).

## 📁 Project Structure

```
├── main.py          # Entry point
├── employee.py      # Employee login and billing
├── admin.py         # Inventory, employees and invoices
├── about_us.py      # About Us window
├── Database/        # store.db (SQLite)
├── images/          # UI assets
├── screenshots/     # README images
└── fonts/           # Poppins and Podkova
```

## 🗄️ Database

| Table | Stores |
|---|---|
| `employee` | ID, name, contact, address, Aadhaar, password, role |
| `raw_inventory` | Product, category, stock, MRP, cost price, vendor phone |
| `bill` | Bill number, date, customer details, bill text |

## ⚠️ Known Limitations

- Passwords and Aadhaar numbers are stored in plain text. Use dummy data only.
- Adding the same product more than once can exceed available stock and make it negative.
- Logging out from the Inventory screen does not close that window.
- Bill numbers are random and not checked for duplicates before saving.
- The window size is fixed.

## 🔮 Roadmap

- [ ] Cumulative stock validation and password hashing
- [ ] Low-stock alerts
- [ ] Customer and supplier management
- [ ] Sales reports and printable invoices
- [ ] Barcode scanning
- [ ] Online billing and cloud integration

## 👨‍💻 Team

Diploma in Computer Science & Technology, 4th Semester (2025), **Kalna Polytechnic**

| | |
|---|---|
| Nirjhar Roy Chowdhury | Subhadip Jash |
| Dibyendu Paul | Barsha Pramanik |
| Rajesh Paswan | Pritam Debnath |
| Dipayan Kundu | Megha Dey |

**Project Guide:** Prof. Shibu Das

## 🙏 Acknowledgements

Thanks to Prof. Shibu Das, Head of Department Panchugopal Roy, and the Principal of Kalna Polytechnic for their guidance and support.

## 📚 References

[Python](https://www.python.org) • [TkDocs](https://tkdocs.com) • [SQLite](https://www.sqlite.org/docs.html) • [VS Code](https://code.visualstudio.com/docs)

---

*An academic project themed on Reliance Smart Bazaar, Durgapur. Not an official Reliance Retail product.*
