# YZGM2 Project

This is a Django project for the YZGM2 course.

## Installation

1. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
2. Install dependencies (if you have a requirements.txt):
   ```bash
   pip install django
   ```
3. Run migrations:
   ```bash
   python manage.py migrate
   ```
4. Start the server:
   ```bash
   python manage.py runserver
   ```

## Structure
- `account`: Account management app
- `ders_programi`: Schedule management app 
- `kapi_isimligi`: Signage/Labelling app
- `sinav_programi`: Exam schedule management app
