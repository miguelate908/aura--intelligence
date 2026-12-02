"""Exercise the running API from inside the disposable CI app container."""
import json
import secrets
import time
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from database import SessionLocal
from models import Company, User
from routers.auth import pwd_context


BASE_URL = "http://127.0.0.1:8000"


def request(path, expected, payload=None, token=None):
    headers = {"Content-Type": "application/json"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    data = json.dumps(payload).encode() if payload is not None else None
    req = Request(BASE_URL + path, data=data, headers=headers)
    try:
        response = urlopen(req, timeout=5)
    except HTTPError as error:
        response = error
    with response:
        if response.status != expected:
            raise AssertionError(f"{req.get_method()} {path}: expected {expected}, got {response.status}")
        print(f"{req.get_method()} {path}: {response.status}")
        return json.load(response)


def main():
    for attempt in range(30):
        try:
            request("/health/db", 200)
            break
        except (URLError, AssertionError):
            if attempt == 29:
                raise
            time.sleep(1)

    password = secrets.token_urlsafe(24)
    email = "existing@example.com"
    with SessionLocal.begin() as db:
        company = Company(name="CORE-003 CI")
        db.add(company)
        db.flush()
        db.add(User(company_id=company.id, name="Existing", email=email,
                    password_hash=pwd_context.hash(password)))

    request("/auth/register", 403, {
        "company_name": "New company", "name": "New user",
        "email": "new@example.com", "password": password,
    })
    login = request("/auth/login", 200, {"email": email, "password": password})
    token = login["access_token"]
    assert token and login["token_type"] == "bearer"
    request("/customers/", 401)
    assert request("/customers/", 200, token=token) == []


if __name__ == "__main__":
    main()
