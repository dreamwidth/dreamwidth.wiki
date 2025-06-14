1. Definition
```sql
CREATE TABLE active_user (
    userid INT UNSIGNED NOT NULL,
    type   CHAR(1) NOT NULL,
    time   INT UNSIGNED NOT NULL,

    KEY (userid),
    KEY (time)
)
```