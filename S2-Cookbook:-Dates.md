The two classes involved with dates are [Date](http://www.dreamwidth.org/customize/advanced/layerbrowse?id=core2#class.Date), which represents a date, and [DateTime](http://www.dreamwidth.org/customize/advanced/layerbrowse?id=core2#class.DateTime), which represents both a date and time.

  1. Getting the current date or time

The function you use for this is [journal_current_datetime()](http://www.dreamwidth.org/customize/advanced/layerbrowse?id=core2#func.journal_current_datetime%28%29), which returns the current DateTime in the timezone of the journal being viewed.

<syntaxhighlight lang="s2">
1. Get both the date and the time
var DateTime current_datetime = journal_current_datetime();
1. Because DateTime is a child class of Date, you can also get
1. just the date by casting
var Date current_date = journal_current_datetime() as Date;
</syntaxhighlight>

Alternatively, use the <tt>local_time</tt> or <tt>time</tt> variables inside of the current <tt>Page</tt>:

<syntaxhighlight lang="s2">
1. Get the current page
Page p = get_page();
1. Get the time according to the journal's timezone
var DateTime local_datetime = p->local_time();
1. Get the GMT time
var DateTime gmt_datetime = p->time():
</syntaxhighlight>

  1. Printing out the current date or time

  1. Getting the day of the week

The Date and DateTime classes both have a function called [day_of_week](http://www.dreamwidth.org/customize/advanced/layerbrowse?id=core2#meth.Date::day_of_week%28%29).  It returns an integer between 1 and 7, where Sunday starts at 1 and Saturday ends at 7.  You can then get the name of the day from one of several properties:

- <tt>lang_dayname_long</tt> -- Array containing the long name of the day: Sunday, Monday, Tuesday, Wednesday, Thursday, Friday, Saturday
- <tt>lang_dayname_short</tt> -- Array containing day abbreviations: Sun, Mon, Tue, Wed, Thu, Fri, Sat
- <tt>lang_dayname_shorter</tt> -- Array containing day letters: S, M, T, W, T, F, S

<syntaxhighlight lang="s2">
1. We'll use the current time as our DateTime class
var DateTime current_datetime = journal_current_datetime();
1. Get our day of the week number
var int weekday = $current_datetime->day_of_week();
1. Get all of the possible week day labels, using our day of the week number
var string full_dayname = $*lang_dayname_long[$weekday];
var string short_dayname = $*lang_dayname_short[$weekday];
var string letter_dayname = $*lang_dayname_shorter[$weekday];
1. Example printing
print "Possible weekday labels: $full_dayname $short_dayname $letter_dayname";
</syntaxhighlight>

If it was a Thursday, the above would print out:

 Possible weekday labels: Thursday Thu T

  1. Linking to a journal's archive pages for a given day

  1. Comparing two dates to see which is more recent