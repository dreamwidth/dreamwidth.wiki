1. Definition
```sql
CREATE TABLE vgift_tags (
    tagid      INT UNSIGNED NOT NULL,
    vgiftid    INT UNSIGNED NOT NULL,

    PRIMARY KEY (tagid, vgiftid),
    INDEX (vgiftid),
    INDEX (tagid)
)
```