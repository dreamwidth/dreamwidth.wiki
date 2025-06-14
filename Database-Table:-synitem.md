1. Definition
```sql
CREATE TABLE synitem (
    userid  INT UNSIGNED NOT NULL,
    item   CHAR(22),    # base64digest of rss $item
    dateadd DATETIME NOT NULL,

    INDEX (userid, item(3)),
    INDEX (userid, dateadd)
)
```