# 🧾 EDI Document Parser — FastAPI + Python

This project provides a **RESTful API service to upload and parse EDI (X12) documents** using FastAPI. It currently supports the following transaction sets:

- **850** — Purchase Order  
- **846** — Inventory Inquiry/Advice  
- **810** — Invoice  
- **856** — Advance Ship Notice (ASN)

---

## 🚀 Features

✅ Upload `.edi` files via API  
✅ Parse and extract structured data from X12 documents  
✅ Modular, clean parser design for each transaction type  
✅ Easily extendable for more X12 documents (e.g., 997, 940, etc.)  
✅ Lightweight and easy to deploy

---

## 🛠 Tech Stack

| Tool         | Purpose                            |
|--------------|------------------------------------|
| **FastAPI**  | REST API framework                 |
| **Python**   | Core language for parsing and logic |
| **Uvicorn**  | ASGI server for FastAPI             |
| **Multipart**| Handles file uploads               |
