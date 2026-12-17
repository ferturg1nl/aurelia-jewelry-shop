# AURÉLIA — Fine Jewellery Online Shop

A learning project: a storefront for a fine jewellery house. The site is built with **HTML and CSS only** — no JavaScript, no build tools and no backend.

## Pages and files

| File | What it does |
| --- | --- |
| `index.html` | Home page: hero, collections, a catalogue of 18 jewellery pieces, mood finder, about the house, reviews, FAQ, cart, favourites and quick view. |
| `register.html` | Sign-up and sign-in page with tab switching and form validation. |
| `css/style.css` | All styles, responsive layout and animations. |
| `assets/fonts/` | Local Manrope and Cormorant Garamond fonts. |
| `images/` | Cover, atelier photo and 18 product photos. |

## Features

- A catalogue of 18 pieces: rings, earrings, necklaces and bracelets.
- Category filter built with CSS radio buttons.
- Favourites: a heart on each card, a counter and a side panel.
- Cart: add and remove items, with a counter in the header.
- Quick view for every piece in a modal window.
- Mood finder with four options.
- Mobile menu that closes after a link is selected.
- Sign-up and sign-in forms with tab switching.
- Responsive layout for desktop, tablet and mobile.

## How to open

Open `index.html` in a browser, or start a local server:

```bash
python3 -m http.server 3000
```

Then open `http://localhost:3000`.

## Good to know

- The cart, favourites and filter are powered by CSS. They reset when the page reloads.
- The sign-up form checks the fields and shows a success window, but **does not send data**. Saving an account needs a server.
- There is no JavaScript or database in this project: it uses HTML and CSS only.

## Coursework diagrams

These files are for the course assignment and are not used by the website.

- `images/diagram.png` — system diagram (Frontend, Backend, Database) made in Excalidraw.
- `images/database.png` — database diagram (`products`, `users`, `orders`) made in dbdiagram.io.
- `diagram.excalidraw` — the Excalidraw source file for the system diagram.

![System diagram](images/diagram.png)

![Database diagram](images/database.png)

## Backend (Python, planned)

The site above is only the frontend. The backend is a small Python program in `backend/`. It is not live on GitHub Pages, because GitHub Pages serves only static files. To run it, install Flask and start the server:

```bash
pip install -r backend/requirements.txt
python backend/server.py
```

The backend uses SQLite (`aurelia.db`) and the three tables from the database diagram: `products`, `users` and `orders`. It exposes these routes:

- `GET /products` — list all products.
- `GET /products/<id>` — one product.
- `POST /register` — create a user.
- `POST /orders` — create an order (who, what, how many).
- `GET /orders/<user_id>` — orders for one user.

The SQL schema is in `backend/schema.sql`.

## Author

Student code: ____________
