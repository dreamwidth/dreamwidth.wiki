1. Definition
```sql
CREATE TABLE content_filter_data (
  userid int(10) unsigned NOT NULL,
  filterid int(10) unsigned NOT NULL,
  data mediumblob NOT NULL,

  PRIMARY KEY (userid,filterid)
)
```