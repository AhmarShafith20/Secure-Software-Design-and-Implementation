import bleach
import re
import bcrypt


def validateInput(string):
	if (string.strip() == ""):
		return "Input cannot be empty"
	
	finalString = bleach.clean(string)
	
	if finalString != string:
		return "Invalid input"
		
	if not re.match(r'^[A-Za-z0-9 .,!?@#$%&*()-_]*$', string):
        	return "Invalid input"
	
	return ""

def validateUsername(username):
	if username.strip() == "":
		return "Input cannot be empty"
		
	if not re.match("^[A-Za-z0-9]+$", username):
		return "Username can only contain letters and numbers"
		
	return ""

def passLength(inputPass):
	if (len(inputPass) >= 12 and len(inputPass) <= 16):
		return True
	else:
		return False

def capital(inputPass):
	count = 0
	for c in inputPass:
		if(c.isupper()):
			count = count + 1
	if(count >= 1):
		return True
	else:
		return False

def numeric(inputPass):
	count = 0
	for c in inputPass:
		if(c.isdigit()):
			count = count + 1
	if(count >= 1):
		return True
	else:
		return False

def special(inputPass):
	count = 0
	for c in inputPass:
		if(not(c.isdigit()) and not(c.isalpha()) and c != ' '):
			count = count + 1
	if(count >= 1):
		return True
	else:
		return False

def validatePassword(password):
	missing = ""
	if not (passLength(password)):
		missing += "Password must be 12 to 18 charcaters."
	if not (capital(password)):
		missing += " Password must contain atleast 2 capital letters."
	if not (numeric(password)):
		missing += " Password must contain atleast 2 digits."
	if not (special(password)):
		missing += " Password must contain atleast 2 special characters."
	
	return missing

def createHash(inputPass):
	bytesPass = inputPass.encode('utf-8')
	salt = bcrypt.gensalt()
	hashedPass = bcrypt.hashpw(bytesPass, salt)
	return hashedPass.decode('utf-8')

def hashAns(answer):
	bytes = answer.encode("utf-8")
	salt = bcrypt.gensalt()
	hashed = bcrypt.hashpw(bytes, salt)
	return hashed.decode("utf-8")
