1. Definition
```sql
CREATE TABLE usersearch_packdata (
    userid      INT UNSIGNED NOT NULL PRIMARY KEY,
    packed      CHAR(8) BINARY,
    mtime       INT UNSIGNED NOT NULL,
    good_until  INT UNSIGNED,

    INDEX (mtime),
    INDEX (good_until)
)
```