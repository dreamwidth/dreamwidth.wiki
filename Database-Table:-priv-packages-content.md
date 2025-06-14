1. Definition
```sql
CREATE TABLE priv_packages_content (
    pkgid int(10) unsigned NOT NULL auto_increment,
    privname varchar(20) NOT NULL,
    privarg varchar(40),

    PRIMARY KEY (pkgid, privname, privarg)
)
```