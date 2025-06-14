1. Definition
```sql
CREATE TABLE active_user_summary (
    year      SMALLINT NOT NULL,
    month     TINYINT NOT NULL,
    day       TINYINT NOT NULL,
    hour      TINYINT NOT NULL,
    clusterid TINYINT UNSIGNED NOT NULL,
    type      CHAR(1) NOT NULL,
    count     INT UNSIGNED NOT NULL DEFAULT 0,

    PRIMARY KEY (year, month, day, hour, clusterid, type)
)
```