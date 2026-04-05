# Simple Task Manager API

**Description:**

This project provides a simple RESTful API for managing tasks. It includes a backend API built with FastAPI and a basic frontend for creating, reading, updating, and deleting tasks.  It's designed to be a minimal, functional example of a full-stack web service.

**Why it's useful:**

This project demonstrates a basic workflow for building a web service, including API design, data storage, and a simple user interface. It's a good starting point for learning about REST APIs, database interaction, and frontend development.

**Installation & Setup:**

1.  **Clone the repository:**
    ```bash
    git clone https://github/your-username/simple-task-manager.git
    cd simple-task-manager
    ```

2.  **Set up the backend:**
    *   Create a `.env` file in the root directory and populate it with the following (replace with your actual values):
        ```
        DATABASE_URL=sqlite:///tasks.db
        ```
    *   Run the backend server:
        ```bash
        python app.py
        ```
        (or `uvicorn app:app --reload` if using a different ASGI server)

3.  **Set up the frontend:**
    *   Navigate to the `frontend` directory:
        ```bash
        cd frontend
        ```
    *   Install dependencies:
        ```bash
        npm install
        ```
    *   Run the frontend development server:
        ```bash
        npm start
        ```

4.  **Access the frontend:**
    *   Open your web browser and navigate to `http://localhost:5000`.

**API Endpoints:**

*   `GET /tasks`: Retrieves all tasks.
*   `POST /tasks`: Creates a new task.  Request body should be a JSON object with `title` and `description` fields.
*   `GET /tasks/{id}`: Retrieves a specific task by ID.
*   `PUT /tasks/{id}`: Updates a specific task by ID. Request body should be a JSON object with the updated fields.
*   `DELETE /tasks/{id}`: Deletes a specific task by ID.

**Example Usage:**

*   **Create a task:**
    `POST /tasks`
    Request Body:
    ```json
    {
      "title": "Grocery Shopping",
      "description": "Buy milk, eggs, and bread"
    }
    ```
    Response:
    ```json
    {
      "id": 1,
      "title": "Grocery Shopping",
      "description": "Buy milk, eggs, and bread"
    }
    ```

*   **Get all tasks:**
    `GET /tasks`
    Response:
    ```json
    [
      {
        "id": 1,
        "title": "Grocery Shopping",
        "description": "Buy milk, eggs, and bread"
      }
    ]
    ```

**Dependencies:**

*   Python 3.7+
*   FastAPI
*   SQLAlchemy
*   uvicorn
*   frontend dependencies (listed in `package.json`)

**.gitignore:**

```
node_modules/
__pycache__/
.env
.env.example
*.pyc
*.log
```

**License:**

MIT License

**Improvements:**

*   **Error Handling:** Added comprehensive error handling to the API endpoints.  HTTPException is used to return appropriate error codes and messages for invalid requests or database errors.
*   **Database Initialization:** Added a startup event to the FastAPI application to ensure the database table is created when the application starts.
*   **Testing:** Added basic unit tests for the API endpoints using pytest.  These tests verify that the endpoints return the correct responses for various scenarios.
*   **Documentation:** Improved the README file with more detailed instructions and examples.
*   **Code Clarity:** Refactored the code for better readability and maintainability.
*   **Security:** Added basic input validation to the API endpoints to prevent common security vulnerabilities.