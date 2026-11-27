# Facebook Profile Page Clone (Django)

Profile page with **profile picture upload**, cover photo upload, intro details and posts.

## Run it
```bash
python -m venv venv
venv\Scripts\activate          # Windows   (Mac/Linux: source venv/bin/activate)
pip install -r requirements.txt
python manage.py makemigrations profiles
python manage.py migrate
python manage.py runserver
```
Open http://127.0.0.1:8000/

## Static & Media files
- `static/`  -> CSS / JS shipped with the project (`STATIC_URL`, `STATICFILES_DIRS`, `STATIC_ROOT`)
- `media/`   -> files uploaded by users (`MEDIA_URL`, `MEDIA_ROOT`); served in `config/urls.py` when `DEBUG=True`
- `ImageField` needs **Pillow**.
