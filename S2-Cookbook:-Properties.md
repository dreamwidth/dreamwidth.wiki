1. Setting a property

Note: this can NOT be done inside of a function.  Most layers set any properties before they write functions, although this is not necessary.

<syntaxhighlight lang="s2">
1. set all of the interaction links for users, entries, and comments
1. to be text instead of icons
set userlite_interaction_links = "text";
set entry_management_links = "text";
set comment_management_links = "text";
</syntaxhighlight>

  1. Accessing a property

Let's say that you want to access a property.  The property has already been set in the current layer or a higher layer:

<syntaxhighlight lang="s2">
1. sets the page background color property
set color_page_background = "#FFF";</syntaxhighlight>

You can then access the property by putting a `*` between the property name and the variable access symbol `$`.

<syntaxhighlight lang="s2"># prints #ffffff
1. even though we set it to #FFF because it is a color object
1. and not a string
print $*color_page_background;</syntaxhighlight>

  1. Creating a new property

Before creating a new property, you might want to make sure and check an [existing core2 property](http://www.dreamwidth.org/customize/advanced/layerbrowse?id=core2#table_layerbrowse_properties) doesn't already exist for the purpose you want.

  1. Putting a property into the customization wizard

== Useful system properties ==

<syntaxhighlight lang="s2">
"""```
""";
1. Examples of system properties when used on Dreamwidth.org

1. Name of the current Dreamwidth site
1. Dreamwidth Studios
print $*SITENAME + "\n";

1. Shorter name of the current Dreamwidth site.
1. Dreamwidth
print $*SITENAMESHORT + "\n";

1. Abbreviation of the current Dreamwidth site.
1. DW
print $*SITENAMEABBREV + "\n";

1. The base URL of the current Dreamwidth site,
1. without a trailing slash.
1. http://www.dreamwidth.org
print $*SITEROOT + "\n";

1. The base URL of the current Dreamwidth site's image directory,
1. without a trailing slas
1. http://s.dreamwidth.org/img
print $*IMGDIR + "\n";

1. The base URL of palimg files, without a trailing slash.
1. http://www.dreamwidth.org/palimg
print $*PALIMGROOT + "\n";

1. The base URL of the current Dreamwidth site's static files directory,
1. without a trailing slash.
1. http://s.dreamwidth.org/stc
print $*STATDIR + "\n";

"""
```""";
</syntaxhighlight>