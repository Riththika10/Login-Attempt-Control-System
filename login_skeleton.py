
"""
Login Attempt Control System
VirtualWorks Cyber Security Internship - Task 5
"""

import hashlib
import hmac
import os
import time
from datetime import datetime
from getpass import getpass

ITERATIONS = 600_000
MAX_ATTEMPTS = 3
LOCK_SECONDS = 5 * 60
SAME_MESSAGE = "Wrong username or password."
LOG_FILE = "login_attempts.log"

now = time.time

# Dummy credentials for unknown-user timing protection
DUMMY_SALT = b"virtualworks-dummy"
DUMMY_HASH = hashlib.pbkdf2_hmac(
    "sha256", b"dummy-password", DUMMY_SALT, ITERATIONS
)

users = {}


def hash_password(password, salt=None):
    """Create a salted PBKDF2 password hash."""
    salt = salt or os.urandom(16)
    digest = hashlib.pbkdf2_hmac(
        "sha256", password.encode(), salt, ITERATIONS
    )
    return salt, digest


def password_matches(password, salt, stored_hash):
    """Compare password hashes securely."""
    calculated_hash = hash_password(password, salt)[1]
    return hmac.compare_digest(calculated_hash, stored_hash)


def add_user(username, password):
    """Register a user using only a salted password hash."""
    salt, digest = hash_password(password)
    users[username] = {
        "salt": salt,
        "hash": digest,
        "failed": 0,
        "locked_until": 0.0
    }


def log_attempt(username, success):
    """Append a safe login attempt record."""
    safe_username = username if username in users else "unknown-user"
    safe_username = safe_username.replace("\n", "").replace("\r", "")

    result = "SUCCESS" if success else "FAILURE"
    timestamp = datetime.now().isoformat(timespec="seconds")

    with open(LOG_FILE, "a", encoding="utf-8") as file:
        file.write(
            f"{timestamp} username={safe_username} result={result}\n"
        )


def login(username, password):
    """Authenticate a user with account lock protection."""

    # Unknown username: perform dummy hash computation
    if username not in users:
        password_matches(password, DUMMY_SALT, DUMMY_HASH)
        log_attempt(username, False)
        return SAME_MESSAGE

    user = users[username]
    current_time = now()

    # Check whether account is locked
    if current_time < user["locked_until"]:
        remaining = int(user["locked_until"] - current_time + 0.999)
        log_attempt(username, False)
        return f"Account locked. Try again in {remaining} seconds."

    # Reset expired lock
    if user["locked_until"] > 0:
        user["failed"] = 0
        user["locked_until"] = 0.0

    # Check password
    if not password_matches(password, user["salt"], user["hash"]):
        user["failed"] += 1
        log_attempt(username, False)

        if user["failed"] >= MAX_ATTEMPTS:
            user["locked_until"] = now() + LOCK_SECONDS
            return (
                f"Account locked after 3 failed attempts. "
                f"Try again in {LOCK_SECONDS} seconds."
            )

        return SAME_MESSAGE

    # Successful login
    user["failed"] = 0
    user["locked_until"] = 0.0
    log_attempt(username, True)

    return f"Welcome, {username}!"


if __name__ == "__main__":
    add_user("demo", "Practice-Only-Pass-1")

    print("=" * 55)
    print("          LOGIN ATTEMPT CONTROL SYSTEM")
    print("=" * 55)
    print("Practice username: demo")
    print("Press Enter on blank username to exit.")

    while True:
        name = input("\nUsername: ").strip()

        if not name:
            break

        password = getpass("Password: ")
        print(login(name, password))
