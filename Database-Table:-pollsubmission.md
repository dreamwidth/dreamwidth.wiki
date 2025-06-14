Deprecated in favor of [pollsubmission2](Database Table: pollsubmission2) (clustered).
1. Definition
```sql
CREATE TABLE pollsubmission (
  pollid int(10) unsigned NOT NULL default '0',
  userid int(10) unsigned NOT NULL default '0',
  datesubmit datetime NOT NULL default '0000-00-00 00:00:00',
  PRIMARY KEY  (pollid,userid),
  KEY (userid)
)
```
{{Database Table Footer|removed=1}