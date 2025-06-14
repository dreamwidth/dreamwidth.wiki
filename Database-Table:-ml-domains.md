1. Definition
```sql
CREATE TABLE ml_domains (
    dmid TINYINT UNSIGNED NOT NULL,
    PRIMARY KEY (dmid),
    type VARCHAR(30) NOT NULL,
    args VARCHAR(255) NOT NULL DEFAULT '',

    UNIQUE (type,args)
)
```