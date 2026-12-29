# PEETHA Dynamic Website (Django)

A dynamic B2B timber-supply website with:
- Public home, about, product catalogue, product detail and enquiry pages.
- Product management through Django Admin (add/edit/delete, image upload, category, availability and featured status).
- Enquiry form saved to the database.
- Enquiry management in Admin (search, filter, update status and internal notes).
- Editable company details through Site Settings in Admin.
- Django CSRF protection, password validation, secure session cookie settings for production, and server-side form validation.

## 1. Run locally (Windows)

Install Python 3.10+.

Open PowerShell in this folder:

```powershell
py -m venv .venv
.venv\\Scripts\\Activate.ps1
pip install -r requirements.txt
py manage.py migrate
py manage.py createsuperuser
py manage.py runserver
```

Open:
- Website: http://127.0.0.1:8000/
- Admin: http://127.0.0.1:8000/admin/

Log in with the superuser credentials you created.

## 2. Set up the website

In Admin:
1. Add a **Site settings** record. Fill company email, phone, WhatsApp number, address and about text.
2. Add products with accurate product name, category, description and photos.
3. Mark products as Featured and Available where appropriate.
4. Open Enquiries to view incoming enquiries, update status and add private admin notes.

No real PEETHA contact details, stock claims, timber species or prices have been invented. Add only verified business information.

## 3. Production deployment

This is a Django application; it cannot be deployed by dragging the folder into Netlify like a static website. Deploy it to a Python host such as Render, Railway, or a VPS, and use a managed PostgreSQL database for production.

Before public launch:
- Set `DJANGO_DEBUG=False`.
- Set a long random `DJANGO_SECRET_KEY` environment variable.
- Set `DJANGO_ALLOWED_HOSTS` to your actual domain and host names, comma-separated.
- Configure HTTPS and `DJANGO_SECURE_SSL_REDIRECT=True`.
- Configure persistent media storage for uploaded product images. The included local media folder is suitable for development, not ephemeral production containers.
- Replace SQLite with PostgreSQL in `peetha_project/settings.py` and install the PostgreSQL driver for your selected host.
- Run `python manage.py collectstatic` and `python manage.py migrate`.
- Create an admin account with `python manage.py createsuperuser`.
- Back up the database and uploaded media regularly.

A typical start command on a Python host is:
`gunicorn peetha_project.wsgi:application`

## 4. Scope note

This is a working dynamic website starter with a database-backed catalogue and enquiry management. It does not implement online payments, customer accounts, automated email/SMS, inventory/warehouse accounting, or a separate custom dashboard. Django Admin provides the secure management interface for the current scope. Add those modules only when business requirements and workflows are confirmed.
