import os
from flask import Flask, render_template, request, redirect, url_for, flash, send_file
import boto3
from botocore.exceptions import ClientError
from dotenv import load_dotenv
from io import BytesIO

load_dotenv()
app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY", "change-this-before-deployment")

BUCKET_NAME = os.getenv("AWS_S3_BUCKET")
AWS_REGION = os.getenv("AWS_REGION", "ap-south-1")

def get_s3():
    return boto3.client("s3", region_name=AWS_REGION)

@app.route("/")
def index():
    objects = []
    error = None
    if not BUCKET_NAME:
        error = "Set AWS_S3_BUCKET in your local .env file to your private S3 bucket name."
    else:
        try:
            response = get_s3().list_objects_v2(Bucket=BUCKET_NAME)
            objects = response.get("Contents", [])
        except ClientError as exc:
            error = exc.response.get("Error", {}).get("Message", "Could not access S3.")
    return render_template("index.html", objects=objects, error=error, bucket=BUCKET_NAME)

@app.route("/upload", methods=["POST"])
def upload():
    file = request.files.get("file")
    if not BUCKET_NAME:
        flash("Configure AWS_S3_BUCKET in your .env file first.")
    elif not file or not file.filename:
        flash("Choose a file to upload.")
    else:
        try:
            get_s3().upload_fileobj(file, BUCKET_NAME, file.filename)
            flash(f"Uploaded {file.filename} successfully.")
        except ClientError as exc:
            flash(f"Upload failed: {exc.response.get('Error', {}).get('Message', 'S3 error')}")
    return redirect(url_for("index"))

@app.route("/download/<path:key>")
def download(key):
    try:
        response = get_s3().get_object(Bucket=BUCKET_NAME, Key=key)
        return send_file(BytesIO(response["Body"].read()), download_name=key.split("/")[-1], as_attachment=True)
    except (ClientError, TypeError) as exc:
        flash(f"Download failed: {exc}")
        return redirect(url_for("index"))

@app.route("/delete/<path:key>", methods=["POST"])
def delete(key):
    try:
        get_s3().delete_object(Bucket=BUCKET_NAME, Key=key)
        flash(f"Deleted {key}.")
    except ClientError as exc:
        flash(f"Delete failed: {exc.response.get('Error', {}).get('Message', 'S3 error')}")
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=False)
