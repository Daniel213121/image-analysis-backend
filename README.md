## Image Analysis Backend Service

### Overview

This project is a backend service built with **Python** and **FastAPI** that simulates an image analysis workflow for a mobile application.

The service allows a mobile client to:

- **Upload an image** to the backend  
- **Store the image** locally on the server  
- **Perform a mocked “AI-style” analysis** on the uploaded image  
- **Receive structured JSON results** describing the analysis  

The goal is **not** to implement real machine learning or AI models. Instead, this project focuses on:

- **Backend API design**
- **Image upload handling and validation**
- **Clean separation of concerns**
- **End-to-end request flow** (mobile → backend → response)
- **Readable, maintainable backend architecture**

This reflects real-world backend responsibilities for mobile applications, while keeping the implementation simple and easy to understand.

---

## Tech Stack

- **Language**: Python 3.10+
- **Framework**: FastAPI
- **API Style**: REST
- **Storage**: Local file system
- **Server**: Uvicorn

---

## Project Structure

```text
app/
├── main.py
├── routes/
│   ├── upload.py
│   └── analyze.py
├── services/
│   ├── image_service.py
│   └── analysis_service.py
├── utils/
│   ├── validators.py
│   └── errors.py
├── storage/
│   └── images/
└── README.md
```

### Structure Explanation

- **`app/main.py`**  
  Application entry point. Creates the FastAPI app instance and registers all routes.

- **`app/routes/`**  
  Contains **API route definitions**.  
  - `upload.py`: Handles the image upload endpoint.  
  - `analyze.py`: Handles the image analysis endpoint.  
  Routes are responsible only for HTTP concerns (request/response, status codes).

- **`app/services/`**  
  Contains **business logic**.  
  - `image_service.py`: Handles saving images to disk, generating IDs, and lookup by ID.  
  - `analysis_service.py`: Contains the mocked AI-style analysis logic.

- **`app/utils/`**  
  Shared helpers and cross-cutting concerns.  
  - `validators.py`: Validates file type, size, and other input constraints.  
  - `errors.py`: Defines custom exceptions and error response helpers.

- **`app/storage/images/`**  
  Directory where **uploaded image files** are stored locally.  
  This directory will be created automatically at runtime if it does not exist.

---

## Getting Started

### Prerequisites

Make sure you have:

- **Python 3.10+**
- **pip** (Python package manager)

> Optional but recommended: a **virtual environment** for isolating dependencies.

---

### 1. Clone the Repository

```bash
git clone <your-github-repo-url>
cd <repo-name>
```

Replace `<your-github-repo-url>` and `<repo-name>` with your actual repository URL and folder name.

---

### 2. Create and Activate a Virtual Environment (Recommended)

```bash
python -m venv venv
```

#### Windows

```bash
venv\Scripts\activate
```

#### macOS / Linux

```bash
source venv/bin/activate
```

You should now see `(venv)` in your terminal prompt, indicating the environment is active.

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

If `requirements.txt` is missing or you add new dependencies, you can regenerate it:

```bash
pip freeze > requirements.txt
```

---

### 4. Run the Server

From the project root:

```bash
uvicorn app.main:app --reload
```

- API base URL: `http://127.0.0.1:8000`
- Swagger UI: `http://127.0.0.1:8000/docs`
- ReDoc: `http://127.0.0.1:8000/redoc`

The `--reload` flag automatically restarts the server on code changes (useful for development).

---

## API Reference

### 1. Upload Image

- **Method**: `POST`  
- **Path**: `/upload`  
- **Description**:  
  Uploads an image, validates it, stores it locally, and returns a generated `image_id` that can be used for later analysis.

#### Accepted File Formats

- **JPEG** (`.jpg`, `.jpeg`)
- **PNG** (`.png`)

#### File Size Limit

- **Maximum**: 5 MB

#### Request

- **Content type**: `multipart/form-data`
- **Field name**: `file` (single file)

Example using `curl`:

```bash
curl -X POST "http://127.0.0.1:8000/upload" \
  -F "file=@/path/to/your/image.jpg"
```

#### Successful Response Example

```json
{
  "image_id": "abc123"
}
```

