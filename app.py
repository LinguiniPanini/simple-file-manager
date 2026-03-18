import os

import boto3
from flask import Flask, render_template, request, redirect, url_for, Response
from werkzeug.utils import secure_filename

S3_BUCKET = os.environ.get("S3_BUCKET", "simple-file-manager-bucket")
AWS_REGION = os.environ.get("AWS_REGION", "us-east-1")

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 50 * 1024 * 1024  # 50 MB

s3 = boto3.client("s3", region_name=AWS_REGION)


def format_size(size_bytes):
    """Convierte bytes a formato legible (KB, MB)."""
    if size_bytes < 1024:
        return f"{size_bytes} B"
    elif size_bytes < 1024 * 1024:
        return f"{size_bytes / 1024:.1f} KB"
    else:
        return f"{size_bytes / (1024 * 1024):.1f} MB"


@app.route("/")
def index():
    response = s3.list_objects_v2(Bucket=S3_BUCKET)
    objects = response.get("Contents", [])

    files = []
    for obj in objects:
        files.append({
            "name": obj["Key"],
            "size": format_size(obj["Size"]),
            "date": obj["LastModified"].strftime("%d/%m/%Y %H:%M"),
        })

    return render_template("index.html", files=files)


@app.route("/upload", methods=["POST"])
def upload():
    file = request.files.get("file")
    if not file or file.filename == "":
        return redirect(url_for("index"))

    filename = secure_filename(file.filename)
    s3.put_object(Bucket=S3_BUCKET, Key=filename, Body=file.read())

    return redirect(url_for("index"))


@app.route("/download/<filename>")
def download(filename):
    response = s3.get_object(Bucket=S3_BUCKET, Key=filename)
    content = response["Body"].read()

    return Response(
        content,
        headers={
            "Content-Disposition": f'attachment; filename="{filename}"',
            "Content-Type": "application/octet-stream",
        },
    )


@app.route("/delete/<filename>", methods=["POST"])
def delete(filename):
    s3.delete_object(Bucket=S3_BUCKET, Key=filename)
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True)