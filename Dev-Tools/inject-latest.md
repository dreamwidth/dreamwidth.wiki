The `inject-latest` script used to re-inject posts into the latest feed. Useful for testing the latest feed without having to re-post things, then wait 5 minutes.

{| class="wikitable"
|+ Arguments Table
|-
! Argument !! Abbreviation !! Description
|-
| --now
| -n
| Inject the post immediately ( technically ten seconds ago ) so it shows up at next process, not in 5 minutes.
|-
| --users
| -u
| A list of users instead of a user and a list of ditemids
|-
| --help
| -h
| Help Text
|-
| --verbose
| -v
| Use if you want more information on what the script is doing while it runs.  By default, it only says something when an error occurs.
|}