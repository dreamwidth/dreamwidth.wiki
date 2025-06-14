1. Definition
```sql
CREATE TABLE commenturls (
    posterid int unsigned NOT NULL,
    journalid int unsigned NOT NULL,
    jtalkid mediumint unsigned NOT NULL,
    timecreate int unsigned NOT NULL,
    url varchar(255) NOT NULL,

    INDEX (timecreate)
)
```