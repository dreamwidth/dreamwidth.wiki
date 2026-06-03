Files you'll want to poke include: 

```
cgi-bin/DW/Hooks/EmbedWhitelist.pm
t/embed-whitelist.t
```

In the code hook, most sites can be added to `%host_path_match` with a simple regular expression to test that the URL is in the expected format.  The second argument is 1 or 0 depending on whether the site supports https connections or not - you should test this.

In the test suite, you'll want to add a simple check to make sure the URL you were given as a test case passes your check to be allowed on the site.  See [Dev Testing](Dev-Testing) for more information about setting up and running the automated tests.

## Example
[Add flickr embeds to our whitelist, issue #720](https://github.com/dreamwidth/dw-free/issues/720)

[Add vid.me embeds, cover the other type of flickr videos](https://github.com/dreamwidth/dw-free/pull/1680)

## Current Whitelisted Embeds ( as of June 2018)
- [4Shared](http://www.4shared.com)
- [8Tracks](http://www.8tracks.com)

- [Airtable](http://airtable.com)
- [Internet Archive](http://www.archive.org)
- [Audiomack](https://audiomack.com)

- [Bandcamp](http://www.bandcamp.com)
- [Box](http://www.box.com)

- [chirb.it](https://chirb.it)
- [CNN](http://cnn.com)
- [Codepen](http://www.codepen.io)
- [Coub](http://coub.com)
- [Critical Commons](http://www.criticalcommons.org)

- [DailyMotion](http://www.dailymotion.com)
- [Dotsub](http://www.dotsub.com)
- [Discord](http://discordapp.com)

- [Episode Calendar](http://www.episodecalendar.com)

- [Facebook](http://www.facebook.com)

- [Flickr](http://www.flickr.com)
- [Funny or Die](http://funnyordie.com)

- [GoodReads](http://www.goodreads.com)
- [Giphy](http://giphy.com)

- [Google](http://www.google.com)
- [Google Maps](http://maps.google.com)
- [Google Calendar](http://calendar.google.com)
- [Google Docs](http://docs.google.com) (excluding forms, for security reasons)
- [Google Books](http://books.google.com)

- [imgur](http://www.imgur.com)
- [Instagram](http://www.instagram.com)

- [Jigsaw Planet](http://www.jigsawplanet.com)

- [JSFiddle](http://jsfiddle.net)

- [Kickstarter](http://www.kickstarter.com)

- [lichess](http://lichess.org)
- [LiveJournal](http://livejournal.com)

- [Mixcloud](http://www.mixcloud.com)
- [Mixstep](https://mixstep.co)
- [MSNBC](http://www.msnbc.com)
- [my.mail.ru](http://my.mail.ru)

- [NicoNico](http://www.nicovideo.jp)
- [NoiseTrade](http://noisetrade.com)
- [National Public Radio](http://www.npr.org)

- [Microsoft OneDrive](http://onedrive.live.com)

- [Playmoss](http://playmoss.com)
- [Plurk](http://www.plurk.com)

- [SBS](http://www.sbs.com.au)
- [Scratch - MIT](http://scratch.mit.edu)
- [Scribd](http://www.scribd.com)
- [Slideshare](http://www.slideshare.com)
- [SoundCloud](http://www.soundcloud.com)
- [Spotify](http://www.spotify.com)

- [TED Talks](http://www.ted.com)

- [vid.me](http://www.vid.me)
- [Vimeo](http://www.vimeo.com)
- [Vine](http://www.vine.co)
- [VK](http://vk.com)

- [Wistia](http://fast.wistia.com)

- [Wikimedia Commons](http://commons.wikimedia.org)

- [Yahoo!](http://www.yahoo.com)

- [Yandex](http://www.yandex.ru)
- [Yandex Music](http://music.yandex.ru)

- [YouTube](http://www.youtube.com)

- [Zippcast](http://www.zippcast.com)
