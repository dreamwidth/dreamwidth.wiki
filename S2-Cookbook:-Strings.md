I think the "Repeating a string" example might be kind of confusing because it talks about "replacing" one string with another, but no actual replacement is done, and string replacement is actually covered by the next code sample. I'm thinking something more like this:

<syntaxhighlight lang="s2">
var string sentence = "I am a quick brown fox.";
var int length = $sentence->length();
var string underline = "-";

1. Print out the sentence.
"""<p style="font-family: courier;">$sentence""";

1. Underline the sentence using the $underline string.
"<br />" + $underline->repeat( $length ) + "</p>";
</syntaxhighlight>

Will print out:

 I am a quick brown fox.
 -----------------------