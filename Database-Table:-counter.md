[Description::Stores user counters.](Description::Stores user counters.)
See also [usercounter](Database Table: usercounter), which stores related information at the cluster level.
1. Definition
```sql
CREATE TABLE counter (
    journalid  INT UNSIGNED NOT NULL,
    area       CHAR(1) NOT NULL,
    PRIMARY KEY (journalid, area),
    max        INT UNSIGNED NOT NULL
)
```