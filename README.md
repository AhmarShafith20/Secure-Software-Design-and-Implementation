# Secure Software Design and Implementation
 
## Team Members
- Harshith Mahendra  
- Ahmar Shafith  
- Abdul Gafoorkhan  
- Azhan Malik  

## Project Overview

This project is a secure web application built using **NiceGUI** and **SQLite**, designed to demonstrate secure software development practices across the full Software Development Life Cycle (SDLC).

The system includes:
- Role-based authentication (Admin and User)
- User account management (create, delete, update credentials)
- Secure password reset (security question-based)
- Feedback submission system
- Admin dashboard for managing users and feedback

Security was treated as a **core design principle**, not an afterthought.


## Security Objectives

The main goal of this project is to design and implement a system that mitigates common software security vulnerabilities, including:

- SQL Injection
- Cross-Site Scripting (XSS)
- Weak password storage
- Privilege escalation
- Account takeover attacks


## Technologies Used

- Python
- NiceGUI (Frontend framework)
- SQLite (Database)
- bcrypt (Password hashing)
- bleach (Input sanitization)


## SDLC Approach: Agile

We followed the **Agile methodology**, allowing iterative development and continuous security improvements across sprints.

| Sprint | Focus | Security Implementation |
|--------|------|--------------------------|
| Sprint 1 | Authentication & Database | Password hashing (bcrypt), parameterized queries, password policy enforcement |
| Sprint 2 | Input Handling | XSS prevention using `bleach.clean()`, validation of all inputs, hashing security answers |
| Sprint 3 | Access Control | Role-based access control, privilege escalation prevention |
| Sprint 4 | Testing & Review | CWE mapping, attack surface analysis, manual security testing |


## Threat Model / Attack Surface

| Entry Point | Threat |
|------------|--------|
| Login fields | Brute force, credential stuffing, SQL injection |
| Forgot password | Account takeover via security question guessing |
| User management | Unauthorized access / privilege escalation |
| Feedback input | Stored XSS attacks |
| Password change | Account takeover attempts |


## Security Controls Implemented

- ✔ Parameterized SQL queries to prevent SQL Injection
- ✔ Password hashing using bcrypt
- ✔ Input sanitization using bleach
- ✔ Server-side role verification (Admin/User separation)
- ✔ Validation on all user inputs
- ✔ Secure handling of sensitive data
