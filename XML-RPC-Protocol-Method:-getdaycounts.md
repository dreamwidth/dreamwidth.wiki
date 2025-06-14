This mode retrieves the number of journal entries per day. Useful for populating calendar widgets in GUI clients. Optionally a journal can be specified. It returns a list of the dates and accompanied counts.

  1. Inputs

<strong>usejournal</strong>
<em>Scalar. Optional.</em>
If getting the day counts of a shared journal, include this key and the username you wish to get the counts of. By default, you load the counts of "user" as specified above.

  1. Example Request

<syntaxhighlight lang="xml">
POST /interface/xmlrpc HTTP/1.0
User-Agent: XMLRPC Client 1.0
Host: www.dreamwidth.org
Content-Type: text/xml
Content-Length: 403

<?xml version="1.0"?>
<methodCall>
  <methodName>LJ.XMLRPC.getdaycounts</methodName>
  <params>
    <param>
      <value><struct>
        <member>
          <name>username</name>
          <value><string>test</string></value>
        </member>
        <member>
          <name>password</name>
          <value><string>test</string></value>
        </member>
        <member>
          <name>ver</name>
          <value><int>1</int></value>
        </member>
      </struct></value>
    </param>
  </params>
</methodCall>
</syntaxhighlight>

  1. Outputs

<strong>daycounts</strong>
<em>Array of structs. Required.</em>
For each day that the user has posted a journal entry, a struct is returned containing these keys:

:*<strong>date</strong> <em>Scalar. Required.</em> The date, in yyyy-dd-mm format.
:*<strong>count</strong> <em>Scalar. Required.</em> The number of journal entries on that date.

  1. Example Response

<syntaxhighlight lang="xml">
HTTP/1.1 200 OK
Connection: close
Content-length: 70580
Content-Type: text/xml
Date: Tue, 16 Jul 2002 20:50:28 GMT
Server: Apache/1.3.4 (Unix)

<?xml version="1.0"?>
<methodResponse>
  <params>
    <param>
      <value><struct>
        <member>
          <name>daycounts</name>
          <value><array><data>
            <value><struct>
              <member>
                <name>count</name>
                <value><int>1</int></value>
              </member>
              <member>
                <name>date</name>
                <value><string>1995-05-01</string></value>
              </member>
            </struct></value>
            <value><struct>
              <member>
                <name>count</name>
                <value><int>1</int></value>
              </member>
              <member>
                <name>date</name>
                <value><string>1997-05-01</string></value>
              </member>
            </struct></value>
            <value><struct>
              <member>
                <name>count</name>
                <value><int>1</int></value>
              </member>
              <member>
                <name>date</name>
                <value><string>1999-05-03</string></value>
              </member>
            </struct></value>
            <value><struct>
              <member>
                <name>count</name>
                <value><int>17</int></value>
              </member>
              <member>
                <name>date</name>
                <value><string>1999-05-04</string></value>
              </member>
            </struct></value>

            ...

            <value><struct>
              <member>
                <name>count</name>
                <value><int>1</int></value>
              </member>
              <member>
                <name>date</name>
                <value><string>2020-02-20</string></value>
              </member>
            </struct></value>
          </data></array></value>
        </member>
      </struct></value>
    </param>
  </params>
</methodResponse>
</syntaxhighlight>