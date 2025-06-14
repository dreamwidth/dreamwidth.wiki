1. <tt>#entries</tt>

- **Affects:** This is a block containing all the entries, within <tt>#primary</tt>
- **Views:** Recent, Reading
- **Other information:** I thought at first that this would appear on any pages with multiple entries on them, which would seem to include the daily archive for days with multiple posts, but this is not in fact the case.  Recent and Reading only!

    1. <tt>.navigation</tt>

- **Affects:** Links to Previous N/Next N
- **Views:** Recent, Reading
- **Other information:**

    1. <tt>.entry-wrapper</tt>

See [S2 CSS: Entry ids and classes](S2 CSS: Entry ids and classes) for a description of what an entry is composed of.

    1. <tt>.navigation</tt>

  1. Recent page

The year view page has <tt>body.page-recent</tt> as its body class.  Inside the <tt>div#primary</tt> is <tt>div#entries</tt> as described above.

  1. Reading page

The year view page has <tt>body.page-read</tt> as its body class.  Inside the <tt>div#primary</tt> is <tt>div#entries</tt> as described above.