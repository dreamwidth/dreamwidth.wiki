1. Definition
```sql
CREATE TABLE acctcode_promo (
    code varchar(20) not null,
    max_count int(10) unsigned not null default 0,
    current_count int(10) unsigned not null default 0,
    active enum('1','0') not null default 1,
    suggest_journalid int unsigned,
    paid_class varchar(100),
    paid_months tinyint unsigned,
    expiry_date int(10) unsigned not null default 0,

    PRIMARY KEY ( code )
)
```