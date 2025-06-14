1. Definition
```sql
CREATE TABLE procnotify (
    nid   INT UNSIGNED NOT NULL AUTO_INCREMENT,
    PRIMARY KEY (nid),
    cmd   VARCHAR(50),
    args  VARCHAR(255)
)
```