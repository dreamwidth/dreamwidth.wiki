1. Definition
```sql
CREATE TABLE userusage (
    userid INT UNSIGNED NOT NULL,
    PRIMARY KEY (userid),
    timecreate DATETIME NOT NULL,
    timeupdate DATETIME,
    timecheck DATETIME,
    lastitemid INT UNSIGNED NOT NULL DEFAULT '0',

    INDEX (timeupdate)
)
```