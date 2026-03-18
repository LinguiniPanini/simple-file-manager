#!/usr/bin/env bash
set -euo pipefail

: "${S3_BUCKET:?Falta S3_BUCKET}"

export DEBIAN_FRONTEND=noninteractive
apt-get update -y
apt-get install -y python3 python3-pip python3-venv

mkdir -p /var/www/app/templates
cp /tmp/app/app.py /var/www/app/
cp /tmp/app/templates/index.html /var/www/app/templates/
cp /tmp/app/requirements.txt /var/www/app/

cd /var/www/app
python3 -m venv venv
./venv/bin/pip install -r requirements.txt

pkill -f "flask run" || true
S3_BUCKET="${S3_BUCKET}" nohup ./venv/bin/flask run --host=0.0.0.0 --port=80 > /var/log/flask-app.log 2>&1 &

echo "App corriendo en puerto 80. Logs: tail -f /var/log/flask-app.log"