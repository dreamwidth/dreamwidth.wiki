This is just a fun list of things that can be done with [S2 CSS](S2 CSS) classes.

  1. Style wide

- Have a different background image for each different page type ([page type classes](S2_CSS:_High_level_layout_ids_and_classes#Page_Type))
- Have several different layout types available ([page layout classes](S2_CSS:_High_level_layout_ids_and_classes#Layout_Type))
- Do something with the layout depending on the login status of the user ([login status classes](S2_CSS:_High_level_layout_ids_and_classes#Logged_Status))
- Do something with the layout depending on the subscription or access status of the user ([subscription and access classes](S2_CSS:_High_level_layout_ids_and_classes#Subscription_and_Access_Type))
- Do something with a community layout depending on the subscription ([membership classes](S2_CSS:_High_level_layout_ids_and_classes#Membership_Type))

  1. Recent or Reading page

- Make different styles for posts from personal journals, communities, or feeds on the reading page ([journal type classes for entry](S2_CSS:_Entry_ids_and_classes#Journal_type_and_poster))
- Make different styles for posts with different access levels. ([post security classes](S2_CSS:_Entry_ids_and_classes#Security))
- Highlight NSFW or age restricted content. ([adult content classes](S2_CSS:_Entry_ids_and_classes#Adult_content))
- Highlight posts made by the user ([journal type and poster](S2_CSS:_Entry_ids_and_classes#Journal_type_and_poster) -- note, best accomplished with some S2 in the CSS)
- Alternate post stylings between even and odd posts ([even and odd entries](S2_CSS:_Entry_ids_and_classes#Even.2FOdd))

  1. Entry Pages and Comments

Some flairs for entries can be taken from the recent and reading page, but entry pages also give the opportunity to:

- Highlight comments from the user who made the post (<tt>.entry-author</tt>)

  1. Tag Page

- Style public, protected, group access, and private tags differently [tag visibility classes](S2_CSS:_Tag_page_ids_and_classes#Visibility_classes)