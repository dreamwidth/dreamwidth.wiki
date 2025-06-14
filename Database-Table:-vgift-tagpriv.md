1. Definition
```sql
CREATE TABLE vgift_tagpriv (
    tagid      INT UNSIGNED NOT NULL,
    prlid      SMALLINT UNSIGNED NOT NULL,
    arg        VARCHAR(40),

    PRIMARY KEY (tagid, prlid, arg),
    INDEX (tagid)
)
```