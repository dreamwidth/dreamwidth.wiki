This guide will help guide you in poking around your Dreamwidth installation's database.  This could help you during coding!  You might also want to read the [Database Table Overview](Database Table Overview) for more database information, as well as locations to certain information in the database.

  1. Signing into MySQL

Sign into your development environment with SSH.

 cd $LJHOME
 bin/ljdb

  1. Basic Database Navigation

    1. Show all tables

Data in the database is stored in a collection of tables, each of which is like a spreadsheet with rows containing a certain amount of columns.  To present a list of all the tables in the database, use this command:

 mysql> [SHOW TABLES](http://dev.mysql.com/doc/refman/5.0/en/show-tables.html);

    1. Show all columns in a table

This command will show you a list of all of the columns in a table, which is all of the pieces of data a row has.

 mysql> [SHOW COLUMNS](http://dev.mysql.com/doc/refman/5.0/en/show-columns.html) FROM <tablename>;

For example:

 mysql> SHOW COLUMNS FROM user;

The list will have a table of information about each column (or field):

- Field -- the name of the column
- Type -- the type of data the column stores.  You can read more about it [at MySQL's documentation](http://dev.mysql.com/doc/refman/5.0/en/data-types.html).
- Null -- whether or not NULL (the absence of a value) is allowed for this column
- Key -- A table's key determines how you can look up data in the database.  `PRI` here means that is the tables <em>primary key</em>.  `UNI` means that bit of data will be unique for that row--that is, if one row has "moo", another row cannot have the value "moo" in that table.
- Default -- the default value for the column, if none is specified
- Extra -- if `auto_increment` is here, that means that every new row to that table automatically gets a higher value than the last row added.

  1. Viewing data

The most basic way of viewing is this command, but only run it if you have a few users on your system:

 mysql> SELECT * FROM user;

You can show only the columns you're interested in like this:

 mysql> SELECT <strong>userid,user,name</strong> FROM user;

And even limit the number of rows you get back:

 mysql> SELECT userid,user,name FROM user <strong>LIMIT 5</strong>;

You can even search for a row matching specific requirements:

 mysql> SELECT userid,user,name FROM user <strong>WHERE user='foxfirefey'</strong>;

  1. Changing data

See [UPDATE](http://dev.mysql.com/doc/refman/5.0/en/update.html).

 mysql> SELECT status FROM user WHERE userid=1;
 mysql> UPDATE user SET status='A' WHERE userid=1;
 mysql> SELECT status FROM user WHERE userid=1;

 mysql> SELECT userid,user,email,status FROM user;
 mysql> UPDATE user SET status='A' WHERE status='N';
 mysql> SELECT userid,user,email,status FROM user;

  1. Adding data

See [INSERT](http://dev.mysql.com/doc/refman/5.0/en/insert.html).