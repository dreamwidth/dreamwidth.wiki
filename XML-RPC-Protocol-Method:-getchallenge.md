Generate a one-time, quick expiration challenge to be used in challenge/response authentication methods.

  1. Inputs

None.

  1. Example Request

<syntaxhighlight lang="xml">
POST /interface/xmlrpc HTTP/1.0
User-Agent: XMLRPC Client 1.0
Host: www.dreamwidth.org
Content-Type: text/xml
Content-Length: 97

<?xml version="1.0"?>
<methodCall>
  <methodName>LJ.XMLRPC.getchallenge</methodName>
  <params>
    <param>
      <value><struct></struct></value>
    </param>
  </params>
</methodCall>
</syntaxhighlight>

  1. Outputs

<strong>auth_scheme</strong>
<em>Scalar. Required.</em>
You can ignore this for now. By default this is the highest version of our authentication schemes, if in the future if we implement other auth schemes or change the default. In that case we'd add a new capabilities exchange: Your client could say, "I know c0 and c1", and our server would then say, "Use c1, it's the best."

<strong>challenge</strong>
<em>Scalar. Required.</em>
An opaque cookie to generate a hashed response from.

<strong>expire_time</strong>
<em>Scalar. Required.</em>
The expiration time of the challenge, as measured in seconds since the Unix epoch.

<strong>server_time</strong>
<em>Scalar. Required.</em>
The server time when the challenge was generated, as measured in seconds since the Unix epoch.

  1. Example Response

<syntaxhighlight lang="xml">
HTTP/1.1 200 OK
Connection: close
Content-length: 557
Content-Type: text/xml
Date: Tue, 16 Jul 2002 00:30:01 GMT
Server: Apache/1.3.4 (Unix)

<?xml version="1.0"?>
<methodResponse>
  <params>
    <param>
      <value><struct>
        <member>
          <name>auth_scheme</name>
          <value><string>c0</string></value>
        </member>
        <member>
          <name>challenge</name>
          <value><string>c0:1073113200:2831:60:2TCbFBYR72f2jhVDuowz:0fba728f5964ea54160a5b18317d92df</string></value>
        </member>
        <member>
          <name>expire_time</name>
          <value><int>1073116091</int></value>
        </member>
        <member>
          <name>server_time</name>
          <value><int>1073116031</int></value>
        </member>
      </struct></value>
    </param>
  </params>
</methodResponse>
</syntaxhighlight>