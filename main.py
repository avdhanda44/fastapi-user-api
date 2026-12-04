from typing import Annotated

from fastapi import FastAPI, HTTPException, Response
from pydantic import BaseModel, StringConstraints

import greeting

app = FastAPI()


class User(BaseModel):
    name: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]


@app.get("/users/{user_id}")
async def get_user(user_id: int):
    if user_id not in greeting.users:
        raise HTTPException(404, "User not found")

    return greeting.get_user(user_id)


@app.head("/users/{user_id}")
async def head_user(user_id: int):
    if user_id not in greeting.users:
        return Response(status_code=404)

    return Response(status_code=200)


@app.post("/users/{user_id}", status_code=201)
async def create_user(user_id: int, user: User):
    if user_id in greeting.users:
        raise HTTPException(409, "User already exists")

    return greeting.create_user(user_id, user.name)


@app.put("/users/{user_id}")
@app.patch("/users/{user_id}")
async def update_user(user_id: int, user: User):
    if user_id not in greeting.users:
        raise HTTPException(404, "User not found")

    return greeting.update_user(user_id, user.name)


@app.delete("/users/{user_id}")
async def delete_user(user_id: int):
    if user_id not in greeting.users:
        raise HTTPException(404, "User not found")

    return greeting.delete_user(user_id)


@app.options("/users/{user_id}", status_code=204)
async def user_options(user_id: int):
    return Response(
        status_code=204,
        headers={"Allow": "GET, POST, PUT, PATCH, DELETE, HEAD, OPTIONS"},
    )
