import bcrypt
import sqlite3
import time
from nicegui import ui, app

import database
from validators import (
	validateUsername, validateInput, validatePassword,
	createHash, hashAns
)

loginAttempts = {}
MAX_ATTEMPTS = 5
LOCKOUT_TIME = 60


def checkAccount(password, username):
	result = validateUsername(username)
	if(result != ""):
		ui.notify(result)
		return
		
	result2 = validateInput(password)
	if(result2 != ""):
		ui.notify(result2)
		return

	if username in loginAttempts:
		attempts, lockoutStart = loginAttempts[username]
		if attempts >= MAX_ATTEMPTS:
			elapsed = time.time() - lockoutStart
			if elapsed < LOCKOUT_TIME:
				remaining = int((LOCKOUT_TIME - elapsed) / 60) + 1
				ui.notify("Account locked. Try again later")
				return
			else:
				loginAttempts[username] = (0, None)

	result = database.getAccount(username)
	if result is not None:
		hashed = result[0]
		role = result[1]
		if (bcrypt.checkpw(password.encode('utf-8'), hashed.encode('utf-8'))):
			loginAttempts.pop(username, None)
			
			app.storage.user['loggedIn'] = username
			app.storage.user['role'] = role
			if role == 'admin':
				from ui_pages import adminPage
				adminPage()
			else:
				from ui_pages import userPage
				userPage()
		else:
			attempts = loginAttempts.get(username, (0, None))[0] + 1
			loginAttempts[username] = (attempts, time.time())
			remaining = MAX_ATTEMPTS - attempts
			if remaining > 0:
				ui.notify(f"Incorrect password. {remaining} attempt(s) left.")
			else:
				ui.notify("Account locked. Try again later")
	else:
		ui.notify("Username does not exists")

def logout():
	app.storage.user.clear()
	from ui_pages import mainMenu
	mainMenu()

def addAdmin(password, username, securityAns):
	result = validateUsername(username)
	if (result != ""):
		ui.notify(result)
		return
		
	result2 = validateInput(securityAns)
	if (result2 != ""):
		ui.notify(result2)
		return
		
	missing = validatePassword(password)
	if (len(username) > 15):
		ui.notify("Username must be 15 characters or less")
		return
	
	if (missing == ""):
		try:
			hashed = createHash(password)
			hashedAns = hashAns(securityAns)
			database.insertAccount(username, hashed, 'admin', hashedAns)
			ui.notify("Admin account created")
			from ui_pages import mainMenu
			mainMenu()
		except sqlite3.IntegrityError:
			ui.notify("Username already exists")
	else:
		ui.notify("Weak Password. Please try again.")
		return

def addUser(username, password, securityAns):
	result = validateUsername(username)
	if (result != ""):
		ui.notify(result)
		return
		
	result2 = validateInput(securityAns)
	if (result2 != ""):
		ui.notify(result2)
		return
		
	missing = validatePassword(password)
	if (len(username) > 20):
		ui.notify("Username must be 20 characters or less")
		return
	if (missing == ""):
		try:
			hashed = createHash(password)
			hashedAns = hashAns(securityAns)
			database.insertAccount(username, hashed, 'user', hashedAns)
			ui.notify("User account created")
			from ui_pages import adminPage
			adminPage()
		except sqlite3.IntegrityError:
			ui.notify("Username already exists")
	else:
		ui.notify("Weak Password. Please try again.")
		return

def removeUser(username):
	result = validateUsername(username)
	if (result != ""):
		ui.notify(result)
		return
		
	result = database.getRoleOf(username)
	if result is None:
		ui.notify("Username does not exists")
		from ui_pages import adminPage
		adminPage()
		return
	if result[0] == "admin":
		ui.notify("Admin cannot be deleted")
		from ui_pages import adminPage
		adminPage()
		return
	database.deleteAccount(username)
	ui.notify("User deleted")
	from ui_pages import adminPage
	adminPage()

def checkSec(username):
	result = validateUsername(username)
	if(result != ""):
		ui.notify(result)
		return
	
	result = database.getSecurityAns(username)
	if result:
		storedAns = result[0]
		from ui_pages import get_loader
		l = get_loader()
		l.clear()
		with l:
			ui.label("What was the name of your first pet?")
			ans = ui.input("Answer")
			ui.label("Enter new password")
			newPass = ui.input("New Password", password=True)
			ui.button("Submit", on_click=lambda: changePass(username, ans.value, newPass.value, storedAns))
			ui.button("Back", on_click=lambda: __import__('ui_pages').mainMenu())
	else:
		ui.notify("Username does not exist")
		from ui_pages import mainMenu
		mainMenu()

def changePass(username, ans, newPass, storedAns):
	result = validateInput(ans)
	if(result != ""):
		ui.notify(result)
		return
	
	if not bcrypt.checkpw(ans.encode("utf-8"), storedAns.encode("utf-8")):
		ui.notify("Incorrect security answer")
		from ui_pages import forgotPassword
		forgotPassword()
		return
	missing = validatePassword(newPass)
	if (missing == ""):
		hashed = createHash(newPass)
		database.updatePassword(username, hashed)
		ui.notify("Password changed")
		from ui_pages import mainMenu
		mainMenu()
	else:
		ui.notify("Weak Password. Please try again.")

def updatePasswordHandler(username, currentPass, newPass):
	result = database.getAccount(username)
	if not bcrypt.checkpw(currentPass.encode("utf-8"), result[0].encode("utf-8")):
		ui.notify("Incorrect current password")
		from ui_pages import changePassword
		changePassword(username)
		return
		
	missing = validatePassword(newPass)
	if (missing == ""):
		hashed = createHash(newPass)
		database.updatePassword(username, hashed)
		ui.notify("Password changed")
		if database.isAdmin(username):
			from ui_pages import adminPage
			adminPage()
		else:
			from ui_pages import userPage
			userPage()
	else:
		ui.notify("Weak Password. Please try again.")

def checkAns(username, curr, new):
	result = validateInput(curr)
	if (result != ""):
		ui.notify(result)
		return
		
	result2 = validateInput(new)
	if (result2 != ""):
		ui.notify(result2)
		return
		
	result = database.getSecurityAns(username)
	if result:
		storedAns = result[0]
		if bcrypt.checkpw(curr.encode("utf-8"), storedAns.encode("utf-8")):
			hashednewAns = createHash(new)
			database.updateSecurityAns(username, hashednewAns)
			ui.notify("Security Answer changed")
			if database.isAdmin(username):
				from ui_pages import adminPage
				adminPage()
			else:
				from ui_pages import userPage
				userPage()
		else:
			ui.notify("Incorrect current answer")
			from ui_pages import changeAns
			changeAns(username)
	else:
		ui.notify("Username does not exist")
		if database.isAdmin(username):
			from ui_pages import adminPage
			adminPage()
		else:
			from ui_pages import userPage
			userPage()

def storeFeedback(username, feedback):
	result = validateInput(feedback)
	if (result != ""):
		ui.notify(result)
		return
	
	if (len(feedback) > 1000):
		ui.notify("Feedback cannot be longer than 1000 characters")
		return
	
	database.insertFeedback(username, feedback)
	ui.notify("Thank you for the feedback")
