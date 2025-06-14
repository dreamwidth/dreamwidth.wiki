[description::Ancient system for storing userpics.  Used if MogileFS or BlobStore is not being run](description::Ancient system for storing userpics.  Used if MogileFS or BlobStore is not being run)
1. Definition
```sql
CREATE TABLE userblobcache (
    userid     INT UNSIGNED NOT NULL,
    bckey      VARCHAR(60) NOT NULL,
    PRIMARY KEY (userid, bckey),
    timeexpire  INT UNSIGNED NOT NULL,
    INDEX (timeexpire),
    value    MEDIUMBLOB
)
```