1. Definition
```sql
CREATE TABLE import_status (
    userid INT UNSIGNED NOT NULL,
    import_status_id INT UNSIGNED NOT NULL,
    status BLOB,

    PRIMARY KEY (userid, import_status_id)
)
```