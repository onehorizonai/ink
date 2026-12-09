# HTC Campus Event

Extension of [`event-marketing-operating-system`](../event-marketing-operating-system/README.md) for events hosted at **High Tech Campus Eindhoven (HTC)**, for example at the AI Innovation Center.

The parent program still owns event strategy, the hosted-event runbook, and follow-up. This pack adds only what is specific to HTC:

1. **Calendar submission**: every field the HTC create-event form asks for, prepared in one sheet.
2. **Marcom email (Dutch)**: briefing email to the HTC event contact, with HTC Marcom in CC.
3. **Share blurb**: ready-to-post copy HTC Marcom can use on LinkedIn, the campus newsletter, and campus screens.
4. **Host social posts**: our own LinkedIn announcement, reminder, and recap.

## HTC Touchpoints

| What | Where |
| --- | --- |
| Event calendar submission | https://www.hightechcampus.com/create-event/ |
| Primary contact (To) | Marlou van Doorne, marlou.van.doorne@hightechcampus.com |
| Marcom (CC) | marcom@hightechcampus.com |
| Language for HTC correspondence | **Dutch** |

HTC reviews calendar submissions before publishing them ("Once approved, it will be published on our website"). Questions about the form go to marcom@.

## Workflow

```mermaid
flowchart TD
    A["Parent program: event strategy brief + hosted-event plan"] --> B["Registration page live (own register URL)"]
    B --> C["htc-calendar-submission: field sheet + 16:9 cover photo"]
    C --> D["Manual: submit HTC create-event form"]
    B --> E["htc-share-blurb: NL + EN share kit"]
    D --> F["htc-marcom-email (Dutch): To Marlou, CC marcom"]
    E --> F
    B --> G["host-social-posts: announcement"]
    D --> H["HTC publishes listing"]
    H --> I["Reminder post + share listing URL"]
    I --> J["Event"]
    J --> K["Recap post + parent follow-up + performance log"]
```

## Formats

- `htc-calendar-submission`: complete answer sheet for the 3-step HTC form, plus a cover image check.
- `htc-marcom-email`: Dutch email with the event basics, the calendar status, and an ask to share.
- `htc-share-blurb`: third-person blurb in Dutch and English (LinkedIn length plus a short version) with tags and the register link.
- `host-social-posts`: announcement, reminder, and recap for our company and founder LinkedIn, through `linkedin-social-writer`.

## Automation Boundary

Ink drafts every field, email, and post. Submitting the HTC form and sending the email are **manual**. They may happen through the browser or a connected mail tool only after the user explicitly approves that specific submit or send. Ink never ticks the privacy-policy consent box on the user's behalf without approval.

## Links

- Parent program: `../event-marketing-operating-system/`
- Event guidance: `.agents/channel-content-writer/references/channels/events-sales.md`, `formats/event-hosting.md`, `formats/event-promotion-follow-up.md`, `formats/meetup-roundtable.md`, `formats/event-talk-workshop.md`
- LinkedIn writer: `.agents/linkedin-social-writer/SKILL.md`
- Runner: `.agents/content-program-runner/SKILL.md`
