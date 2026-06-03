## Needed
- A userprop for Google Analytics ID.

## Code to add
```html
<script type="text/javascript">
var gaJsHost = (("https:" == document.location.protocol) ? "https://ssl." : "http://www.");
document.write(unescape("%3Cscript src='" + gaJsHost + "google-analytics.com/ga.js' type='text/javascript'%3E%3C/script%3E"));
</script>
<script type="text/javascript">
var pageTracker = _gat._getTracker("UA-xxxxxx-x");
pageTracker._initData();
pageTracker._trackPageview();
</script>
```

[Finding the tracking code](https://www.google.com/support/googleanalytics/bin/answer.py?answer=55603)

## Pages to add it to
- All S2 [style](styles) pages, attached to the user of the journal, not the viewer?
- Site schemed post/comment pages of a user's journal
- The [userpics](Userpics-Wishlist) page
- The [profile](Profile-Wishlist) page
- The todo page
- The [memories](Memories-Wishlist) pages
- Scrapbook pages
- [Vgift](Gifts/Virtual-Gifts-Wishlist) page
