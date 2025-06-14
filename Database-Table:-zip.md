1. Definition
```sql
CREATE TABLE zip (
    zip varchar(5) NOT NULL default *,
    state char(2) NOT NULL default *,
    city varchar(100) NOT NULL default '',

    PRIMARY KEY  (zip),
    KEY (state)
) PACK_KEYS=1
```