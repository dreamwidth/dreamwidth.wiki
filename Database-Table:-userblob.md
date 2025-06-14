[description::Ancient system for storing userpics.  Used if MogileFS or BlobCache is not being run.](description::Ancient system for storing userpics.  Used if MogileFS or BlobCache is not being run.)
1. Definition
```sql
CREATE TABLE userblob (
    journalid   INT       UNSIGNED NOT NULL,
    domain      TINYINT   UNSIGNED NOT NULL,
    blobid      MEDIUMINT UNSIGNED NOT NULL,
    length      MEDIUMINT UNSIGNED,

    PRIMARY KEY (journalid, domain, blobid),
    KEY (domain)
)
```