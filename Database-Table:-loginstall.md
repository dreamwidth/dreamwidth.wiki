1. Definition
```sql
CREATE TABLE loginstall (
    userid   INT UNSIGNED NOT NULL,
    ip       INT UNSIGNED NOT NULL,
    time     INT UNSIGNED NOT NULL,

    UNIQUE (userid, ip)
)
```