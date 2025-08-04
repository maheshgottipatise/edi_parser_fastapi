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

| Tool       | Purpose                            |
|------------|------------------------------------|
| **FastAPI** | REST API framework                 |
| **Python** | Core language for parsing and logic |
| **Uvicorn** | ASGI server for FastAPI             |
| **Multipart** | Handles file upload               |

---

## 🗂 Project Structure

fastapi_edi_parser/
├── app/
│ ├── main.py # FastAPI app and routes
│ ├── utils.py # Utility to detect transaction type
│ ├── parsers/ # Folder for EDI transaction parsers
│ │ ├── base.py
│ │ ├── edi_850.py
│ │ ├── edi_846.py
│ │ ├── edi_810.py
│ │ └── edi_856.py
├── requirements.txt
├── README.md

yaml
Copy
Edit

---

## 📦 API Endpoints

### Upload and Parse EDI File

POST /upload/

cpp
Copy
Edit

**Request**:  
- `multipart/form-data` with EDI file (`.edi`)

**Response**:
```json
[
  {
    "po_number": "123456",
    "date": "20250801",
    "ship_to": "Warehouse A",
    "items": [
      {
        "line_number": "1",
        "quantity": "100",
        "unit_price": "10.00",
        "product_id": "ABC123"
      }
    ]
  }
]
📥 Sample cURL Request
bash
Copy
Edit
curl -X POST http://localhost:8000/upload/ \
  -F "file=@./sample_850.edi"
📄 Supported Transaction Types
Code	Name
850	Purchase Order
846	Inventory Inquiry/Advice
810	Invoice
856	Advance Ship Notice (ASN)

If an unsupported transaction type is uploaded, the API will respond with a 400 Bad Request.

🧪 Running Locally
1. Install dependencies
bash
Copy
Edit
pip install -r requirements.txt
2. Start the FastAPI server
bash
Copy
Edit
uvicorn app.main:app --reload
3. Access the Swagger UI
Visit http://localhost:8000/docs for API testing and documentation.

🧠 How It Works
Upload EDI file via /upload/

App auto-detects transaction type via ST*<code> segment

Parser extracts data into structured JSON

Response returned for immediate use or storage

➕ Extending the Project
To add support for a new transaction type (e.g., 997):

Create edi_997.py inside parsers/

Define a parse(content: str) function

Update the logic in main.py to route to the new parser
