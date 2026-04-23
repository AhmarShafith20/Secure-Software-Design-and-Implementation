from nicegui import ui, app

import database
from auth import (
	checkAccount, logout, addAdmin, addUser, removeUser,
	checkSec, updatePasswordHandler, checkAns, storeFeedback
)

loader = None

def get_loader():
	global loader
	if loader is None:
		loader = ui.column()
	return loader


def mainMenu():
	l = get_loader()
	l.clear()
	with l:
		ui.label("Welcome to the Login Page: ")
		ui.label("Please enter the credentials: ")
		usernameField = ui.input("USERNAME")
		passwordField = ui.input("PASSWORD", password=True)
		ui.button("Submit", on_click=lambda: checkAccount(passwordField.value, usernameField.value))
		ui.button("Forgot Password?", on_click=forgotPassword)

def userPage():
	l = get_loader()
	l.clear()
	with l:
		username = app.storage.user.get('loggedIn', '')
		ui.label("Welcome to feedback Page")
		feedbackField = ui.input("FEEDBACK")
		ui.button("Submit", on_click=lambda: storeFeedback(username, feedbackField.value))
		ui.button("Change Password", on_click=lambda: changePassword(username))
		ui.button("Change Security Answer", on_click=lambda: changeAns(username))
		ui.button("Logout", on_click=logout)

def adminPage():
	if app.storage.user.get('role', '') != 'admin':
		ui.notify("Unauthorized access")
		mainMenu()
		return
	l = get_loader()
	l.clear()
	with l:
		ui.button("Add User", on_click=createUser)
		ui.button("Remove User", on_click=deleteUser)
		ui.button("View Feedbacks", on_click=viewFeedback)
		ui.button("Change Password", on_click=lambda: changePassword(app.storage.user.get('loggedIn', '')))
		ui.button("Change Security Answer", on_click=lambda: changeAns(app.storage.user.get('loggedIn', '')))
		ui.button("Logout", on_click=logout)

def makeAdmin():
	l = get_loader()
	l.clear()
	with l:
		ui.label("Create an admin account")
		usernameField = ui.input("USERNAME")
		passwordField = ui.input("PASSWORD", password=True)
		questionLabel = ui.label("What was the name of your first pet?")
		ansField = ui.input("Answer")
		ui.button("Submit", on_click=lambda: addAdmin(passwordField.value, usernameField.value, ansField.value))

def createUser():
	l = get_loader()
	l.clear()
	with l:
		ui.label("Create a new user")
		usernameField = ui.input("USERNAME")
		passwordField = ui.input("PASSWORD", password=True)
		questionLabel = ui.label("What was the name of your first pet?")
		ansField = ui.input("Answer")
		ui.button("Submit", on_click=lambda: addUser(usernameField.value, passwordField.value, ansField.value))
		ui.button("Back", on_click=adminPage)

def deleteUser():
	l = get_loader()
	l.clear()
	with l:
		ui.label("Delete a user account")
		usernameField = ui.input("Enter username to delete")
		ui.button("Delete", on_click=lambda: removeUser(usernameField.value))
		ui.button("Back", on_click=adminPage)

def viewFeedback():
	l = get_loader()
	l.clear()
	with l:
		ui.label("All Feedbacks: ")
		results = database.getAllFeedback()
		
		if not results:
			ui.label("No feedback available")
		else:
			for user, fb in results:
				ui.label(user + ": " + fb)
		ui.button("Back", on_click=adminPage)

def forgotPassword():
	l = get_loader()
	l.clear()
	with l:
		username = ui.input("USERNAME")
		ui.button("SUBMIT", on_click=lambda: checkSec(username.value))
		ui.button("Back", on_click=mainMenu)

def changePassword(username):
	l = get_loader()
	l.clear()
	with l:
		currentPass = ui.input("Current Password", password=True)
		newPass = ui.input("New Password", password=True)
		ui.button("Submit", on_click=lambda: updatePasswordHandler(username, currentPass.value, newPass.value))
		ui.button("Back", on_click=adminPage if database.isAdmin(username) else userPage)

def changeAns(username):
	l = get_loader()
	l.clear()
	with l:
		ui.label("Enter your current security answer:")
		ans = ui.input("Current Answer")
		newAns = ui.input("New Answer")
		ui.button("Submit", on_click=lambda: checkAns(username, ans.value, newAns.value))
		ui.button("Back", on_click=adminPage if database.isAdmin(username) else userPage)
