# MeatBox — Django Project

This is the original MeatBox static site (HTML/CSS/JS) converted into a
Django project. The UI/design is unchanged — all markup, styling, fonts,
inline SVGs and the client-side cart JavaScript are the same as the
original; only the delivery mechanism changed (Django template + the
static files app).

## Structure

```
meatbox_project/
├── manage.py
├── requirements.txt
├── meatbox_project/         # project settings, root urls
│   ├── settings.py
│   ├── urls.py
│   └── ...
└── store/                   # app that serves the site
    ├── views.py             # index view renders the template
    ├── urls.py               # '' -> index
    ├── templates/store/index.html   # original index.html (Django static tags added)
    └── static/store/
        ├── style.css        # unchanged
        └── script.js        # unchanged (cart, tabs, product data all client-side)
```

## Run it

```bash
python -m venv venv
source venv/bin/activate        # venv\Scripts\activate on Windows
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Then open http://127.0.0.1:8000/

## Notes

- The product catalogue, cart, tabs and search are still handled entirely
  in `script.js` on the client side, exactly as in the original site —
  nothing server-side was added for these, to avoid touching the UI or
  behavior.
- `STATIC_ROOT` is set to `staticfiles/` for `python manage.py collectstatic`
  when deploying.
- No database models were introduced; `db.sqlite3` (created after
  `migrate`) only backs Django's built-in admin/auth/session apps.
