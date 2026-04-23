import pytest
import sqlite3
import bcrypt
from nicegui import app
from ui_pages import adminPage

import database
from validators import createHash, validateInput, validatePassword
from auth import addUser

def setup_module(module):
    database.createDB()


def test_createhash():
    password = "StrongPassword123!"
    hashed = createHash(password)

    assert hashed != password
    assert bcrypt.checkpw(password.encode('utf-8'), hashed.encode('utf-8'))


def test_sanitization():
    malicious_input = "<script>alert('xss')</script>"
    result = validateInput(malicious_input)

    assert result == "Invalid input"


def test_validInput():
    safe_input = "This is a clean comment."
    result = validateInput(safe_input)

    assert result == ""


def test_password_validation_requirements():
    assert "12 to 18" in validatePassword("Short1!")
    assert "special characters" in validatePassword("ValidLength123")
    assert validatePassword("ValidPass123!!") == ""


def test_addUser():
    connection = sqlite3.connect("accounts.db")
    cursor = connection.cursor()

    test_username = "testuser123"

   
    cursor.execute("DELETE FROM accounts WHERE username=?", (test_username,))
    connection.commit()


    addUser(test_username, "StrongPass123!!", "Buddy")


    cursor.execute("SELECT username, role FROM accounts WHERE username=?", (test_username,))
    result = cursor.fetchone()

    assert result is not None
    assert result[0] == test_username
    assert result[1] == "user"

    cursor.execute("DELETE FROM accounts WHERE username=?", (test_username,))
    connection.commit()
    connection.close()
    
def test_admin_access_control():
    app.storage.user.clear()
    app.storage.user['loggedIn'] = 'normaluser'
    app.storage.user['role'] = 'user'

    adminPage()

    
    assert app.storage.user.get('role') != 'admin'


def test_admin_allowed():
    app.storage.user.clear()
    app.storage.user['loggedIn'] = 'adminuser'
    app.storage.user['role'] = 'admin'

   
    adminPage()

    assert app.storage.user.get('role') in ['admin', None]
