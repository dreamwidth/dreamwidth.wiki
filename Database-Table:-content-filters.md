1. Definition
```sql
CREATE TABLE content_filters (
  userid int(10) unsigned NOT NULL,
  filterid int(10) unsigned NOT NULL,
  filtername varchar(255) NOT NULL,
  is_public enum('0','1') NOT NULL default '0',
  sortorder smallint(5) unsigned NOT NULL default '0',

  PRIMARY KEY (userid,filterid),
  UNIQUE KEY userid (userid,filtername)
)
```