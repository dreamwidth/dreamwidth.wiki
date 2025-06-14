1. General tone/style

The primary audience of the wiki is the volunteers and staff of Dreamwidth, as well as others who are using the Dreamwidth code.  End users probably won't find much of use, but keep in mind everything here is public.

Some users of the wiki are extremely geeky and very involved with the code and server backend, and we need to respect the very technical level of the wiki pages they use.  Other users are very involved in testing and the front end, and their pages can be written in a much less technical style.

Articles should be written as accessibly as possible, keeping in mind the technical level of the subject matter.

Plain language can be used, with a light, friendly style.  Please try to avoid colloquialisms as much as possible, as not everyone has English as a primary language.

  1. Wiki formatting versus HTML

      1. HTML formatting preferred

Please use HTML formatting for these tasks, and not traditional wiki formatting:

- Bold and italics (&lt;strong&gt; and &lt;em&gt; respectively)
- Monospace (&lt;tt&gt;)
- Long sections of preformatted content (use &lt;pre&gt;)

      1. Wiki formatting preferred

Things it's better to use wiki formatting for:

- Making lists
- Tables
- Section headings

Variables and paths should have &lt;tt&gt; around them, such as <tt>$LJHOME</tt>.

  1. Page sections

Pages should be sectioned if they are long enough to warrant it, or if that would help lay out the information better.  Sections are delimited like this:

 = Section 1 =
 == Section 1.1 ==
 === Section 1.1.1 ===
 ==== Section 1.1.1.1 ===
 ===== Section 1.1.1.1.1 =====

It's good to start out at the level of <nowiki>==</nowiki>, just in case you want to reorganize things into more sections later.  We prefer spaces in between your <nowiki>==</nowiki>s and the section title itself, and a line of space before and after each title (unless you have a section at the very top of the page, in which case you can skip the line before).

  1. Lists

Lists should be formatted into unordered, ordered, and definition lists.

  1. Categories

Pages should be categorized, and category tags should go at the bottom of the page, one to a line.  A category should look like:

 <nowiki></nowiki>

That is, the initial category is capitalized, and there's a space between it and the category name.

  1. Templates

Templates are there to help you!  Here is a list of templates you can use.  They all have instructions for their use if you go to their page.

- There are templates to classify articles needing different kinds of attention: [Template:Cleanup](Template:Cleanup) (for articles that need reworking of existing content), [Template:Expand](Template:Expand) (for articles that need more content), [Template:Update](Template:Update) (for articles with outdated or inaccurate content)
- There are templates to offset notable pieces of information: [Template:Warn](Template:Warn) (for important information that can have adverse affects) and [Template:Note](Template:Note) (for information that should be highlighted in a box to the side)
- When referring to [database tables](:Category:Database Tables), you can use [Template:DBTable](Template:DBTable) to refer to a table and [Template:DBField](Template:DBField) to refer to a field in a table.  They'll do all of the tricky formatting to link it up nicely.
- The [:Category:Templates](:Category:Templates) page lists all templates that currently exist.

  1. Source code

Source code should [be highlighted](Help:Contents#Source_highlighting).