# Hello Django

A small Django learning project with an Iron Man theme. It has a few static pages and an **Armory** page that lists Iron Man suits stored in the database. Everything is styled with a custom "Stark HUD" theme built on Tailwind CSS.

## Features

- **Website pages:** Home, About and Contact, all sharing one base layout with a sticky navigation bar.
- **Armory (`/ironman/`):** lists every `IronManSuit` record as a card grid and shows a count of how many suits there are.
- **Admin:** suits are added and edited in the Django admin, including an image upload for each suit.
- **Stark HUD theme:** a dark theme with glass panels, an animated background and custom fonts (Orbitron, Rajdhani), built with Tailwind CSS v4 through `django-tailwind`.

## Tech stack

- Python 3.12
- Django
- django-tailwind (Tailwind CSS v4, daisyUI)
- Pillow, for suit image uploads
- SQLite

## Project structure

```text
.
├── requirements.txt
└── hello_django/
    ├── manage.py
    ├── hello_django/        # Project settings, root URLs, website views
    ├── ironman/             # App: IronManSuit model, admin, Armory page
    ├── templates/
    │   ├── layout.html      # Shared base layout and navigation
    │   └── website/         # Home, About, Contact templates
    ├── static/style.css     # Fallback colours shown before Tailwind loads
    └── theme/               # django-tailwind app
        ├── static_src/src/styles.css   # Tailwind source: Stark HUD theme
        └── static/css/dist/styles.css  # Compiled CSS (committed)
```

## Getting started

1. Clone the repository and go into it:

   ```bash
   git clone https://github.com/hariom127/Hello_Django.git
   cd Hello_Django
   ```

2. Create and activate a virtual environment:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Create the database tables:

   ```bash
   cd hello_django
   python manage.py migrate
   ```

5. Create an admin user, so you can add suits:

   ```bash
   python manage.py createsuperuser
   ```

6. Start the development server:

   ```bash
   python manage.py runserver
   ```

Then open http://127.0.0.1:8000/.

The compiled Tailwind CSS is committed to the repository, so you don't need Node.js just to run the site.

## Pages

| URL | Page |
| --- | --- |
| `/` | Home |
| `/about/` | About |
| `/contact/` | Contact |
| `/ironman/` | Armory: list of all suits |
| `/admin/` | Django admin |

## Adding suits

1. Sign in at http://127.0.0.1:8000/admin/ with the user you created.
2. Open **Iron man suits** and click **Add**.
3. Fill in the name, description and type (Mark I to Mark X), then upload an image.

Uploaded images are saved under `hello_django/media/ironman/`. While `DEBUG` is on, Django serves them at `/media/`.

## Editing the styles

The theme lives in `hello_django/theme/static_src/src/styles.css`. After changing it, or after adding new Tailwind classes to a template, rebuild the CSS. This needs Node.js:

```bash
cd hello_django
python manage.py tailwind install   # first time only
python manage.py tailwind start     # rebuilds on every change while you work
```

For a one-off production build, run `python manage.py tailwind build`. Commit the updated `theme/static/css/dist/styles.css` along with your template changes.

## Notes

This project is set up for local development only. `DEBUG` is on and the secret key is stored in `settings.py`. Move both into environment variables before deploying it anywhere.
