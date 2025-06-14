`finduser` is an [Admin console](Admin console) command that lets you look up what accounts are owned by an email address, and what email address is confirmed for an account. It provides extra information such as userid, paid status, available invite codes, and information about account status (deleted, suspended, etc) and email address confirmation (confirmed, uncomfirmed, etc).

  1. Syntax

There are several versions of the command, depending on what you want to look up. For all these examples, replace 'username' with the username you want to look up, and email@example.org with the email address you want to look up.

`finduser username`
  Returns finduser data for the account username. Synonym: `finduser user username`.

`finduser email@example.org`
  Returns finduser data for all accounts that have email@example.org as their email address. Synonym: `finduser email email@example.org.`

`finduser email username`
  Returns finduser data for all accounts that have the same email address as username. Shortcut for running `finduser username`, then taking the email address and running finduser on it.

`finduser userid 12345`
  Returns finduser data for the user with userid 12345.

`finduser timeupdate username`
  Returns finduser data, with the addition of when the account last updated, for the account username.

`finduser timeupdate email@example.org`
  Returns finduser data, with the addition of when the accounts last updated, for all accounts that have email@example.org as their email address.

  1. Reading the output

Output for finduser will look like this, with various lines optional:

  User: denise (3), journaltype: P, statusvis: V, email: (A) email@example.org
  Last updated: Thu, 30 Jul 2015 04:53:05 GMT
  Seed Account, never expires
  Unused invites: 591

1. User: The username of the account. The number in parens after it is the account's userid.
1. Journaltype: one of P (person), C (community), F (feed), I (identity).
1. Statusviz: one of V (visible/undeleted), D (deleted), S (suspended), X (deleted and purged), R (renamed from)
1. Email: The email address of the account. The letter in parens is the confirmation status of the address: A (confirmed), N (never confirmed), T (once had a confirmed email address, but changed the address to a new one and has not confirmed the new one yet).
1. Last updated: Timestamp (in GMT) of when the account last updated.
1. Paid account status will be one of:
  1. Not included in the results if the account has always been a free account
  1. "Seed account, never expires" if the account is a seed account
  1. "(Premium) Paid account, expiring YYYY-MM-DD 00:00:00" if the account is paid or premium paid, with the expiration date/time being in GMT
  1. "Free account, expired" if the account was once paid, but has since expired.
1. Unused invites: If the account has unused invite codes, they will be counted here. If the account has no unused invites, the count will be 0. If the account has never had any invite codes, the line will not be included.

If using `finduser email username` or `finduser email@example.org` and there are multiple results, the accounts returned by finduser will be displayed in the order of their userids.