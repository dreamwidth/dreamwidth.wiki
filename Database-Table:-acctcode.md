[Description::This table stores data on valid invite codes and who has used them.](Description::This table stores data on valid invite codes and who has used them.) The [acctinvite](Database Table:acctinvite) table stores the data on why they were made.
1. Definition
```sql
CREATE TABLE acctcode (
    acid    INT UNSIGNED NOT NULL AUTO_INCREMENT PRIMARY KEY,
    userid  INT UNSIGNED NOT NULL,
    rcptid  INT UNSIGNED NOT NULL DEFAULT 0,
    auth    CHAR(13) NOT NULL,
    timegenerate INT UNSIGNED NOT NULL,
    timesent INT UNSIGNED,
    email   VARCHAR(255),
    reason  VARCHAR(255),

    INDEX (userid),
    INDEX (rcptid)
)
```