---

### 2. Analyze Image

- **Method**: `POST`  
- **Path**: `/analyze`  
- **Description**:  
  Performs a **mocked analysis** on a previously uploaded image and returns structured results, including skin type, detected issues, and a confidence score.

#### Request Body

- **Content type**: `application/json`

Example:

```json
{
  "image_id": "abc123"
}
```

#### Successful Response Example

```json
{
  "image_id": "abc123",
  "skin_type": "Oily",
  "issues": ["Hyperpigmentation"],
  "confidence": 0.87
}
```

---

## Error Handling

The API returns **clear error messages** and **appropriate HTTP status codes** for invalid requests and failure cases.

### Common Scenarios

| Scenario                     | HTTP Status |
|-----------------------------|------------|
| Invalid file type           | `400`      |
| File too large              | `400`      |
| Missing `image_id`          | `400`      |
| Image not found             | `404`      |
| Unexpected server error     | `500`      |

### Error Response Example

```json
{
  "error": "Image not found"
}
```

The exact message may vary, but responses are structured so the client can easily inspect and display them.

---

## Mock Analysis Logic

The analysis logic is **intentionally simulated** and does **not** involve real AI or ML.

Typical behavior:

- **Skin type**: Randomly selected from a fixed set of possible skin types.
- **Issues**: One or more issues are picked from a predefined list (e.g., `"Acne"`, `"Hyperpigmentation"`, `"Fine lines"`).
- **Confidence score**: Random float between **0.70** and **0.95**.

This pattern demonstrates **how** a real AI service would be integrated into the backend (via `analysis_service.py`) without the complexity of deploying and serving a real model.

---

## Assumptions

This project intentionally makes several simplifying assumptions:

- **Local file storage**  
  All images are stored on the local file system under `app/storage/images/`.

- **No database**  
  Image metadata is not persisted in a database. Any mapping between IDs and files is in memory or file-based only.

- **Mocked analysis**  
  Analysis is not backed by a real ML model. Results are deterministic or randomized based on simple logic.

- **No authentication/authorization**  
  Endpoints are open. No API keys, JWT, or OAuth are implemented.

- **Single-user / development usage only**  
  This is not designed for multi-tenant production use out of the box.

---

## Possible Improvements (Production Considerations)

If you wanted to evolve this into a production-ready system, the following improvements would be sensible:

- **Storage**
  - Store images in cloud object storage (e.g., AWS S3, GCP Cloud Storage, Azure Blob).
  - Use signed URLs for secure client uploads/downloads.

- **Persistence**
  - Add a database (PostgreSQL, MySQL, etc.) to store image metadata and analysis results.
  - Track users, sessions, and audit logs.

- **Real AI / ML Integration**
  - Replace the mock analysis with a real ML model (e.g., TensorFlow, PyTorch).
  - Or integrate with an external AI service via HTTP or gRPC.

- **Security**
  - Add authentication (API keys, OAuth2, or JWT-based auth).
  - Implement rate limiting and input throttling.
  - Enforce HTTPS in deployment.

- **Scalability & Reliability**
  - Run behind a production-grade server stack (e.g., Gunicorn + Uvicorn workers, Nginx).
  - Use background workers (Celery, RQ, or FastAPI background tasks) for long-running analysis.
  - Add health checks and readiness probes for container orchestration (Kubernetes, ECS, etc.).

- **Observability**
  - Add structured logging, correlation IDs, and log aggregation.
  - Integrate metrics and tracing (Prometheus, OpenTelemetry, etc.).
  - Set up monitoring and alerts.

- **Deployment**
  - Dockerize the application with a `Dockerfile` and optional `docker-compose.yml`.
  - Add CI/CD pipeline for tests, linting, and automated deployments.

---

## Development Notes

- **Hot reload**: `uvicorn app.main:app --reload` is intended for local development only.
- **Code style**: You can optionally enforce formatting and linting with tools like `black`, `ruff`, or `flake8`.
- **Testing**: If you add tests, a typical pattern is to place them under a `tests/` directory and run with `pytest`.


#   i m a g e - a n a l y s i s - b a c k e n d  
 