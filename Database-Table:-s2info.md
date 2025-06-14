1. Definition
```sql
CREATE TABLE s2info (
    s2lid INT UNSIGNED NOT NULL,
    infokey   VARCHAR(80) NOT NULL,
    value VARCHAR(255) NOT NULL,

    PRIMARY KEY (s2lid, infokey)
)
```