1. Definition
```sql
CREATE TABLE ratelog (
    userid   INT UNSIGNED NOT NULL,
    rlid  TINYINT UNSIGNED NOT NULL,
    evttime  INT UNSIGNED NOT NULL,
    ip       INT UNSIGNED NOT NULL,
    index (userid, rlid, evttime),
    quantity SMALLINT UNSIGNED NOT NULL
)
```