1. Definition
```sql
CREATE TABLE userlog (
    userid        INT UNSIGNED NOT NULL,
    logtime       INT UNSIGNED NOT NULL,
    action        VARCHAR(30) NOT NULL,
    actiontarget  INT UNSIGNED,
    remoteid      INT UNSIGNED,
    ip            VARCHAR(15),
    uniq          VARCHAR(15),
    extra         VARCHAR(255),

    INDEX (userid)
)
```