1. Definition
```sql
CREATE TABLE faquses (
    faqid MEDIUMINT UNSIGNED NOT NULL,
    userid INT UNSIGNED NOT NULL,
    dateview DATETIME NOT NULL,

    PRIMARY KEY (userid, faqid),
    KEY (faqid),
    KEY (dateview)
)
```