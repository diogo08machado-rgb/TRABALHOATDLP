# Registo de Cliques

## Overview

A web application for recording button clicks, developed as an academic project for ATD and LP disciplines (Modules 0785 and 0787). The application features a main page with 4 registration buttons, a daily sequential counter that resets each day, automatic date/time recording, and a history view page. Built with Python Flask backend, SQLite database, and a vanilla JavaScript frontend.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Backend Architecture
- **Framework:** Flask (Python) serves as the web framework
- **Entry Point:** `app.py` handles all routing and business logic
- **Database Module:** `database.py` contains database initialization logic, separated from the main application

### Frontend Architecture
- **Template Engine:** Jinja2 (Flask's default) for server-side rendering
- **Structure:** Two HTML templates in `/templates` - main page (`index.html`) and history view (`ver_cliques.html`)
- **Static Assets:** CSS and JavaScript files in `/static` directory
- **Client Communication:** Fetch API for asynchronous POST requests to register clicks

### Data Storage
- **Database:** SQLite with a single `cliques.db` file
- **Schema:** One table `cliques` with columns:
  - `id` (INTEGER PRIMARY KEY AUTOINCREMENT)
  - `botao_identificado` (TEXT) - identifies which button was clicked
  - `sequencial_dia` (INTEGER) - daily sequential counter
  - `data_hora` (TEXT) - timestamp of the click

### Business Logic
- Daily sequential counter resets each day automatically
- Counter calculated by finding MAX(sequencial_dia) for current date and incrementing

### API Endpoints
- `GET /` - Renders main page with buttons
- `POST /registar_clique` - Registers a click (expects JSON with `botao` field)
- `GET /ver_cliques` - Displays click history (route referenced but implementation incomplete in provided code)

### Known Issues in Codebase
- `app.py` is incomplete - missing `conn.commit()`, `conn.close()`, return statement, and the `/ver_cliques` route implementation
- JavaScript in `script.js` calls `/clicar` endpoint but backend defines `/registar_clique`
- `main.py` is empty
- Duplicate requirements files (`requirements.txt` and `requeriments.txt`)

## External Dependencies

### Python Packages
- **Flask** - Web framework for routing, templating, and request handling

### Database
- **SQLite** - File-based relational database (no external server required)

### Frontend Libraries
- None - Uses vanilla HTML5, CSS3, and JavaScript only