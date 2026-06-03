> 🚧 **Stub —** needs expansion. text=Needs overall description

All module properties are of the form module_[type]_[setting] (for example, module_userpic_show or module_tags_opts_type).  The available settings are:

- <strong>show</strong> - whether to use that module
- <strong>section</strong> - which area the module appears in (eg header / sidebar / footer)
- <strong>order</strong> - display order for the module within its section
- <strong>opts_[option]</strong> - options for that particular module

Available module types:

- <strong>userprofile</strong> - Basic Journal Info
  - information about the journal such as username
  - options: userpic (show default userpic); name (show display name); website (show link to defined website)

- <strong>calendar</strong> - Calendar
  - Current month's calendar, showing when entries were posted
  - options: type (standard table display vs horizontal strip)

- <strong>customtext</strong> - Custom Text
  - User-defined custom text area

- <strong>links</strong> - Link List
  - User-defined Links list

- <strong>Navigation</strong> -
  - Links to navigate to other areas of the journal (eg Reading page or Tags page)

- <strong>pagesummary</strong> - Page Summary
  - A summary of elements on the page (eg entries, for Recent Entries or Reading pages, or comments, for Entry pages)

- <strong>poweredby</strong> - Powered By
  - An indication of what site the journal is on

- <strong>syndicate</strong> - Syndication
  - Links to the journal's syndicated feed

- <strong>tags</strong> - Tags
  - List of the journal's tags
  - options: limit (maximum number of tags to display in the module), type (list vs multi-level list vs cloud)

- <strong>time</strong> - Time Loaded
  - Timestamp for when the page was loaded
