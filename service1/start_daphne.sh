#!/bin/sh

echo "Starting Supervisor (which runs Daphne)..."
exec supervisord -n -c /etc/supervisor/conf.d/supervisord.conf