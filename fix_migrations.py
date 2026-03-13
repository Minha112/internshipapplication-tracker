import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'internship_tracker.settings')
django.setup()

from django.db import connection

with connection.cursor() as cursor:
    # Remove old migration record
    cursor.execute("DELETE FROM django_migrations WHERE app='applications'")
    print("Cleared old migration records for 'applications'.")

    # Drop old Application table if it exists
    cursor.execute("SHOW TABLES LIKE 'applications_application'")
    if cursor.fetchone():
        cursor.execute("DROP TABLE applications_application")
        print("Dropped old 'applications_application' table.")
    else:
        print("Old table not found, skipping drop.")

print("Done. Now run: python manage.py migrate")
