<<<<<<< HEAD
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

## Product Catalogue Management (Super Admin / Branch Manager)

Logged-in **Super Admin** and **Branch Manager** accounts now get a
"Products" section in their dashboard sidebar (`/dashboard/products/`)
to manage the `Product` table that checkout validates orders against:

- **Super Admin** sees every branch's products, can add a product for
  one specific branch or leave the branch blank to publish it across
  every branch at once, and can filter the list by branch/category.
- **Branch Manager** only ever sees and edits products pinned to their
  own branch — the branch field is not shown to them and is enforced
  server-side on every create/edit, so they can never touch another
  branch's catalogue.
- Each product has a name, category, description, short tagline,
  price, optional "was" price (struck-through discount), a photo
  upload, and an active/hidden toggle — no code changes needed to add
  new stock.

This introduces `Pillow` as a dependency (for image uploads) and a
`MEDIA_URL` / `MEDIA_ROOT` setting so uploaded photos are served from
`/media/` in development. Run `pip install -r requirements.txt` again
after pulling this change, then `python manage.py migrate`.

Note: the public storefront (`store/static/store/script.js`) still
renders its own hardcoded product list independent of this table, so
newly added products land in the database and are ready for the
storefront to be wired up to them, but won't appear on the site itself
until that's done as a separate step.
=======
# meat_project
>>>>>>> 29d0bf53632cef8165d2018b7cc2d706d4549bdf
