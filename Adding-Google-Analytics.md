1. Needed

- A userprop for Google Analytics ID.

  1. Code to add

<source lang="html4strict"><script type="text/javascript">
var gaJsHost = (("https:" == document.location.protocol) ? "https://ssl." : "http://www.");
document.write(unescape("%3Cscript src='" + gaJsHost + "google-analytics.com/ga.js' type='text/javascript'%3E%3C/script%3E"));
</script>
<script type="text/javascript">
var pageTracker = _gat._getTracker("UA-xxxxxx-x");
pageTracker._initData();
pageTracker._trackPageview();
</script></source>

[Finding the tracking code](https://www.google.com/support/googleanalytics/bin/answer.py?answer=55603)

  1. Pages to add it to

- All S2 [style](styles) pages, attached to the user of the journal, not the viewer?
- Site schemed post/comment pages of a user's journal
- The [userpics](Userpics_Wishlist) page
- The [profile](Profile_Wishlist) page
- The todo page
- The [memories](Memories_Wishlist) pages
- Scrapbook pages
- [Vgift](Gifts/Virtual_Gifts_Wishlist) page