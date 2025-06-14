1. Definition
```sql
CREATE TABLE jablastseen (
    userid     INT UNSIGNED NOT NULL PRIMARY KEY,
    presence   BLOB,
    time       INT UNSIGNED NOT NULL,
    motd_ver   INT UNSIGNED
)
```