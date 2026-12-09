# Run Brief Prompt

```text
Create an HTC Campus Event run for <event name>.

Profile: <selected Ink profile>
Parent run: <event-marketing-operating-system run id, or "create one">
Event type (HTC category): <Business | Community | Tech | Sports | Other>
Date/time: <dd-mm-yyyy hh:mm–hh:mm, Europe/Amsterdam>
Location on campus: <room, building, e.g. AI Innovation Center>
Event language: <Dutch | English | both>
Fee: <free | amount>
Audience + promise: <who, and what they leave with>
Speakers/partners (with permission): <names or none>
Register URL: <url>
Public contact email: <role inbox>
Submitter: <name, email>
Cover image: <file or "needs selection">

Return:
- run_id
- htc-calendar-submission sheet (all 20 fields, marked ready/needs input/assumption)
- htc-share-blurb (NL + EN: LinkedIn, short, screen line)
- htc-marcom-email in Dutch (To Marlou van Doorne, CC marcom@)
- host-social-posts (announcement, reminder, recap skeleton)
- review risks and manual handoff (submit form, send email)

Constraints:
- all HTC correspondence in Dutch
- do not submit the form, tick consent, or send email without explicit approval
- do not invent speakers, partners, attendance, fees, or building numbers
- UTM on every register link
```
