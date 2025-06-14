1. Definition
```sql
CREATE TABLE s2compiled2 (
    userid INT UNSIGNED NOT NULL,
    s2lid INT UNSIGNED NOT NULL,
    PRIMARY KEY (userid, s2lid),

    comptime INT UNSIGNED NOT NULL,
    compdata MEDIUMBLOB
)
```