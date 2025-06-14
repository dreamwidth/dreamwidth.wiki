1. Definition
```sql
CREATE TABLE rateabuse (
    rlid     TINYINT UNSIGNED NOT NULL,
    userid   INT UNSIGNED NOT NULL,
    evttime  INT UNSIGNED NOT NULL,
    ip       INT UNSIGNED NOT NULL,
    enum     ENUM('soft','hard') NOT NULL,

    index (rlid, evttime),
    index (userid),
    index (ip)
)
```