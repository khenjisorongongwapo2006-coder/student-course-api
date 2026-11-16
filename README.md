# Student Course API

A read-only REST API that serves information about fictional university courses.
Built with **Python** and **Flask** for **Laboratory Activity 3A - Creating a Backend API**
(System Integration and Architecture).

- No database. The sample data is stored directly in `app.py`.
- No authentication. The API is public and read-only.
- Deployed on **Render** and served in production by **Gunicorn**.

## Live API

Replace this line with your own Render address after you deploy:

```
https://student-course-api.onrender.com
```

## Project files

| File | Purpose |
| --- | --- |
| `app.py` | The whole backend: Flask app, CORS, sample data, three GET routes, error handlers, startup block. |
| `requirements.txt` | The exact Python packages Render installs before the app starts. |
| `README.md` | This documentation file. It is not executed. |

All three files must sit in the **root** of the repository. Do not place them inside a subfolder.

## Endpoints

### 1. Health check

```
GET /api/health
```

```json
{
  "status": "success",
  "message": "Student Course API is running"
}
```

### 2. Course list

```
GET /api/courses
```

```json
[
  {
    "id": 1,
    "code": "CS 101",
    "name": "Introduction to Computer Science",
    "description": "Programming logic, algorithms, and problem solving for beginners."
  }
]
```

The array contains six courses.

### 3. Single course

```
GET /api/courses/1
```

```json
{
  "id": 1,
  "code": "CS 101",
  "name": "Introduction to Computer Science",
  "description": "Programming logic, algorithms, and problem solving for beginners."
}
```

If the id does not exist the API answers with **HTTP 404**:

```json
{
  "status": "error",
  "message": "Course with id 9999 was not found.",
  "requested_id": 9999
}
```

## Run it on your own computer (optional)

```bash
# 1. create and activate a virtual environment
python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate

# 2. install the dependencies
pip install -r requirements.txt

# 3. start the development server
python app.py
```

Then open <http://127.0.0.1:5000/api/health> in your browser.

## Testing

Open these addresses in any browser (replace the host with your Render address):

| URL | Expected |
| --- | --- |
| `/api/health` | `200` with the success message |
| `/api/courses` | `200` with a JSON array of six courses |
| `/api/courses/1` | `200` with the CS 101 course |
| `/api/courses/9999` | `404` with a JSON error |

With curl:

```bash
curl https://YOUR-APP.onrender.com/api/health
curl https://YOUR-APP.onrender.com/api/courses
curl https://YOUR-APP.onrender.com/api/courses/1
curl -i https://YOUR-APP.onrender.com/api/courses/9999
```

## Upload to GitHub

1. Sign in at <https://github.com>.
2. Click **New repository**, name it `student-course-api`, choose **Public**, and do not add a README.
3. On the empty repository page click **uploading an existing file**.
4. Drag in `app.py`, `requirements.txt` and `README.md`.
5. Commit with the message `Add Student Course API files`.
6. Check the file list: the three names must appear at the top level.

## Deploy to Render

| Setting | Value |
| --- | --- |
| Service type | Web Service |
| Repository | `student-course-api` |
| Branch | `main` |
| Root Directory | *(leave blank)* |
| Build Command | `pip install -r requirements.txt` |
| Start Command | `gunicorn app:app` |
| Instance type | Free |
| Environment variables | none - Render sets `PORT` for you |

## Troubleshooting

| Symptom | Cause | Fix |
| --- | --- | --- |
| Build failed: `No module named flask` | `requirements.txt` missing or not at the root | Upload it to the repository root and leave Root Directory blank |
| `gunicorn: command not found` | Gunicorn missing from `requirements.txt` | Add `gunicorn==22.0.0` and redeploy |
| `Application failed to respond` / 502 | Start command wrong, or the app does not bind `0.0.0.0` / `$PORT` | Use `gunicorn app:app` |
| Every URL returns 404 | Files are inside a folder, or the file is named `App.py` | Keep files at the root, name it `app.py` |
| Exited with status 1 | A Python error at startup | Read the last lines of the Render log |
| First request takes about a minute | Free instances sleep when idle | Normal; later requests are fast |
| `405 Method Not Allowed` | A POST/PUT/DELETE was sent | The API is read-only: use GET |

## Notes

- The data is fictional and stored in memory, so it resets whenever the service restarts.
- There is no database, no authentication, and no create/update/delete operation.
