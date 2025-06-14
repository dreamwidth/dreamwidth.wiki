[Description::This is a table on the clustered database that stores information about upcoming birthdays.](Description::This is a table on the clustered database that stores information about upcoming birthdays.) Note that actual birthdates are stored in .
1. Definition
```sql
CREATE TABLE birthdays (
    userid INT UNSIGNED NOT NULL,
    nextbirthday INT UNSIGNED,

    PRIMARY KEY (userid),
    KEY (nextbirthday)
)
```