#!/bin/sh


echo "Waiting for database to be ready..."
while ! nc -z db 5432; do
  sleep 1
done
echo "Database is ready!"

echo "Running migrations..."
python manage.py makemigrations
python manage.py migrate

echo "Starting Supervisor ()..."
exec supervisord -n -c /etc/supervisor/conf.d/supervisord.conf