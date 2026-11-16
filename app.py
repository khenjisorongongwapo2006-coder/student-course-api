"""
STUDENT COURSE API
==================

Laboratory Activity 3A - Creating a Backend API
Course : System Integration and Architecture
Stack  : Python / Flask / Flask-CORS / Gunicorn

A small, READ-ONLY REST API that returns information about fictional
university courses. The sample data is stored directly in this file, so
the project does not need a database.

Local development :  python app.py
Production        :  gunicorn app:app        (Render runs this for you)
"""

import os

from flask import Flask, jsonify
from flask_cors import CORS

# ---------------------------------------------------------------------------
# 1. SAMPLE DATA
#    Six fictional courses, stored in a Python list of dictionaries.
#    No real student information is used anywhere in this project.
# ---------------------------------------------------------------------------
COURSES = [
    {
        "id": 1,
        "code": "CS 101",
        "name": "Introduction to Computer Science",
        "description": "Programming logic, algorithms, and problem solving for beginners.",
    },
    {
        "id": 2,
        "code": "IT 204",
        "name": "Systems Integration and Architecture",
        "description": "How separate systems share data through APIs, middleware, and service patterns.",
    },
    {
        "id": 3,
        "code": "IS 210",
        "name": "Database Management Systems",
        "description": "Relational design, normalization, and writing queries with SQL.",
    },
    {
        "id": 4,
        "code": "CS 215",
        "name": "Data Structures and Algorithms",
        "description": "Lists, stacks, queues, trees, and graphs, with searching and sorting techniques.",
    },
    {
        "id": 5,
        "code": "NET 220",
        "name": "Computer Networks and Security",
        "description": "TCP/IP addressing, client-server communication, and basic network defense.",
    },
    {
        "id": 6,
        "code": "SE 230",
        "name": "Software Engineering Principles",
        "description": "Requirements, design, testing, and version control with Git.",
    },
]

# ---------------------------------------------------------------------------
# 2. APPLICATION AND CORS
# ---------------------------------------------------------------------------
app = Flask(__name__)

# CORS = Cross-Origin Resource Sharing. It lets a page served from another
# address call this API during the classroom demonstration. "*" allows every
# origin, which is fine for a read-only demo; a real system should list the
# exact origins that are allowed.
CORS(app, resources={r"/api/*": {"origins": "*"}})


# ---------------------------------------------------------------------------
# 3. SMALL HELPER
# ---------------------------------------------------------------------------
def find_course(course_id):
    """Return the course dictionary with this id, or None if it does not exist."""
    for course in COURSES:
        if course["id"] == course_id:
            return course
    return None


# ---------------------------------------------------------------------------
# 4. ENDPOINT 1 - Health check
#    GET /api/health
# ---------------------------------------------------------------------------
@app.route("/api/health", methods=["GET"])
def health_check():
    """Confirm that the API is awake. Useful for checking that a deployment
    worked, and for uptime monitors."""
    return jsonify({
        "status": "success",
        "message": "Student Course API is running",
    }), 200


# ---------------------------------------------------------------------------
# 5. ENDPOINT 2 - List every course
#    GET /api/courses
# ---------------------------------------------------------------------------
@app.route("/api/courses", methods=["GET"])
def get_courses():
    """Return the full list of courses as a JSON array."""
    return jsonify(COURSES), 200


# ---------------------------------------------------------------------------
# 6. ENDPOINT 3 - One course by id
#    GET /api/courses/<id>      example: /api/courses/1
# ---------------------------------------------------------------------------
@app.route("/api/courses/<int:course_id>", methods=["GET"])
def get_course(course_id):
    """Return a single course, or a JSON error with status 404 if the id is unknown."""
    course = find_course(course_id)

    if course is None:
        return jsonify({
            "status": "error",
            "message": "Course with id {} was not found.".format(course_id),
            "requested_id": course_id,
        }), 404

    return jsonify(course), 200


# ---------------------------------------------------------------------------
# 7. ERROR HANDLERS
#    Every error leaves the API as JSON, never as an HTML page.
# ---------------------------------------------------------------------------
@app.errorhandler(404)
def not_found(error):
    return jsonify({
        "status": "error",
        "message": "Resource not found. Try /api/health, /api/courses or /api/courses/1",
    }), 404


@app.errorhandler(405)
def method_not_allowed(error):
    return jsonify({
        "status": "error",
        "message": "This API is read-only. Only the GET method is supported.",
    }), 405


@app.errorhandler(500)
def internal_error(error):
    return jsonify({
        "status": "error",
        "message": "An unexpected server error occurred.",
    }), 500


# ---------------------------------------------------------------------------
# 8. STARTUP
#    Locally : python app.py  ->  http://127.0.0.1:5000
#    Render  : Gunicorn imports the "app" object above, so this block is
#              skipped and Render's PORT is used by Gunicorn itself.
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)