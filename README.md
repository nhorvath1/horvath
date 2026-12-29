# Personal Website (Flask + Bootstrap + Frozen-Flask)

A clean, modern personal website built with **Flask**, **Bootstrap 5.3**, and **Frozen-Flask**, ready to deploy automatically to **GitHub Pages** via GitHub Actions.

## Features
- Responsive single-page layout (Hero, About, Highlights, Contact)
- Built-in light/dark mode toggle (`data-bs-theme`) saved in `localStorage` and respecting system preference with no flash on load
- Single-file content editing via [`data/site.json`](data/site.json)
- Custom `404.html` page and `.nojekyll` generated automatically
- Relative asset URLs so it works on both `<user>.github.io/<repo>/` and a custom domain
- Optional custom domain `CNAME` generation straight from `data/site.json`
- Automatic GitHub Pages deployment on every push to `main`

## 1. Local Setup (Windows PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

Open `http://127.0.0.1:5000` in your browser.

## 2. Customize Your Site

Edit [`data/site.json`](data/site.json) to update your:
- `name`, `initials`, `role`, `status`, `location`
- `headline`, `intro`, and `about` paragraphs
- `skills` and `highlights`
- `email` and `socials`
- `domain` (optional — leave empty until you connect a custom domain)

For design tweaks, edit [`static/css/custom.css`](static/css/custom.css). To add new pages later, create a new template extending `templates/base.html` and add a matching `@app.route(...)` in `app.py`.

## 3. Build Static Files Locally

```powershell
.\.venv\Scripts\python freeze.py
```

This generates the static site inside `build/` (which is gitignored).

## 4. Deploy to GitHub Pages

1. Create a **public** repository on GitHub (free GitHub Pages requires public repos).
2. Initialize Git and push to `main`:
   ```powershell
   git init
   git branch -M main
   git add .
   git commit -m "Initial personal website"
   git remote add origin https://github.com/<your-username>/<your-repo>.git
   git push -u origin main
   ```
3. On GitHub, go to **Settings → Pages → Build and deployment → Source** and choose **GitHub Actions**.
4. The workflow in [`.github/workflows/deploy.yml`](.github/workflows/deploy.yml) will automatically run `python freeze.py` and publish your site.

## 5. Connect a Custom Domain (Optional)

1. At your domain registrar, add DNS records:
   - **Apex domain (`yourdomain.com`)** — four `A` records:
     - `185.199.108.153`
     - `185.199.109.153`
     - `185.199.110.153`
     - `185.199.111.153`
   - **`www` subdomain (`www.yourdomain.com`)** — one `CNAME` record pointing to `<your-username>.github.io`.
2. Set `"domain": "yourdomain.com"` in `data/site.json` and push to `main` so `freeze.py` writes `build/CNAME` on every build.
3. On GitHub, go to **Settings → Pages → Custom domain**, enter `yourdomain.com`, save, and enable **Enforce HTTPS** once DNS propagates.
