1. Definition
```sql
CREATE TABLE captchas (
    capid       INT UNSIGNED NOT NULL auto_increment,
    type        enum('image','audio'),
    issuetime   INT UNSIGNED NOT NULL DEFAULT 0,
    answer      CHAR(10),
    userid      INT UNSIGNED NOT NULL DEFAULT 0,
    anum        SMALLINT UNSIGNED NOT NULL,

    INDEX(type,issuetime),
    INDEX(userid),
    PRIMARY KEY(capid)
)
```