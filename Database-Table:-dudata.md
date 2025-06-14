1. Definition
```sql
CREATE TABLE dudata (
    userid   INT UNSIGNED NOT NULL,
    area     CHAR(1) NOT NULL,
    areaid   INT UNSIGNED NOT NULL,
    bytes    MEDIUMINT UNSIGNED NOT NULL,

    PRIMARY KEY (userid, area, areaid)
)
```