from nicegui import ui

import database
from ui_pages import mainMenu, makeAdmin
import os

@ui.page('/')
def start():
	if database.checkAdmin():
		mainMenu()
	else:
		makeAdmin()

if __name__ in {"__main__", "__mp_main__"}:
	if os.path.exists("accounts.db"):
		os.remove("accounts.db")
	database.createDB()
	database.createFeedbackTable()
	ui.run(storage_secret='abcdef123')
