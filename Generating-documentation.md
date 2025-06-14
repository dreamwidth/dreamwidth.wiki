Dreamwidth inherited from Livejournal a system for building server-side documentation about how the codebase works.  However, these docs haven't been kept up to date; there is more, and much more recent, documentation on this wiki.

However, if for some reason you want to try and build some docs which describe how the LJ code worked long ago, you can try the following steps, though it may be difficult to get it to work.

These instructions are based on the ones given in the [bug report](http://bugs.dwscoalition.org/show_bug.cgi?id=84).

First, you will want to install some necessary packages if you don't have them already:

 sudo apt-get install docbook-xml xsltproc docbook-xsl

Symlink the docbook xsl provided by the Debian/Ubuntu package to the place where <tt>generate.pl</tt> expects to find it:

 ln -s /usr/share/xml/docbook/stylesheet/docbook-xsl/ $LJHOME/doc/raw/build/ xsl-docbook

You can then generate it with:

 $LJHOME/doc/raw/build/generate.pl

Note: it used to be possible to download the docbook xsl using the <tt>--getxsl</tt> flag, but the repository where it was hosted has since gone offline. Fortunately, there are compatible packages in debian and ubuntu :)