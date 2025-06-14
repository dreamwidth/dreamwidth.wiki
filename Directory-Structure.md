This documents the contents of the $LJHOME development folder as present on all Dreamhacks.

1. bin

Backend utilities for maintaining and upgrading the site.

Commonly used programs in this directory include:
- [checkconfig.pl](Script: checkconfig.pl)

Subdirectories are:
  1. dev
  1. maint
  1. misc
  1. upgrading

1. cgi-bin

Code libraries that power the site.  This directory is the base of the library path--that is `use Net::OpenID::Consumer;` refers to the code in `cgi-bin/Net/OpenID/Consumer.pm`. It contains all the custom Perl libraries and functions that the code references including the `LJ::*` and `DW::*` libraries.

All subdirectories here map to library names, so `DW::Foo` goes in `cgi-bin/DW/Foo.pm` and so forth.

Code in `*.pl` files in this directory are also library files but in an older style that haven't been converted over to use .pm. These are described in [Legacy .pl Files](Legacy .pl Files).

  1. LJ

Original LJ modules.

  1. DW

Newer, DW-based modules.

1. doc

Unedited versions of some configuration files are stored here, plus the DocBook manual.

  1. raw

Docbook formatted source for the old and very much out of date docbook code for the LiveJournal server. LiveJournal's version is visible at `http://livejournal.com/doc/server/` but Dreamwidth has not generated a user-visible copy.

1. etc

Various configuration files such as [`config.pl`](https://github.com/dreamwidth/dw-free/blob/develop/etc/config.pl). These serve as examples of a prototypical site only; actual running sites should set up local config files in ext/local.

To add new items to be configured, see cgi-bin/LJ/Global/Defaults.pm

1. ext

This directory contains any local repository checkouts--for instance, <tt>dw-nonfree</tt>, Dreamwidth's non-open source code, goes here. The directory structure in <tt>dw-nonfree</tt> is parallel to the root directory structure -- that is, it contains folders such as htdocs, cgi-bin, bin, though not all folders are present.

This directory also contains [local config files](Dreamwidth_Scratch_Installation#Editing_the_config_files) in <tt>ext/local/etc</tt>, so they won't be affected by source code updates.

1. htdocs

User-facing [BML](BML) pages, with the directory structure used on the main website. That is to say, anything that appears at `http://www.dreamwidth.org/filename.bml` will be here, as `htdocs/filename.bml`; anything at `http://www.dreamwidth.org/directory/filename.bml` will be here as `htdocs/directory/filename.bml`, etc.

We are in the process of translating these files into controllers, found in `cgi-bin/DW/Controller/`, and templates, found in `views`.

  1. js

JavaScript files. Files not under the folders listed below are considered legacy and are only around because they're being used on older (unconverted) pages. They shouldn't be touched to add new features, only to fix (critical) bugs.

    1. components
Reusable components that can be used across pages

    1. foundation
The Foundation library files. Don't touch.

    1. jquery
The jQuery library files. Don't touch.

    1. pages
Per-page JS files. Directory structure should match that of views/ below. Try to keep to a minimum: should mostly be initialization of reusable components.

  1. stc
Older CSS files. To be converted to SCSS.

  1. scss

    1. components
Styling for reusable components that can be used across pages.

    1. foundation
The Foundation library files. As much as possible, don't touch. Try to make any changes to components/foundation-custom/*, to make it easier to upgrade if needed.

    1. mixins
SCSS mixins that are meant to be included into other SCSS files as needed.

    1. pages
Per-page SCSS files. Directory structure should match that of views/ below. Try to keep per-page styling to a minimum, and instead use Foundation classes in your HTML when possible.

    1. skins
SCSS files for site skins. Contains actual skins as well as files that are included for all skins. Any color settings should only be in this folder.

1. logs

Some of the Dreamwidth sub-systems keep log files here, including the journal importer.

1. schemes

[Template Toolkit](Template Toolkit) (`*.tt`) files for generating the site schemes used on Dreamwidth.

1. src

Source code for some of the third-party packages the code uses.

1. t

Tests that use the testing framework in main/test.  See [Dev Testing](Dev Testing) for how to use them.

1. temp

Used by the doc system (ljconfig2db.pl). Which means basically unused right now.

1. views

[Template Toolkit](Template Toolkit) files which are gradually replacing the BML files.  The controllers for the templates are in <tt>cgi-bin/DW/Controller/</tt>.

  1. components
Reusable components. See the [the style guide](http://www.dreamwidth.org/dev/style-guide) for examples of how to call them.