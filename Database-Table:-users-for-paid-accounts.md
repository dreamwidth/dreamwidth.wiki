1. Definition
```sql
CREATE TABLE users_for_paid_accounts (
    userid int unsigned not null,
    time_inserted int unsigned not null default 0,
    points int(5) unsigned not null default 0,
    journaltype char(1) NOT NULL DEFAULT 'P',

    PRIMARY KEY ( userid, time_inserted ),
    INDEX ( time_inserted ),
    INDEX ( journaltype )
)
```