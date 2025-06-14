[Description::This table on each clustered database tracks users on that cluster.](Description::This table on each clustered database tracks users on that cluster.)
1. Definition
```sql
CREATE TABLE clustertrack2 (
    userid INT UNSIGNED NOT NULL,
    PRIMARY KEY (userid),
    timeactive INT UNSIGNED NOT NULL,
    clusterid SMALLINT UNSIGNED,
    accountlevel SMALLINT UNSIGNED,
    journaltype char(1),

    INDEX (timeactive, clusterid)
)
```