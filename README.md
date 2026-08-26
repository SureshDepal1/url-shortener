# URL Shortener

A small Flask URL shortener with a browser interface and a JSON API. Short URL mappings are stored in a local SQLite database.

## Requirements

- Python 3.9 or newer
- Flask

## Setup

From the project root, create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install Flask:

```powershell
python -m pip install Flask
```

## Run

Start the application from the `url-shortener` directory:

```powershell
Set-Location .\url-shortener
python .\app.py
```

Open http://127.0.0.1:5000 in a browser. The first run creates `url-shortener/urls.db` automatically.

## Usage

Enter a URL in the form and select **Shorten URL**. The generated short link redirects to the original URL.

### API

Create a short URL with:

```powershell
Invoke-RestMethod `
  -Uri http://127.0.0.1:5000/shorten `
  -Method Post `
  -ContentType 'application/json' `
  -Body '{"url":"https://example.com"}'
```

Example response:

```json
{
  "short_code": "a1B2c3",
  "short_url": "http://127.0.0.1:5000/a1B2c3"
}
```

The redirect endpoint is `GET /<short_code>`.

## Project structure

```text
templates/
  index.html          Browser interface
url-shortener/
  app.py              Flask application and API routes
  urls.db             Generated SQLite database (ignored by Git)
README.md
```

## Notes

- The development server runs with Flask debug mode enabled.
- URL validation is currently minimal; the service stores the URL supplied in the request.
- Stop the server with `Ctrl+C`.
