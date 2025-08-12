:: Resets the database

:: Delete existing db file
del media.db

:: Create new db
sqlite3 media.db < database-schema.sql