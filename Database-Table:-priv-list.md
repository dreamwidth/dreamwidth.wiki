1. Definition
```sql
CREATE TABLE priv_list (
    prlid smallint(5) unsigned NOT NULL auto_increment,
    privcode varchar(20) NOT NULL default '',
    privname varchar(40) default NULL,
    des varchar(255) default NULL,
    is_public ENUM('1', '0') DEFAULT '1' NOT NULL,

    PRIMARY KEY  (prlid),
    UNIQUE KEY privcode (privcode)
)
```