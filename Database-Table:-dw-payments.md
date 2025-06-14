[description::Designed for DW Payment system but never used.](description::Designed for DW Payment system but never used.)
1. Definition
```sql
CREATE TABLE dw_payments (
    paymentid int unsigned NOT NULL auto_increment,
    paydate int unsigned NOT NULL,
    pp_token varchar(20) NOT NULL,
    from_userid int unsigned,
    target_userid int unsigned,
    target_username varchar(15),
    typeid smallint unsigned NOT NULL,
    duration smallint unsigned NOT NULL,
    amount smallint unsigned NOT NULL,
    status varchar(20) NOT NULL,

    PRIMARY KEY (paymentid),
    INDEX (paydate, pp_token),
    INDEX (from_userid),
    INDEX (target_userid),
    INDEX (status)
)
```