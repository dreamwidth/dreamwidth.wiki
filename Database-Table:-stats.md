1. Definition
```sql
CREATE TABLE stats (
    statcat varchar(30) NOT NULL,
    statkey varchar(150) NOT NULL,
    statval int(10) unsigned NOT NULL,

    UNIQUE KEY statcat_2 (statcat,statkey)
)
```