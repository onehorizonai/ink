# Workflow

## Inputs

All the parent program inputs, plus:

- Event name, type (HTC category), start/end date and time, room/building on campus.
- Event language (Dutch, English, or both) and fee (free or amount).
- Own registration URL (Luma, Meetup, website, etc.). HTC links out; it does not handle registration.
- Contact email shown publicly in the listing.
- Speakers/partners with permission to be named.
- 16:9 cover photo candidate (no poster, ideally no text, jpg/png ≤ 1 MB).

## Timeline

| When | Step |
| --- | --- |
| T-5 to T-4 weeks | Registration page live. Prepare `htc-calendar-submission` and submit the HTC form. |
| Same day | Send `htc-marcom-email` (Dutch) with the `htc-share-blurb` attached or inline, plus the cover image. |
| T-4 weeks | `host-social-posts` announcement. |
| HTC listing live | Add the listing URL to the calendar row, then reshare or reply to Marcom's post. |
| T-1 week | Reminder post. Optionally send Marlou a short nudge with the registration status (Dutch). |
| T+1 to T+2 days | Recap post, parent-program follow-up, and a short thank-you to Marlou/Marcom with 2–3 photos (consent checked). |

## Steps

1. Run or reuse the parent `event-strategy-brief` and `hosted-event-plan`.
2. Load the shared event guidance (see README links).
3. Draft `htc-calendar-submission` following `formats/htc-calendar-submission.md`.
4. Draft `htc-share-blurb` (NL + EN).
5. Draft `htc-marcom-email` in Dutch.
6. Draft `host-social-posts` through `linkedin-social-writer`.
7. Review: dates/times, timezone (Europe/Amsterdam), register URL plus UTM, Dutch quality, image rules, named-speaker permission.
8. Hand off: the user submits the form and sends the email, or approves Ink doing it.
9. Update `calendar.csv` and the One Horizon run with the submission date, listing URL, email sent date, and post URLs.
10. After the event, log `performance.csv` and add HTC-specific learnings to the retro.

## Guardrails

- All correspondence with HTC is in **Dutch**. The share blurb ships in Dutch and English, and Marcom picks.
- Do not claim the event is listed on the HTC calendar until HTC has published it.
- Do not imply HTC co-organizes or endorses the event unless they confirmed it.
- Do not submit the form, tick consent, or send email without explicit user approval for that action.
- Do not invent attendance, speakers, partners, or fees.
- Do not use logos, photos, or quotes without permission.
- Use a UTM on every register link given to HTC (`utm_source=hightechcampus&utm_medium=<calendar|linkedin|newsletter>&utm_campaign=<run_id>`).

## Output Bundle

`runs/YYYY-MM-DD--<event-slug>/`:

- `brief.md`: link to the parent brief, plus the HTC-specific inputs.
- `htc-form.md`: the calendar submission sheet.
- `htc-email.md`: the Dutch email (To, CC, Onderwerp, body).
- `share-kit.md`: the NL and EN blurbs.
- `outputs.md`: host LinkedIn posts.
- `review-notes.md` and `handoff.md`.

Keep real runs with private details under `.local/content-programs/<profile-id>/htc-campus-event/runs/` instead of in this tracked pack.
