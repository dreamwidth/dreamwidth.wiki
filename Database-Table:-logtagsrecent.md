[Description::This table stores data for mapping tags.](Description::This table stores data for mapping tags.) It's like [logtags](Database Table: logtags), except it's only for the most recent 100 tags-to-entry.
1. Definition
```sql
CREATE TABLE logtagsrecent (
    journalid INT UNSIGNED NOT NULL,
    jitemid   MEDIUMINT UNSIGNED NOT NULL,
    kwid      INT UNSIGNED NOT NULL,

    PRIMARY KEY (journalid, kwid, jitemid)
)
```