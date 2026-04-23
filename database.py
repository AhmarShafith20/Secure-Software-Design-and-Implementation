import sqlite3


def createDB():
	connection = sqlite3.connect("accounts.db")
	cursor = connection.cursor()
	query = """CREATE TABLE IF NOT EXISTS accounts(id INTEGER PRIMARY KEY AUTOINCREMENT, username CHAR(255) UNIQUE NOT NULL, hashedPass CHAR(255) NOT NULL, role CHAR(255) NOT NULL, securityAns CHAR(1000) NOT NULL)"""
	cursor.execute(query)
	connection.commit()
	connection.close()

def createFeedbackTable():
	connection = sqlite3.connect("accounts.db")
	cursor = connection.cursor()
	query = """CREATE TABLE IF NOT EXISTS feedback(id INTEGER PRIMARY KEY AUTOINCREMENT, username CHAR(255) NOT NULL, feedback CHAR (1000) NOT NULL)"""
	cursor.execute(query)
	connection.commit()
	connection.close()

def checkAdmin():
	connection = sqlite3.connect("accounts.db")
	cursor = connection.cursor()
	query = """SELECT * FROM accounts WHERE role='admin'"""
	cursor.execute(query)
	result = cursor.fetchone()
	connection.close()
	return result is not None

def isAdmin(username):
	connection = sqlite3.connect("accounts.db")
	cursor = connection.cursor()
	query = """SELECT role FROM accounts WHERE username=?"""
	cursor.execute(query, (username,))
	result = cursor.fetchone()
	connection.close()
	if result:
		return result[0] == "admin"

def insertAccount(username, hashed, role, hashedAns):
	connection = sqlite3.connect("accounts.db")
	cursor = connection.cursor()
	query = """INSERT INTO accounts (username, hashedPass, role, securityAns) VALUES (?,?,?,?)"""
	cursor.execute(query, (username, hashed, role, hashedAns))
	connection.commit()
	connection.close()

def getAccount(username):
	connection = sqlite3.connect("accounts.db")
	cursor = connection.cursor()
	query = """SELECT hashedPass, role FROM accounts WHERE username=?"""
	cursor.execute(query, (username,))
	result = cursor.fetchone()
	connection.close()
	return result

def getSecurityAns(username):
	connection = sqlite3.connect("accounts.db")
	cursor = connection.cursor()
	query = """SELECT securityAns FROM accounts WHERE username=?"""
	cursor.execute(query, (username,))
	result = cursor.fetchone()
	connection.close()
	return result

def updatePassword(username, hashed):
	connection = sqlite3.connect("accounts.db")
	cursor = connection.cursor()
	query = """UPDATE accounts SET hashedPass=? WHERE username=?"""
	cursor.execute(query, (hashed, username))
	connection.commit()
	connection.close()

def updateSecurityAns(username, hashedAns):
	connection = sqlite3.connect("accounts.db")
	cursor = connection.cursor()
	query = """UPDATE accounts SET securityAns=? WHERE username=?"""
	cursor.execute(query, (hashedAns, username,))
	connection.commit()
	connection.close()

def deleteAccount(username):
	connection = sqlite3.connect("accounts.db")
	cursor = connection.cursor()
	query = """DELETE FROM accounts WHERE username=?"""
	cursor.execute(query, (username,))
	connection.commit()
	connection.close()

def getRoleOf(username):
	connection = sqlite3.connect("accounts.db")
	cursor = connection.cursor()
	query = """SELECT role FROM accounts WHERE username=?"""
	cursor.execute(query, (username,))
	result = cursor.fetchone()
	connection.close()
	return result

def insertFeedback(username, feedback):
	connection = sqlite3.connect("accounts.db")
	cursor = connection.cursor()
	query = """INSERT INTO feedback (username, feedback) VALUES (?, ?)"""
	cursor.execute(query, (username, feedback))
	connection.commit()
	connection.close()

def getAllFeedback():
	connection = sqlite3.connect("accounts.db")
	cursor = connection.cursor()
	query = """SELECT username, feedback FROM feedback"""
	cursor.execute(query)
	results = cursor.fetchall()
	connection.close()
	return results
