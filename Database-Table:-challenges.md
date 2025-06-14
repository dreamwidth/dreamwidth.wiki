1. Definition
```sql
CREATE TABLE challenges (
    ctime int(10) unsigned NOT NULL DEFAULT 0,
    challenge char(80) NOT NULL DEFAULT '',

    PRIMARY KEY (challenge)
)
```