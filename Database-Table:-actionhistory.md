1. Definition
```sql
CREATE TABLE actionhistory (
    time      INT UNSIGNED NOT NULL,
    clusterid TINYINT UNSIGNED NOT NULL,
    what      CHAR(2) NOT NULL,
    count     INT UNSIGNED NOT NULL DEFAULT 0,

    INDEX(time)
)
```