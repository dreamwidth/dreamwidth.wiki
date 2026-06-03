This is just a fun list of things that can be done with [S2 CSS](S2-CSS) classes. 

## Style wide
- Have a different background image for each different page type ([page type classes](./S2-CSS:-High-level-layout-ids-and-classes#page-type))
- Have several different layout types available ([page layout classes](./S2-CSS:-High-level-layout-ids-and-classes#layout-type))
- Do something with the layout depending on the login status of the user ([login status classes](./S2-CSS:-High-level-layout-ids-and-classes#logged-status))
- Do something with the layout depending on the subscription or access status of the user ([subscription and access classes](./S2-CSS:-High-level-layout-ids-and-classes#subscription-and-access-type))
- Do something with a community layout depending on the subscription ([membership classes](./S2-CSS:-High-level-layout-ids-and-classes#membership-type))

## Recent or Reading page
- Make different styles for posts from personal journals, communities, or feeds on the reading page ([journal type classes for entry](./S2-CSS:-Entry-ids-and-classes#journal-type-and-poster))
- Make different styles for posts with different access levels. ([post security classes](./S2-CSS:-Entry-ids-and-classes#security))
- Highlight NSFW or age restricted content. ([adult content classes](./S2-CSS:-Entry-ids-and-classes#adult-content))
- Highlight posts made by the user ([journal type and poster](./S2-CSS:-Entry-ids-and-classes#journal-type-and-poster) -- note, best accomplished with some S2 in the CSS)
- Alternate post stylings between even and odd posts ([even and odd entries](./S2-CSS:-Entry-ids-and-classes#even2fodd))

## Entry Pages and Comments
Some flairs for entries can be taken from the recent and reading page, but entry pages also give the opportunity to:

- Highlight comments from the user who made the post (`.entry-author`)

## Tag Page
- Style public, protected, group access, and private tags differently [tag visibility classes](./S2-CSS:-Tag-page-ids-and-classes#visibility-classes)
