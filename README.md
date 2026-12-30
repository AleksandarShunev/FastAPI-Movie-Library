Movie Library API manages a catalog of movies and enriches them with aggregated rating data retrieved asynchronously from an external service in the background (OMDb). The project is  built with FastAPI as a final solo project for Telerik Academy Python Alpha program.

## Database setup

Requires MariaDB 10.x or newer.

1. Log in as root and create the database and tables:
   ```bash
   mariadb -u root -p < movie_library_schema.sql
   ```
2. Create a dedicated application user. The app only needs to read and
   modify rows, so it is not given permission to change the schema or
   access other databases (principle of least privilege):
   ```sql
   CREATE USER 'movie_app'@'localhost' IDENTIFIED BY 'your_password';
   GRANT SELECT, INSERT, UPDATE, DELETE ON movie_library_db.* TO 'movie_app'@'localhost';
   ```
3. Copy `.env.example` to `.env` and set `DB_USER=movie_app` and
   `DB_PASSWORD` to the password from step 2.