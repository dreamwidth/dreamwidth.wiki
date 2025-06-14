1. Definition
```sql
CREATE TABLE priv_packages (
    pkgid int(10) unsigned NOT NULL auto_increment,
    name varchar(255) NOT NULL default '',
    lastmoduserid int(10) unsigned NOT NULL default 0,
    lastmodtime int(10) unsigned NOT NULL default 0,

    PRIMARY KEY (pkgid),
    UNIQUE KEY (name)
)
```