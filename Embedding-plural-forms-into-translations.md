1. Introduction

Different languages have different rules for selecting which form of a word to use depending on an associated item count. English says "0 images", "1 image", "2+ images". French says "0 image", "1 image", "2+ images" (that is, it treats 0 as 1, whereas English treats 0 as 2 and above.) Other languages (such as Russian) have 2 forms for the plural. Others yet (eg, Hungarian) have no distinct singular and plural and hence only one form. None of the supported languages has more than 3 forms (singular, plural1, plural2). The acceptable forms are <nowiki>[singular|plural1|plural2](?num)</nowiki>, <nowiki>[singular|plural](?num)</nowiki>, and <nowiki>[singular](?num)</nowiki>, depending on the language. (The last one is probably better written as singular, but is included for completeness.) In those examples, `num` is the variable holding the number of items. Note that the actual number should be in the same translation string as the plural list, as some languages could conceivably place the item count after the item name, not before.

  1. Detailed rules

English (and all languages not listed below):

 <nowiki>[singular|plural](?num)</nowiki>

- `singular` is used when `num` is 1.
- `plural` is used in all other cases, including 0.

Russian, Ukrainian, and Belarusian:

 <nowiki>[singular|plural1|plural2](?num)</nowiki>

- `singular` is used when `num` is or ends in 1, except when it is or ends in 11.
- `plural1` is used when `num` is or ends in 2, 3, or 4, except when it is or ends in 12, 13 or 14.
- `plural2` is used in all other cases, including 0.

French and Brazilian Portuguese:

 <nowiki>[singular|plural](?num)</nowiki>

- `singular` is used when `num` is 0 or 1.
- `plural` is used in all other cases, that is when `num` is 2 or more.

Lithuanian:

 <nowiki>[singular|plural1|plural2](?num)</nowiki>

- `singular` is used when `num` is or ends in 1, except when it is or ends in 11.
- `plural1` is used in all cases besides those described in `singular` or `plural2`.
- `plural2` is used when `num` is 0 or within range 10-19; the last two digits of `num` are in range 10-19; or `num` is a multiple of 10.

Polish:

 <nowiki>[singular|plural1|plural2](?num)</nowiki>

- `singular` is used when `num` is 1.
- `plural1` is used when `num` is or ends in 2, 3, or 4, except when it is or ends in 12, 13 or 14.
- `plural2` is used in all other cases, including 0.

Hungarian, Japanese, and Turkish:

 <nowiki>[singular](?num)</nowiki>

- `singular` is always used. (as noted above, this is silly, but LiveJournal lets you do it, so...)

Latvian:

 <nowiki>[singular|plural|nullar](?num)</nowiki>

- `singular` is used when `num` is or ends in 1, except when it is or ends in 11.
- `plural` is used in all cases besides those described in `singular` or `nullar`.
- `nullar` is used when `num` is 0.

Icelandic:

 <nowiki>[singular|plural](?num)</nowiki>

- `singular` is used when `num` is or ends in 1, except when it is or ends in 11.
- `plural` is used in all other cases, including 0.

  1. A practical example

A page discussing calendars may mention the number of days in a given month. That reference, in the untranslated English version, may look like <nowiki>[monthdays](monthdays) [day|days](?monthdays)</nowiki>. In this hypothetical example, <nowiki>[monthdays](monthdays)</nowiki> would be replaced by the actual number of days in the month before the page is sent to the user, and you should copy it verbatim to your translation. In addition, you should replace <nowiki>[day|days](?monthdays)</nowiki> with the appropriate rule for your language; that rule would typically include appropriate translations for "day" and "days" (including any additional forms your language may use). Thus, the French translation would be <nowiki>[monthdays](monthdays) [jour|jours](?monthdays)</nowiki>. Also, if your language wants the count in another position than just before the item name, you should move <nowiki>[monthdays](monthdays)</nowiki> to its proper position in the translated text.

  1. Tricks, special cases, and historical oddities

Some translation strings introduced before the plural feature existed have two versions, one for the singular and one for the plural. An example is:

 Code: /userinfo.bml.timeupdate.dayago
 English (LJ): 1 day ago

 Code: /userinfo.bml.timeupdate.daysago
 English (LJ): <nowiki>[num](num)</nowiki> days ago

which would normally be written as

 Code: /userinfo.bml.timeupdate.daysago
 English (LJ): <nowiki>[num](num) [day|days](?num)</nowiki> ago

(with a single string for both singular and plural.) The <nowiki>[?...](?...)</nowiki> sequence can be used in translations even if the original English text doesn't use it, as long as the English uses <nowiki>[num](num)</nowiki>. Thus, for those languages with pluralization rules that don't match English, you could have (in French) il y a <nowiki>[num](num) [jour|jours](?num)</nowiki> for the plural strings (or suitable equivalents for other languages), even though that string in English doesn't use <nowiki>[?...](?...)</nowiki> and only uses <nowiki>[num](num)</nowiki>. However, it couldn't be used for the singular, which uses neither <nowiki>[?...](?...)</nowiki> nor <nowiki>[num](num)</nowiki>.

  1. Credits

Draft translation from the Perl code by <ljuser>pauamma</ljuser>. Corrections and rewording for clarity by <ljuser>camomiletea</ljuser> and <ljuser>janinedog</ljuser>. Tricks section based on a suggestion by <ljuser>parasti</ljuser> in <ljcomm>lj_latvian</ljcomm>.