# FastAPI User API

This is my first FastAPI project. I started with a simple greeting endpoint and turned it into a small API for creating, reading, updating, and deleting users.

I used Postman to test all seven HTTP methods supported at `/users/{user_id}`: GET, POST, PUT, PATCH, DELETE, HEAD, and OPTIONS. The API accepts user names in JSON, trims extra spaces, and returns errors for blank names, duplicate IDs, and missing users.

Users are stored in a Python dictionary, so the data resets when the server restarts.
