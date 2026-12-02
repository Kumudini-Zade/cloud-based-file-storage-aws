# CloudVault — Cloud-Based File Storage System using AWS

A beginner-friendly Flask web application intended to upload, list, download, and delete files in an Amazon S3 bucket.

## Important
This is starter project code, not a deployed or verified working application. You must configure AWS and test it before using it.

## Files
- `app.py` — Flask routes and S3 operations
- `templates/index.html` — web page
- `static/style.css` — page styling
- `.env.example` — example configuration (do not put secrets here)

## Run locally
1. Install Python 3.10 or newer.
2. Create and activate a virtual environment.
3. Install dependencies: `pip install -r requirements.txt`
4. Copy `.env.example` to `.env` and set your S3 bucket name and region.
5. Configure AWS credentials securely using AWS CLI (`aws configure`) or an IAM role. Use an IAM identity with only the permissions needed for your bucket.
6. Run `python app.py` and open `http://127.0.0.1:5000`.

## Security
- Keep your S3 bucket private.
- Never commit AWS access keys, secret keys, or `.env` to GitHub.
- Do not use the Flask development server for production deployment.
