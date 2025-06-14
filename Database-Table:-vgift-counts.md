1. Definition
```sql
CREATE TABLE vgift_counts (
    vgiftid    INT UNSIGNED NOT NULL,
    count      INT UNSIGNED NOT NULL DEFAULT 0,

    PRIMARY KEY (vgiftid)
)
```