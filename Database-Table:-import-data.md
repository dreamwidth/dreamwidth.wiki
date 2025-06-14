1. Definition
```sql
CREATE TABLE import_data (
    userid INT UNSIGNED NOT NULL,
    import_data_id INT UNSIGNED NOT NULL,
    hostname VARCHAR(255),
    username VARCHAR(255),
    usejournal VARCHAR(255),
    password_md5 VARCHAR(255),
    groupmap BLOB,
    options BLOB,

    PRIMARY KEY (userid, import_data_id),
    INDEX (import_data_id)
)
```