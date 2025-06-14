- Open `~/dw/ext/local/etc/config-local.pl` and make sure you have the following code:

    <syntaxhighlight lang="perl">    # setup recaptcha
    %RECAPTCHA = (
            public_key  => $DW::PRIVATE::RECAPTCHA{public_key},
            private_key => $DW::PRIVATE::RECAPTCHA{private_key},
    );

    # setup textcaptcha
    %TEXTCAPTCHA = (
            api_key => $DW::PRIVATE::TEXTCAPTCHA{api_key},
    );</syntaxhighlight>

- Open `~/dw/ext/local/etc/config-private.pl` and make sure you have the following code within the DW:PRIVATE section:

    <syntaxhighlight lang="perl">    %RECAPTCHA = (
        public_key  => "key",
        private_key => "key",
    );

    %TEXTCAPTCHA = (
        api_key => "demo",
        timeout => 10,
    );</syntaxhighlight>

- Go to [textCAPTCHA.com](http://textcaptcha.com/) and [reCAPTCHA](http://www.google.com/recaptcha) to obtain keys and edit the code to add them. You only need one or the other, not necessarily both.
  The 'demo' key for textcaptcha works for testing purposes.

- Edit CAPTCHA settings as you desire at `~/dw/ext/local/etc/config.pl`. If that file doesn't exist, copy `~/dw/etc/config.pl` there. To turn on CAPTCHA, make sure this bit is uncommented:

    <syntaxhighlight lang="perl">    $DISABLED{captcha} = sub {
       my $module = $_[0];
       return 1 if $module eq "recaptcha";
       return 0 if $module eq "textcaptcha";
       return 0;
    };</syntaxhighlight>

  And set `$DEFAULT_CAPTCHA_TYPE = "T";` to T or R as desired.