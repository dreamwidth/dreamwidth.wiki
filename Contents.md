For general information on editing a wiki, see the [MediaWiki manual](http://meta.wikimedia.org/wiki/Help:Editing) and this [Wiki Reference Card](http://upload.wikimedia.org/wikipedia/meta/5/56/Wiki-refcard.png).

There are also some specific features to editing this wiki, such as: [source highlighting](#Source highlighting), [linking to LJ and LJ clone users](#Linking to LJ and LJ clone users) and [linking to Gists on GitHub](#Linking to Gists on Github).

  1. Navigating the site

You can search for one or several words in the Search Box.

You can see a list of all pages [alphabetically](Special:Allpages) or by [popularity](Special:Popularpages).

You can also see a list of all categories [alphabetically](Special:Categories) or by [size](Special:Mostlinkedcategories).

  1. Editing Help

=== Creating Pages and Categories ===

To create a page, simply type its name in the Search box. This will link you to a page saying it doesn't exist. There, you'll see the following sentence: "You can create this page." Click on it. Enter text in the box.

To create a category, simply insert a link to this category in a page. Like this: <nowiki></nowiki>. If this category doesn't already exist, it will be created automatically.

To create a subcategory:
- first create the subcategory by linking your page to it: <nowiki></nowiki>
- then go the new subcategory page: <nowiki>http://wiki.dwscoalition.org/notes/Category:subcategory name</nowiki>
- click on edit and add a link to the category you want it to be a part of: <nowiki></nowiki>

=== Formatting Text ===

<em>italicize text</em> by using &lt;em&gt;: &lt;em&gt;italicized text&lt;/em&gt;

<strong>bold text</strong> by using &lt;strong&gt;: &lt;strong&gt;bold text&lt;/strong&gt;

&lt;nowiki&gt; text without wikification&lt;/nowiki&gt; will not wikify the text put between the two tags.

Click on 'Enter' twice to start a new line.

    1. Indenting Text

<nowiki>:</nowiki> will create an indent. Add a <nowiki>:</nowiki> sign to increase the indentation. For example:

  <nowiki>:</nowiki> First level of indentation
  <nowiki>::</nowiki> Second level of indentation
  <nowiki>:::</nowiki> Third level of indentation
  <nowiki>::</nowiki> Second level of indentation again

This is particularly useful in Discussion pages.

=== Creating Sections in a Page ===

<nowiki>= Section =</nowiki> will create a section.

<nowiki>== Subsection ==</nowiki> will create a subsection.

<nowiki>=== Sub-subsection ===</nowiki> will create a sub-subsection.

Etc, etc.

=== Making Lists ===

<nowiki>*</nowiki> will create a list with dots. Add a <nowiki>*</nowiki> sign for each sublevel. For example:

- <nowiki>*</nowiki> Main level
  - <nowiki>**</nowiki> Sublevel
    - <nowiki>***</nowiki> Sub-sublevel
  - <nowiki>**</nowiki> Sublevel again

<nowiki>#</nowiki> will create a numbered list. Add a <nowiki>#</nowiki> sign for each sublevel. For example:

1. <nowiki>#</nowiki> Main level
  1. <nowiki>##</nowiki> Sublevel
    1. <nowiki>###</nowiki> Sub-sublevel
  1. <nowiki>##</nowiki> Sublevel again

    1. Making Links

      1. Links to  a section of the page you're viewing

<nowiki>[text](#section name)</nowiki> is an internal link to the [section](#section) of the page you're editing.

      1. Links to other pages on the Wiki

<nowiki>[text](page name)</nowiki>

      1. Links to a category page on the Wiki

<nowiki>[text](:Category:category name)</nowiki>

      1. Links to other external pages

<nowiki>[Google](http://www.google.com/)</nowiki> is an external link to [Google](http://www.google.com/).

=== Categorizing ===

<nowiki></nowiki> will link the page to a category. If this category doesn't already exist, it will be created automatically.

    1. Creating Redirects

First, [create the page](#Creating Pages and Categories) you want to redirect your article to. Then move the content of the old page to the new one. Finally, edit the old page to add the redirect: <nowiki></nowiki> or <nowiki></nowiki>

N.B. Extra text after the #REDIRECT command is ignored but category-tags are *not* ignored.

=== Uploading Images ===

#Go to [Special:Upload](Special:Upload).
#Browse to find your file.
#Enter the name and extension you want it to have on Wiki in 'Destination filename'. For example: wiki.png
#Enter a description in 'Summary'.
#Click on 'Upload File".

You can see the list of all uploaded files on [Special:Imagelist](Special:Imagelist).

    1. Inserting Images

<nowiki>[Image:wikiname.png](Image:wikiname.png)</nowiki> will insert an image into a page.

<nowiki>[thumb|caption](Image:wikiname.png)</nowiki> will insert a thumbnail with a caption into a page.

    1. Signing Comments on Talk Pages

Three <nowiki>~~~</nowiki> give your user name: [uw](User:Uniquewonders)

  1. Source highlighting

You can highlight source by surrounding it with the <nowiki><syntaxhighlight></nowiki> tag:

<pre><syntaxhighlight lang="perl">
YOUR PERL SOURCE HERE
</syntaxhighlight></pre>

<pre><syntaxhighlight lang="html4strict">
YOUR HTML SOURCE HERE
</syntaxhighlight></pre>

<pre><syntaxhighlight lang="s2">
YOUR S2 SOURCE HERE
</syntaxhighlight></pre>

Are the three common ones.  Further instructions [here](http://www.mediawiki.org/wiki/Extension:SyntaxHighlight_GeSHi#Usage).

  1. Linking to Gists on Github

You can use the number ID of a Gist to embed it on the wiki using this syntax:

 <nowiki><gist>12345829</gist></nowiki>

  1. Linking to DW, OpenID, LJ, and LJ clone users

    1. DW Links

- <code><nowiki>&lt;dwuser&gt;exampleusername&lt;/dwuser&gt;</nowiki></code> will make <dwuser>exampleusername</dwuser>
- <code><nowiki>&lt;dwcomm&gt;communityname&lt;/dwcomm&gt;</nowiki></code> will make <dwcomm>communityname</dwcomm>

    1. LJ Links

- <code><nowiki>&lt;ljuser&gt;exampleusername&lt;/ljuser&gt;</nowiki></code> will make <ljuser>exampleusername</ljuser>
- <code><nowiki>&lt;ljcomm&gt;communityname&lt;/ljcomm&gt;</nowiki></code> will make <ljcomm>communityname</ljcomm>
- <code><nowiki>&lt;ljspon&gt;sponsored_comm&lt;/ljspon&gt;</nowiki></code> will make <ljspon>sponsored_comm</ljspon>
- <code><nowiki>&lt;ljsyn&gt;syndicated_feed&lt;/ljsyn&gt;</nowiki></code> will make <ljsyn>syndicated_feed</ljsyn>
- <code><nowiki>&lt;ljlink href="http://community.livejournal.com/communityname/21475.html"&gt;Link Text&lt;/ljlink&gt;</nowiki></code> will make <ljlink href="http://community.livejournal.com/communityname/21475.html">Link Text</ljlink>

    1. IJ Links

- <code><nowiki>&lt;ijuser&gt;exampleusername&lt;/ijuser&gt;</nowiki></code> will make <ijuser>exampleusername</ijuser>
- <code><nowiki>&lt;ijcomm&gt;communityname&lt;/ijcomm&gt;</nowiki></code> will make <ijcomm>communityname</ijcomm>

    1. JF Links

- <code><nowiki>&lt;jfuser&gt;exampleusername&lt;/jfuser&gt;</nowiki></code> will make <jfuser>exampleusername</jfuser>
- <code><nowiki>&lt;jfcomm&gt;communityname&lt;/jfcomm&gt;</nowiki></code> will make <jfcomm>communityname</jfcomm>

    1. Generic LJ Clone Links

- <code><nowiki>&lt;genuser url="greatestjournal.com"&gt;gj_user&lt;/genuser&gt;</nowiki></code> will make <genuser url="greatestjournal.com">gj_user</genuser>
- <code><nowiki>&lt;gencomm url="greatestjournal.com"&gt;gj_comm&lt;/gencomm&gt;</nowiki></code> will make <genuser url="greatestjournal.com">gj_comm</genuser>
- <code><nowiki>&lt;gensyn url="greatestjournal.com"&gt;gj_syn&lt;/gensyn&gt;</nowiki></code> will make <gensyn url="greatestjournal.com">gj_syn</gensyn>

    1. OpenID Links

- <code><nowiki>&lt;openid&gt;exampleusername.livejournal.com&lt;/openid&gt;</nowiki></code> will make <openid>exampleusername.livejournal.com</openid>