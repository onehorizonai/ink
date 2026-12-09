# HTC Calendar Submission Format

## Use When

- The event happens at High Tech Campus Eindhoven and should appear on the HTC event calendar at https://www.hightechcampus.com/create-event/.

## Required Output

A field sheet in the form's own order, so the user (or an approved browser run) can copy it field by field. Mark every value `ready`, `needs input`, or `assumption`.

### Step 1: Submitter

| # | Field | Required | Guidance |
| --- | --- | --- | --- |
| 1 | Name submitter (first + last) | yes | The person submitting, not necessarily the speaker. |
| 2 | Email address | yes | The submitter's email. HTC uses it for review questions. |
| 3 | Is your company located on Campus? | checkbox | Tick if the host company is a campus tenant (for example in the AI Innovation Center). |
| 4 | Company | yes (select) | Pick the exact company name from HTC's dropdown (about 300 campus companies). Note the exact spelling in the sheet. |
| 5 | Company name | yes | Free-text company name. Fill it even when it matches the dropdown. |
| 6 | Contact email address (shown in event) | yes | **Public.** Use a role inbox (events@ / hello@), not a personal address, unless the user says otherwise. |

### Step 2: Event

| # | Field | Required | Guidance |
| --- | --- | --- | --- |
| 7 | Event name | yes | Same name as on the registration page. Clear and specific, no hype, ideally under 70 characters. |
| 8 | Event type | yes (select) | One of `Business events`, `Community events`, `Tech events`, `Sports events`, `Other`. Meetups and roundtables map to Community; AI or engineering talks and workshops map to Tech; founder or sales sessions map to Business. |
| 9 | Event location | yes | Building + room + "High Tech Campus, Eindhoven", for example `AI Innovation Center, High Tech Campus <nr>, Eindhoven`. Confirm the building number; never guess it. |
| 10–13 | Start date/time, end date/time | yes | Local time (Europe/Amsterdam), 24h `HH:MM`. Include walk-in or drinks in the end time if they are part of the program. |
| 14 | Event language | yes | Dutch, English, or both. Match the language of the actual program. |
| 15 | Event fee | no | `Free` or the amount incl. VAT. Leave blank only when free and the form allows it. |

### Step 3: Content

| # | Field | Required | Guidance |
| --- | --- | --- | --- |
| 16 | Event cover image | yes | jpg/jpeg/png, **≤ 1 MB, 16:9 photo, no posters**, preferably without text. Give the file name, dimensions, file size, and photo rights/permission. Flag if the only visual is a poster or contains text. |
| 17 | Event summary | yes | 1–2 sentences (~200–300 characters): who it is for and what they leave with. This shows in listings, so lead with the promise. |
| 18 | Additional details | yes | Short program (time blocks), speakers (with permission), who should come, what to bring, food/drinks, accessibility, parking/route note, capacity. Plain text, short paragraphs. |
| 19 | Event register URL | yes | Our own registration page with UTM `?utm_source=hightechcampus&utm_medium=calendar&utm_campaign=<run_id>`. Test the link. |
| 20 | Consent: privacy policy | yes | **User ticks this.** Ink only ticks it in an approved browser submission. |

## Rules

- Write the summary and details in the event's language. Use English when the audience is international, which is common on campus.
- Keep the copy factual and HTC-neutral. Do not imply HTC is co-host unless confirmed.
- Treat "submitted" and "published" as different states. HTC reviews first.
- Record the submission date and, later, the live listing URL in `calendar.csv`.
