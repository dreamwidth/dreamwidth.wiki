1. Definition
```sql
CREATE TABLE pollsubmission2 (
    journalid INT UNSIGNED NOT NULL,
    pollid INT UNSIGNED NOT NULL,
    userid INT UNSIGNED NOT NULL,
    datesubmit DATETIME NOT NULL,

    PRIMARY KEY  (journalid,pollid),
    KEY (userid)
)
```