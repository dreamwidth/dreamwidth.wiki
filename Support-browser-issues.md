> 🚧 **Stub —** needs expansion. text=What *about* IE6?

This is a listing of browser stuff that has been known to interact badly with Dreamwidth. See also: [Browser Support Policy](Browser-Support-Policy). 

# Browsers
Internet Explorer 6.

# Browser extensions
## NoScript
[NoScript](http://noscript.net/) disables scripting on sites. Some Dreamwidth functions depend on Javascript. To get these functions to work while using NoScript, either temporarily or permanently allow Javascript from `dreamwidth.org`:

- Go to Tools > Addons.
- Select NoScript, and click "Options".
- Click the "Whitelist" tab.
- Add: `dreamwidth.org`
- Click "Allow", then click "OK".

## GetGlue
There's been one report of Post an Entry page (http://www.dreamwidth.org/update) being affected by the [GetGlue addon](https://addons.mozilla.org/af/firefox/addon/3481/) for Firefox:

- The user picture does not update in preview. (The selected image will show up in the finished post.)
- Switching between the RTE and HTML editors does not work -- it does not appear to process the Javascript.

Disabling or removing the plugin resolves these issues.
