1. Definition
```sql
CREATE TABLE incoming_email_handle (
    ieid     INT UNSIGNED NOT NULL AUTO_INCREMENT,
    timerecv INT UNSIGNED NOT NULL DEFAULT '0',

    PRIMARY KEY  (ieid)
)
```