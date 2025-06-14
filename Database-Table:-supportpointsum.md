1. Definition
```sql
CREATE TABLE supportpointsum (
    userid INT UNSIGNED NOT NULL DEFAULT '0',
    PRIMARY KEY (userid),
    totpoints MEDIUMINT UNSIGNED DEFAULT 0,
    lastupdate  INT UNSIGNED NOT NULL,

    INDEX (totpoints, lastupdate),
    INDEX (lastupdate)
)
```