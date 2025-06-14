1. Definition
```sql
CREATE TABLE s2compiled (
    s2lid INT UNSIGNED NOT NULL,
    PRIMARY KEY (s2lid),
    comptime INT UNSIGNED NOT NULL,
    compdata MEDIUMBLOB
)
```