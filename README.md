# 🏥 Patient Management System API

A lightweight REST API built with **FastAPI** and **Pydantic v2** for managing patient records. Patient data is stored in a local JSON file, and each record automatically gets a computed **BMI** and a **weight verdict** (Underweight / Normal weight / Overweight / Obese).

## ✨ Features

- Full CRUD for patient records (create, read, update, delete)
- Automatic **BMI** and **verdict** calculation using Pydantic `@computed_field`
- Sort patients by `height`, `weight`, or `bmi` (ascending or descending)
- Request validation with clear error messages (400 / 404 / 422)
- Auto-generated interactive docs via Swagger UI and ReDoc
- CORS middleware imported and ready to configure

## 🧰 Tech Stack

- Python 3.9+
- [FastAPI](https://fastapi.tiangolo.com/)
- [Pydantic v2](https://docs.pydantic.dev/)
- [Uvicorn](https://www.uvicorn.org/) (ASGI server)

## 📁 Project Structure

```
.
├── main.py          # FastAPI app, models, and all endpoints
├── patient.json     # JSON "database" of patient records
└── README.md
```

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/iamrahuldey00007/<Hospital-Management-System>.git
cd <Hospital-Management-System>
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install fastapi "uvicorn[standard]" pydantic
```

### 4. Run the server

```bash
uvicorn main:app --reload
```

The API will be live at **http://127.0.0.1:8000**

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## 📡 API Endpoints

| Method   | Endpoint               | Description                                   |
|----------|------------------------|-----------------------------------------------|
| `GET`    | `/`                    | Welcome message                               |
| `GET`    | `/about`               | Overview of the API and its endpoints         |
| `GET`    | `/view`                | View all patient records                      |
| `GET`    | `/view/{patient_id}`   | View a single patient by ID                   |
| `GET`    | `/sort`                | Sort patients by `height`, `weight`, or `bmi` |
| `POST`   | `/create`              | Create a new patient record                   |
| `PUT`    | `/edit/{patient_id}`   | Partially update an existing patient          |
| `DELETE` | `/delete/{patient_id}` | Delete a patient record                       |

### Sorting

```
GET /sort?sort_by=bmi&order=desc
```

| Parameter | Required | Values                      | Default |
|-----------|----------|-----------------------------|---------|
| `sort_by` | Yes      | `height`, `weight`, `bmi`   | —       |
| `order`   | No       | `asc`, `desc`               | `asc`   |

### Create a patient

`POST /create`

```json
{
  "id": "P014",
  "name": "John Doe",
  "city": "New York",
  "age": 30,
  "gender": "male",
  "height": 1.75,
  "weight": 70.5
}
```

`bmi` and `verdict` are computed automatically — do not send them.

**Response:** `201 Created`

```json
{ "message": "Patient created successfully" }
```

### Update a patient

`PUT /edit/P014` — send only the fields you want to change:

```json
{
  "weight": 68.0,
  "city": "Boston"
}
```

BMI and verdict are recalculated automatically.

### Delete a patient

```
DELETE /delete/P014
```

## 🧾 Data Model

| Field     | Type   | Constraints                           | Notes                      |
|-----------|--------|---------------------------------------|----------------------------|
| `id`      | string | required                              | e.g. `P001`                |
| `name`    | string | required                              |                            |
| `city`    | string | required                              |                            |
| `age`     | int    | `0 < age < 110`                       |                            |
| `gender`  | string | `male`, `female`, or `others`         | lowercase                  |
| `height`  | float  | `> 0`                                 | **in meters** (e.g. 1.75)  |
| `weight`  | float  | `> 0`                                 | **in kilograms**           |
| `bmi`     | float  | computed                              | `weight / height²`         |
| `verdict` | string | computed                              | see table below            |

### BMI verdicts

| BMI           | Verdict         |
|---------------|-----------------|
| < 18.5        | Underweight     |
| 18.5 – 24.9   | Normal weight   |
| 25 – 29.9     | Overweight      |
| ≥ 30          | Obese           |

## ⚠️ Error Responses

| Status | When                                                                 |
|--------|----------------------------------------------------------------------|
| `400`  | Invalid `sort_by` / `order`, duplicate patient ID, empty update body |
| `404`  | Patient ID not found                                                 |
| `422`  | Validation error or a field explicitly set to `null`                 |

## 📝 Notes

- `patient.json` is read and written on every request, which is fine for learning and small projects. For production use, swap it for a real database (SQLite / PostgreSQL).
- Keep `height` in **meters** and `gender` in **lowercase** so records stay consistent with the validation model.

## 🔮 Future Improvements

- Replace the JSON file with a database (SQLite / PostgreSQL via SQLAlchemy)
- Add authentication (JWT / API keys)
- Add pagination and search/filtering
- Add unit tests with `pytest` and FastAPI's `TestClient`
- Dockerize and deploy

## 👤 Author

**Rahul** — [@iamrahuldey00007](https://github.com/iamrahuldey00007)

## 📄 License

This project is open source and available under the [MIT License](LICENSE).
