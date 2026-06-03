I think the "Repeating a string" example might be kind of confusing because it talks about "replacing" one string with another, but no actual replacement is done, and string replacement is actually covered by the next code sample. I'm thinking something more like this:

```s2
var string sentence = "I am a quick brown fox.";
var int length = $sentence->length();
var string underline = "-";
 
# Print out the sentence.
"""<p style="font-family: courier;">$sentence""";

# Underline the sentence using the $underline string.
"<br />" + $underline->repeat( $length ) + "</p>";
```

Will print out:

 I am a quick brown fox.
 -----------------------

--[Murklins](<User:Murklins>) 05:53, 2 July 2010 (UTC)

> Oh, and while I'm here talking to myself, might be a good idea to add a really basic "Concatenating two strings together" section near the beginning of this category, just to illustrate the use of the + sign in the context of strings. --[Murklins](<User:Murklins>) 06:30, 2 July 2010 (UTC)

> I totally agree with all of the above!  --[Foxfirefey](<User:Foxfirefey>) 21:32, 4 July 2010 (UTC)

> Changes made! --[Murklins](<User:Murklins>) 22:24, 9 July 2010 (UTC)
