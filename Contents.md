For general information on editing a wiki, see the [MediaWiki manual](http://meta.wikimedia.org/wiki/Help:Editing) and this [Wiki Reference Card](http://upload.wikimedia.org/wikipedia/meta/5/56/Wiki-refcard.png).  

There are also some specific features to editing this wiki, such as: [source highlighting](#source-highlighting), [linking to LJ and LJ clone users](#linking-to-lj-and-lj-clone-users) and [linking to Gists on GitHub](#linking-to-gists-on-github).

## Navigating the site
You can search for one or several words in the Search Box.

You can see a list of all pages [alphabetically](./Special:Allpages) or by [popularity](./Special:Popularpages).

You can also see a list of all categories [alphabetically](./Special:Categories) or by [size](./Special:Mostlinkedcategories).

## Editing Help
### Creating Pages and Categories
To create a page, simply type its name in the Search box. This will link you to a page saying it doesn't exist. There, you'll see the following sentence: "You can create this page." Click on it. Enter text in the box.

To create a category, simply insert a link to this category in a page. Like this: [[Category:category name]]. If this category doesn't already exist, it will be created automatically.

To create a subcategory:
- first create the subcategory by linking your page to it: [[Category:subcategory name]]
- then go the new subcategory page: http://wiki.dwscoalition.org/notes/Category:subcategory name
- click on edit and add a link to the category you want it to be a part of: [[Category:category name]]

### Formatting Text
<em>italicize text</em> by using &lt;em&gt;: &lt;em&gt;italicized text&lt;/em&gt;

<strong>bold text</strong> by using &lt;strong&gt;: &lt;strong&gt;bold text&lt;/strong&gt;

&lt;nowiki&gt; text without wikification&lt;/nowiki&gt; will not wikify the text put between the two tags.

Click on 'Enter' twice to start a new line.

### Indenting Text
: will create an indent. Add a : sign to increase the indentation. For example:

> : First level of indentation
> :: Second level of indentation
> ::: Third level of indentation
> :: Second level of indentation again

This is particularly useful in Discussion pages.

### Creating Sections in a Page
= Section = will create a section.

== Subsection == will create a subsection.

=== Sub-subsection === will create a sub-subsection.

Etc, etc.

### Making Lists
* will create a list with dots. Add a * sign for each sublevel. For example:

- * Main level
  - ** Sublevel
    - *** Sub-sublevel
  - ** Sublevel again

# will create a numbered list. Add a # sign for each sublevel. For example:

1. # Main level
  1. ## Sublevel
    1. ### Sub-sublevel
  1. ## Sublevel again

### Making Links
#### Links to  a section of the page you're viewing
[[#section name|text]] is an internal link to the [section](#section) of the page you're editing.

#### Links to other pages on the Wiki
[[page name|text]]

#### Links to a category page on the Wiki
[[:Category:category name|text]]

#### Links to other external pages
[http://www.google.com/ Google] is an external link to [Google](http://www.google.com/).

### Categorizing
[[Category:category name]] will link the page to a category. If this category doesn't already exist, it will be created automatically.

### Creating Redirects
First, [create the page](#creating-pages-and-categories) you want to redirect your article to. Then move the content of the old page to the new one. Finally, edit the old page to add the redirect: #REDIRECT [[pagename]] or #redirect [[pagename]]

N.B. Extra text after the #REDIRECT command is ignored but category-tags are *not* ignored.

### Uploading Images
1. Go to [Special:Upload](./Special:Upload).
1. Browse to find your file.
1. Enter the name and extension you want it to have on Wiki in 'Destination filename'. For example: wiki.png
1. Enter a description in 'Summary'.
1. Click on 'Upload File".

You can see the list of all uploaded files on [Special:Imagelist](./Special:Imagelist).

### Inserting Images
[[Image:wikiname.png]] will insert an image into a page.

[[Image:wikiname.png|thumb|caption]] will insert a thumbnail with a caption into a page.

### Signing Comments on Talk Pages
Three ~~~ give your user name: [uw](./User:Uniquewonders)

Four  ~~~~ give your user name plus date/time: [uw](./User:Uniquewonders) 07:27, 21 October 2006 (EDT)

## Source highlighting
You can highlight source by surrounding it with the ```
</nowiki> tag:

<pre><syntaxhighlight lang="perl">
YOUR PERL SOURCE HERE
```</pre>

```
`YOUR HTML SOURCE HERE`
```

```
`YOUR S2 SOURCE HERE`
```

Are the three common ones.  Further instructions [http://www.mediawiki.org/wiki/Extension:SyntaxHighlight_GeSHi#Usage here].

== Linking to Gists on Github ==

You can use the number ID of a Gist to embed it on the wiki using this syntax:

 <nowiki><gist>12345829</gist>

## Linking to DW, OpenID, LJ, and LJ clone users
### DW Links
- `<nowiki>&lt;dwuser&gt;exampleusername&lt;/dwuser&gt;</nowiki>` will make [exampleusername](https://exampleusername.dreamwidth.org/)
- `<nowiki>&lt;dwcomm&gt;communityname&lt;/dwcomm&gt;</nowiki>` will make [communityname](https://communityname.dreamwidth.org/)

### LJ Links
- `<nowiki>&lt;ljuser&gt;exampleusername&lt;/ljuser&gt;</nowiki>` will make [exampleusername](https://exampleusername.livejournal.com/)
- `<nowiki>&lt;ljcomm&gt;communityname&lt;/ljcomm&gt;</nowiki>` will make <ljcomm>communityname</ljcomm>
- `<nowiki>&lt;ljspon&gt;sponsored_comm&lt;/ljspon&gt;</nowiki>` will make <ljspon>sponsored_comm</ljspon>
- `<nowiki>&lt;ljsyn&gt;syndicated_feed&lt;/ljsyn&gt;</nowiki>` will make <ljsyn>syndicated_feed</ljsyn>
- `<nowiki>&lt;ljlink href="http://community.livejournal.com/communityname/21475.html"&gt;Link Text&lt;/ljlink&gt;</nowiki>` will make <ljlink href="http://community.livejournal.com/communityname/21475.html">Link Text</ljlink>

### IJ Links
- `<nowiki>&lt;ijuser&gt;exampleusername&lt;/ijuser&gt;</nowiki>` will make <ijuser>exampleusername</ijuser>
- `<nowiki>&lt;ijcomm&gt;communityname&lt;/ijcomm&gt;</nowiki>` will make <ijcomm>communityname</ijcomm>

### JF Links
- `<nowiki>&lt;jfuser&gt;exampleusername&lt;/jfuser&gt;</nowiki>` will make <jfuser>exampleusername</jfuser>
- `<nowiki>&lt;jfcomm&gt;communityname&lt;/jfcomm&gt;</nowiki>` will make <jfcomm>communityname</jfcomm>

### Generic LJ Clone Links
- `<nowiki>&lt;genuser url="greatestjournal.com"&gt;gj_user&lt;/genuser&gt;</nowiki>` will make <genuser url="greatestjournal.com">gj_user</genuser>
- `<nowiki>&lt;gencomm url="greatestjournal.com"&gt;gj_comm&lt;/gencomm&gt;</nowiki>` will make <genuser url="greatestjournal.com">gj_comm</genuser>
- `<nowiki>&lt;gensyn url="greatestjournal.com"&gt;gj_syn&lt;/gensyn&gt;</nowiki>` will make <gensyn url="greatestjournal.com">gj_syn</gensyn>

### OpenID Links
- `<nowiki>&lt;openid&gt;exampleusername.livejournal.com&lt;/openid&gt;</nowiki>` will make <openid>exampleusername.livejournal.com</openid>
