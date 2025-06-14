Removed in [bug 1549](http://bugs.dwscoalition.org/show_bug.cgi?id=1549)
1. Definition
```sql
CREATE TABLE keywords (
  kwid int(10) unsigned NOT NULL auto_increment,
  keyword varchar(80) binary NOT NULL default '',
  PRIMARY KEY  (kwid),
  UNIQUE KEY kwidx (keyword)
)
```