import hashlib
import os
import secrets
from datetime import datetime, timedelta, timezone

import jwt
import pymysql
from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Authentication Service")

SECRET = os.getenv("JWT_SECRET", "local-learning-demo-secret")


class User(BaseModel):
    username: str
    password: str


# MySQL connection
def get_db_connection():
    return pymysql.connect(
        host=os.getenv("DB_HOST", "db"),
        port=int(os.getenv("DB_PORT", "3306")),
        user=os.getenv("MYSQL_USER", "northstar_user"),
        password=os.getenv("MYSQL_PASSWORD"),
        database=os.getenv("MYSQL_DATABASE", "northstar"),
        cursorclass=pymysql.cursors.DictCursor,
        connect_timeout=5,
    )


# Password hashing
def hash_password(password: str, salt: bytes) -> str:
    digest = hashlib.pbkdf2_hmac(
        "sha256", password.encode(), salt, 200_000
    )
    return f"{salt.hex()}:{digest.hex()}"


def verify_password(password: str, stored_hash: str) -> bool:
    salt_hex, _ = stored_hash.split(":", maxsplit=1)
    return secrets.compare_digest(
        hash_password(password, bytes.fromhex(salt_hex)),
        stored_hash,
    )


@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "ok", "service": "auth"}


@app.post("/register")
async def register(user: User) -> dict[str, str]:

    if len(user.password) < 8:
        raise HTTPException(
            status_code=422,
            detail="Password must be at least 8 characters",
        )

    password_hash = hash_password(
        user.password, secrets.token_bytes(16)
    )

    try:
        with get_db_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute(
                    "INSERT INTO users (username, password_hash) "
                    "VALUES (%s, %s)",
                    (user.username, password_hash),
                )
            connection.commit()

    except pymysql.err.IntegrityError:
        raise HTTPException(
            status_code=409,
            detail="Username already exists",
        )

    return {"message": "registered"}


@app.post("/login")
async def login(user: User) -> dict[str, str]:

    with get_db_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(
                "SELECT password_hash FROM users WHERE username = %s",
                (user.username,),
            )
            result = cursor.fetchone()

    if not result or not verify_password(
        user.password, result["password_hash"]
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid username or password",
        )

    token = jwt.encode(
        {
            "sub": user.username,
            "exp": datetime.now(timezone.utc) + timedelta(hours=1),
        },
        SECRET,
        algorithm="HS256",
    )

    return {"token": token}


@app.post("/verify")
async def verify_token(
    authorization: str | None = Header(default=None),
) -> dict[str, str]:

    if not authorization or not authorization.startswith("Bearer "):
        raise HTTPException(
            status_code=401, detail="Bearer token required"
        )

    token = authorization.removeprefix("Bearer ")

    try:
        payload = jwt.decode(token, SECRET, algorithms=["HS256"])
    except jwt.InvalidTokenError as exc:
        raise HTTPException(
            status_code=401, detail="Invalid or expired token"
        ) from exc

    username = payload.get("sub")

    if not isinstance(username, str):
        raise HTTPException(
            status_code=401, detail="Invalid or expired token"
        )

    with get_db_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(
                "SELECT id FROM users WHERE username = %s",
                (username,),
            )
            result = cursor.fetchone()

    if not result:
        raise HTTPException(
            status_code=401, detail="Invalid or expired token"
        )

    return {"username": username}