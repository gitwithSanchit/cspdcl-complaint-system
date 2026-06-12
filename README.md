# ⚡ CSPDCL Smart Complaint Management System

A full-stack complaint management platform built for Chhattisgarh State Power Distribution Company (CSPDCL), enabling citizens to file electricity-related complaints, staff to resolve them, and admins to manage the entire workflow — with AI-powered automatic categorization and priority detection.

---

## 🎯 Problem Statement

CSPDCL receives hundreds of complaints daily — power outages, billing issues, meter faults, and new connection requests. Manual handling leads to slow response times, no real-time tracking for citizens, and no automatic prioritization for urgent issues (e.g., sparking wires, transformer fires). This system digitizes and automates the entire complaint lifecycle.

---

## ✨ Features

### Citizen Portal
- Register and log in securely (JWT authentication)
- File complaints with title, description, and address
- Real-time complaint status tracking
- Automatic AI-based categorization and priority detection

### Staff Portal
- View complaints assigned by admin
- Update complaint status (Pending → In Progress → Resolved → Closed)
- Add remarks on status changes
- View complete complaint history/audit trail

### Admin Portal
- Live dashboard with complaint statistics (total, pending, in-progress, resolved, closed)
- View and filter all complaints by status
- Assign complaints to available staff (dynamically loaded)
- Full visibility into complaint history

### 🤖 AI Module (Smart Categorization)
- Built with **scikit-learn** (TF-IDF + Logistic Regression)
- Automatically classifies complaints into categories: `POWER_OUTAGE`, `HIGH_BILL`, `METER_ISSUE`, `NEW_CONNECTION`, `OTHER`
- Automatically assigns priority: `HIGH`, `MEDIUM`, `LOW` based on complaint description
- Detects urgency keywords (fire, sparking, smoke, hospital, emergency) regardless of category
- Falls back to keyword-matching if ML models are unavailable

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Backend | Java 21, Spring Boot 3.3.5, Spring Security (JWT) |
| AI Module | Python, Flask, scikit-learn, pandas |
| Frontend | HTML, CSS, JavaScript (Vanilla) |
| Database | PostgreSQL |
| Build Tool | Maven |

---

## 📁 Project Structure

```
cspdcl-complaint-system/
├── complaint-system/     # Spring Boot backend
│   └── src/main/java/com/cspdcl/complaint_system/
│       ├── entity/        # JPA entities (User, Complaint, ComplaintHistory)
│       ├── repository/    # Spring Data JPA repositories
│       ├── dto/            # Request/response DTOs
│       ├── service/        # Business logic
│       ├── controller/     # REST API endpoints
│       ├── security/        # JWT authentication & authorization
│       └── config/          # App configuration (RestTemplate, CORS)
├── ai-module/             # Python Flask AI service
│   ├── app.py              # Flask API serving the ML models
│   ├── train_model.py       # Model training script
│   ├── train_data.csv        # Labeled training dataset
│   ├── category_model.pkl    # Trained category classifier
│   └── priority_model.pkl     # Trained priority classifier
└── frontend/               # Static HTML/CSS/JS frontend
    ├── login.html            # Login & registration
    ├── citizen.html           # Citizen portal
    ├── staff.html              # Staff portal
    └── admin.html               # Admin dashboard
```

---

## 🚀 Setup & Running Locally

### Prerequisites
- Java 21
- Python 3.10+
- PostgreSQL
- Maven (or use the included `mvnw`)

### 1. Database Setup
Create a PostgreSQL database named `cspdcl_db` and run the schema SQL (tables: `users`, `complaints`, `complaint_history`).

### 2. Backend (Spring Boot)
```bash
cd complaint-system
# Configure DB credentials via environment variables (or edit application.properties defaults)
set DB_USERNAME=postgres
set DB_PASSWORD=your_password
./mvnw spring-boot:run
```
Runs on `http://localhost:8080`

### 3. AI Module (Python Flask)
```bash
cd ai-module
pip install flask scikit-learn pandas joblib
python train_model.py   # trains and saves models (one-time)
python app.py
```
Runs on `http://localhost:5000`

### 4. Frontend
Open `frontend/login.html` directly in your browser.

---

## 🔄 Workflow

1. Citizen registers/logs in and files a complaint
2. Backend calls the Python AI module → automatically assigns category + priority
3. Admin views the complaint on the dashboard and assigns it to staff
4. Staff updates the status as work progresses (with remarks)
5. Citizen sees real-time status updates
6. Full history of status changes is tracked for auditing

---

## 🧠 AI Model Details

The AI module uses two independent **TF-IDF + Logistic Regression** pipelines trained on a labeled dataset of complaint descriptions:

- **Category Model**: Classifies complaint text into one of 5 categories based on learned word patterns
- **Priority Model**: Detects urgency level by recognizing danger-related language (fire, sparking, smoke, medical emergencies) across all complaint types

Both models are trained via `train_model.py` and persisted as `.pkl` files using `joblib`, then loaded by the Flask API at startup.

---

## 👤 Author

**Sanchit Gupta**  
