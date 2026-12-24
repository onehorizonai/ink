# Ink

![Ink banner](assets/readme/ink-banner.jpg)

A marketing workflow system for repeatable programs and one-off content across social, video, audio, email, community, owned, paid, partner, direct, product, event, and sales channels. Dedicated LinkedIn, Reddit, blog, and website brief workflows are included as first-class adapters, while broader channels use a generic channel-native writer. Your drafts and corpus files stay on your machine. Your context and content pipeline live in One Horizon.

Ink is a [One Horizon](https://onehorizon.ai/?utm_source=github&utm_medium=ink&utm_content=readme) project for Claude Code, Cursor, and Codex. It reads your published archive and One Horizon context, runs a consistent workflow, and tracks your content pipeline without locking anything in the cloud.

Claude Code and Cursor are the smoothest path. Codex works too; it just needs one extra sync step to pick up the repo skills.

## What Ink does

- Surfaces content ideas from your archive, live signals, and One Horizon context — then logs each selected idea as a One Horizon approval record
- Drafts LinkedIn posts, comment replies, DMs, DM replies, and reposts
- Researches subreddits before drafting so the post fits the community
- Drafts Reddit posts and follow-up replies that read native to the thread
- Writes blog posts with internal research, staged review passes, and optional image sourcing
- Drafts or prepares channel-native handoffs for broader channels through a channel/format registry covering social, video, audio, email, communities, paid/partner, direct/product messaging, events, and sales collateral
- Turns approved One Horizon ideas into reviewable drafts, with Blog staying on one initiative from idea to PR review
- Creates concise locked briefs for new or updated website pages
- Builds repeatable Content Programs for recurring series, campaigns, creative formats, calendars, and performance tracking across any marketing channel or production surface
- Runs humanizer, tone, style, fact-check, and URL review on every draft
- Logs approved posts to local corpora and records each published item as a One Horizon initiative
- Keeps drafts, secrets, and corpus files local and out of git

## Quick start

### 1. Clone the repo

```bash
git clone https://github.com/onehorizonai/ink ink
cd ink
```

### 2. Install `uv`

Ink uses `uv` to run local helpers and MCP servers.

On macOS:

```bash
brew install uv
```

On other platforms, use the [official uv installation guide](https://docs.astral.sh/uv/).

### 3. Open the cloned folder in your assistant

Open the repo root, not a subfolder. That gives the assistant access to the repo files and repo-local skills.

- Claude Code: start Claude Code from the `ink/` folder
- Cursor: open `ink/` as the project or workspace
- Codex: add `ink/` as a project

Ink commits repo-local MCP config for its local research and image tools. Install One Horizon separately in the assistant you use, then open the repo root so the assistant can see the repo-local skills, references, and local MCP config.

#### Codex only: run the sync step once for skills

```bash
./scripts/sync_repo_skills.sh codex
```

This step is for Codex only.

Codex does not automatically pick up repo-local skills from `.agents/`. This script links the repo's skill folders into your local Codex skills directory so Codex can see them.

Run it:

- once after cloning
- again after pulling changes that update repo skills
- any time Codex is missing the repo skills

Codex loads the skill list when a session starts. Running the sync script in an already-open thread does not reliably refresh that thread's available skills.

If the skills or local MCP tools still do not appear in Codex after syncing, start a new Codex thread or restart the Codex app or CLI and open the repo again.

### 4. Connect One Horizon

Ink stores your live author and company context in [One Horizon](https://onehorizon.ai/?utm_source=github&utm_medium=ink&utm_content=readme) so it is available across sessions and assistants.

Install the One Horizon MCP server in the assistant you use:

- [Claude Code setup](https://onehorizon.ai/docs/integrations/claude-code)
- [Cursor setup](https://onehorizon.ai/docs/integrations/cursor)
- [Codex setup](https://onehorizon.ai/docs/integrations/codex)

After setup, Ink workflows use the needed One Horizon tool call directly. If a One Horizon tool call is missing or fails, start a new session or restart the assistant and open the repo again.

### 5. Run setup once

In your assistant, run:

```text
Setup ink
```

This is the normal path. You do not need to create `.local/` folders by hand first.

It will:

- verify the One Horizon MCP connection
- ask for your website and LinkedIn profile
- pull in the public context it needs
- confirm any new author context docs before creating them
- create missing author-scoped context docs in One Horizon

### Optional: configure multiple Ink profiles

Ink can keep multiple brands or One Horizon workspaces separate. Create the local profile registry:

```bash
mkdir -p .local/context
cp .local/templates/ink-profiles.local.template.json .local/context/ink-profiles.local.json
```

Each profile maps a label, `workspaceId`, author, website, source repo, local LinkedIn/Reddit/blog/channel draft roots, optional Content Program roots, blog publishing config, and optional image provider/upload configs. The file is gitignored and machine-local.

When more than one profile is configured, Ink asks which profile to use unless your prompt names one or `INK_PROFILE` is set:

```text
Use Ink profile Product A to find three content ideas.
```

```bash
INK_PROFILE=product-a python3 .agents/linkedin-social-writer/scripts/validate_corpus.py
```

The tracked starter template uses placeholder profile IDs and placeholder workspace IDs. Copy it to `.local/context/ink-profiles.local.json`, then fill real workspace IDs, author details, websites, and local paths only in that ignored local file.

### 6. Start writing

Good first prompts:

- `Find three content ideas I should write next`
- `Draft a LinkedIn post about...`
- `Research the best Reddit communities for...`
- `Draft a Reddit post about...`
- `Outline a blog post about...`
- `Draft an Instagram Reel script about...`
- `Create a newsletter issue about...`
- `Draft an e27 contributor article about...`
- `Create missing context docs from my website and LinkedIn`
- `Create a Content Program for a weekly meme carousel`

# Usage guides

## Set up Ink once

Run `one-horizon-context-setup` once after cloning, then again any time your context changes.

If `.local/context/ink-profiles.local.json` contains more than one profile, name the profile in your prompt or answer the profile question before setup creates docs. The setup skill creates context docs and Ink parent initiatives inside the selected profile workspace only.

Guided example:

```md
User:
Set up Ink

Agent:
I can do that. What is the primary company site?

User:
https://piedpiper.com

Agent:
What is the LinkedIn profile URL?

User:
https://www.linkedin.com/in/richard-hendricks

Agent:
I’ll resolve the author in One Horizon, use the standard setup, and skip personal-life for now. If author context docs already exist, I’ll leave them unchanged.

...
```

What happens:

- verifies the One Horizon MCP connection
- resolves the author through One Horizon
- checks for existing author-scoped One Horizon context docs
- asks for the minimum missing facts
- checks whether anything can be overwritten
- creates missing One Horizon author context docs and parent initiatives

## Find what to write next

Start with `content-idea-finder` when you want to choose the topic before you commit to a post, article, video, email, community prompt, or other marketing output. It files the chosen idea in One Horizon as `[Ink Idea] [Channel] ...`. Blog ideas start as one initiative under `Ink - Blog`; generic non-specialized channel ideas can live under `Ink - Channel Content`.

Example prompt:

```text
Find five content ideas for me.
Give me ideas across LinkedIn, newsletter, YouTube Shorts, Discord/community, and blog based on my current context, recent themes, and gaps in my existing content.
```

Content idea workflow:

```mermaid
flowchart TD
    A["Set the goal, audience, timing, and channel"] --> B["Resolve Ink profile and load minimum One Horizon context"]
    B --> C["Pull trend sources and current signals"]
    C --> D["Check One Horizon and the published archive for overlap"]
    D --> E["Pick the strongest idea"]
    E --> F{"Best-fit channel?"}
    F -- "LinkedIn" --> G["File [Ink Idea] [LinkedIn]"]
    F -- "Reddit" --> H["File [Ink Idea] [Reddit]"]
    F -- "Blog" --> I["Create one [Ink Idea] [Blog] initiative under Ink - Blog"]
    F -- "Generic channel" --> L["Create [Ink Idea] [Channel] under Ink - Channel Content"]
    G --> J["Review in One Horizon"]
    H --> J
    I --> J
    L --> J
    J --> K["Move approved ideas to Planned"]
```

## Write for e27

Use `channel-content-writer` with destination `e27` for contributor thought leadership, pitches, and submission packages. Ink loads the [e27 editorial guide](.agents/channel-content-writer/references/channels/e27.md), article format, and selected author's One Horizon publication brief. Public platform guidance stays in the repo; personal context stays in the selected workspace.

```text
As the author in my One Horizon profile, draft an e27 contributor article about the hidden review cost of AI-generated software. Use my e27 brief and check recent coverage before choosing the argument.
```

The author reviews and submits through their own e27 account. Article preparation does not imply submission or acceptance.

## Build a Content Program

Use `content-program-builder` when the work should become a repeatable marketing motion instead of a one-off post.

Content Programs cover recurring series, campaigns, repeatable creative formats, asset workflows, calendars, performance trackers, and semi-manual processes across any marketing channel or production surface where Ink can standardize prompts, drafts, scripts, handoffs, review, and tracking.

Example prompts:

```text
Create a Content Program for a weekly meme carousel aimed at engineering managers.
```

```text
Create a Content Program for YouTube Shorts and TikTok clips from our weekly product learnings.
Ink should generate scripts, shot lists, captions, and manual editing handoffs.
```

```text
Create a Content Program for quarterly hosted events and conference attendance.
Ink should prepare event strategy, promotion, run-of-show, logistics handoffs, follow-up, and performance tracking.
```

Program workflow:

```mermaid
flowchart TD
    A["Resolve Ink profile"] --> B["Clarify goal, audience, channels, routes, cadence, and automation boundary"]
    B --> C["Ask required storage question"]
    C --> D{"Local/private or public/tracked?"}
    D -- "Local/private" --> E["Create local pack under .local/content-programs/<profile-id>"]
    D -- "Public/tracked" --> F["Create tracked open-source-safe pack under content-programs"]
    E --> G["Write README, program.yaml, workflow, formats, prompts, calendar, performance tracker"]
    F --> G
    G --> H["Validate the program pack"]
    H --> I["Optional [Ink Program] record in One Horizon"]
```

Use `content-program-runner` after a program exists and you want to create one or more runs. Runs can route to specialized skills when they exist, use `channel-content-writer` for broad channel-native outputs, or return manual handoff bundles for steps that require external tools such as schedulers, email platforms, design editors, music generators, video editors, or ad platforms.

Content Programs inherit reusable channel and format guidance from `.agents/channel-content-writer/references/channel-format-index.md` and `.agents/channel-content-writer/references/channel-format-registry.csv`. Put shared channel behavior, deliverability, compliance, platform norms, and reusable format rules in channel/format references; use programs only for repeatable audience, cadence, campaign, asset, approval, and KPI constraints.

Before creating a new Content Program, Ink must ask whether the pack should be `local/private` or `public/tracked` as part of this open-source repo. Tracked starter packs live in `content-programs/` and must be generic enough for open-source users. Private selected-profile packs belong under `.local/content-programs/<profile-id>/` unless the profile config overrides `contentProgramRoots`.

Use `.agents/content-program-builder/references/channel-taxonomy.md` for canonical channel slugs. Every canonical slug must resolve through `.agents/channel-content-writer/references/channel-format-registry.csv` to either a dedicated adapter, shared channel/format guidance, or a documented manual handoff boundary.

## Plan useful resources and practical sessions

Ink can plan value beyond posts: question cards, cheat sheets, canvases, editable templates, worked examples, small utilities, research resources, bounded assessments and practical sessions. Start with a concrete audience task, inspect strong existing alternatives, then choose a useful artifact and a credible distribution route. Personal accounts, customers, partners, integration providers and guest sessions can matter as much as brand pages, press and newsletters.

Use the shared [audience-value resource format](.agents/channel-content-writer/references/formats/audience-value-resource.md) for reusable selection and review rules. Company-specific plans stay in the selected profile's context/program. Physical cards and posted invitations use the [direct-mail guide](.agents/channel-content-writer/references/channels/direct-mail.md); delivery and purchases remain manual unless separately authorized. Search visibility, AI citations and assessment results must not be invented or guaranteed.

Example: `Research useful resources for our audience. Compare a checklist, template, worked exercise, small tool and guest session. Recommend the smallest useful trial, explain who would share it, and update our existing context without duplicating tool tickets.`

## Write a LinkedIn post

Use `linkedin-social-writer` when you are ready to draft.

Example prompt:

```text
Draft a LinkedIn post about why most AI workflow demos fall apart in production.
```

LinkedIn workflow:

```mermaid
flowchart TD
    A["Build the brief"] --> B["Ask only the missing questions"]
    B --> C["Resolve Ink profile and load minimum One Horizon context"]
    C --> D["Pull 3 to 5 relevant LinkedIn examples"]
    D --> E["Draft the post"]
    E --> F["Run humanizer pass"]
    F --> G["Run tone review"]
    G --> H["Run style review"]
    H --> I{"Needs fact check?"}
    I -- "Yes" --> J["Run fact check"]
    I -- "No" --> K["Finalize draft"]
    J --> K
    K --> L{"Save unpublished draft?"}
    L -- "Yes" --> M["Write to selected profile draft root"]
    L -- "No" --> N["Ready for manual publishing"]
    M --> N
    N --> O["Publish manually on LinkedIn"]
    O --> P["Store final shared version in the corpus if needed"]
```

How LinkedIn publishing works:

- Ink does not post to LinkedIn for you.
- Ink writes drafts and corpus entries locally.
- You review the final copy, then publish it yourself on LinkedIn.
- Use `linkedin-finalize-post` if the draft still needs a final pass before you save it.
- Use `linkedin-store-post` if you already published it and just want the exact text logged.

## Research Reddit communities

Start with `reddit-research` when the first question is where the topic belongs.

Example prompt:

```text
Find the best Reddit communities and recent winning post patterns for founders talking about AI workflow reliability.
```

## Write a Reddit post

Once you know the subreddit and angle, `reddit-social-writer` handles the draft.

Example prompt:

```text
Draft a Reddit post for r/startups about why early founder outreach should stay manual before automation.
```

How Reddit writing works:

- Ink does not post to Reddit for you.
- It checks subreddit fit, rules, and recent top posts before it starts writing.
- It writes posts and follow-up replies locally.
- Use `reddit-finalize-post` if the draft still needs a final review before you save it.
- Use `reddit-store-post` if it is already live and you just want the exact text logged.

## Write a blog post

Use `blog-post-writer` when you want a full article draft.

If you already know the shape you want, say it up front. If you do not, Ink will ask before it starts research or outlining.

Supported blog post types:

- `opinion / argument`
- `explainer`
- `comparison`
- `product / deep dive`
- `personal essay / rant`
- `journal / dispatch`
- `reflective / inspirational`
- `review`

Example prompts:

```text
Write a blog post about why agent workflows break between demo and deployment.
```

```text
Write an explainer blog post about why agent workflows break between demo and deployment.
```

```text
Write a comparison blog post about roadmap-first versus ticket-first AI workflows.
```

Blog workflow:

```mermaid
flowchart TD
    A["Move the [Ink Idea] [Blog] initiative to Planned"] --> B["Run content-creation-runner"]
    B --> C["Rename the same initiative to [Ink Draft] [Blog]"]
    C --> D["Use or normalize the stored Blog type"]
    D --> E["Resolve Ink profile and load minimum One Horizon context"]
    E --> F["Research archive, context, and fresh sources"]
    F --> G["Validate outline and image plan"]
    G --> H["Write pass one"]
    H --> I["Write pass two"]
    I --> J["Run the six review passes"]
    J --> K["Update Source Idea, Draft, Review Notes, and Automation"]
    K --> L["Leave the initiative in In Review"]
    L --> M{"Human decision?"}
    M -- "Needs edits" --> N["Add feedback and move it to Planned or In Progress"]
    N --> O["Run content-publishing-runner"]
    O --> P["Revise the draft in place"]
    P --> L
    M -- "Ready to publish" --> Q["Move it to Planned or In Progress"]
    Q --> R["Run content-publishing-runner"]
    R --> S["Rebuild publish-ready MDX and open a PR"]
    S --> T["Comment with PR result and leave it in In Review"]
```

How blog writing works:

- Approved blog work starts as one `[Ink Idea] [Blog]` initiative under `Ink - Blog`. Drafting renames that same record to `[Ink Draft] [Blog]`.
- The initiative document keeps the whole handoff in one place: `## Source Idea`, `## Draft`, `## Review Notes`, and `## Automation`.
- Direct blog-writing prompts still ask what kind of post this should be before research, outline, or draft work.
- Approved Blog idea initiatives use the stored `Blog type` without asking again unless it is missing or inconsistent.
- If you already imply a type in a direct prompt, Ink tells you what it thinks you mean and asks you to confirm or correct it.
- If you say something broad like `article`, `story`, or `essay`, Ink maps that to a concrete post type and checks the mapping with you first.
- The confirmed type changes which archive examples it pulls, which playbook it checks, and how much personal context it loads.
- Review comments stay on that same initiative. `content-publishing-runner` picks up the thread, rebuilds the reviewed draft, opens a pull request, and posts the result back there.
- If you use blog images, `blog-image-finder` handles search and download, and `blog-image-uploader` handles S3 upload.

## Create a website page brief

Use `page-brief-builder` when you need a proper brief for a new or updated website page before anyone starts writing copy or building.

In Codex, if a natural prompt does not route correctly, name the entry skill directly:

```text
Use page-brief-builder to create a brief to update our alternative to Linear page.
```

Typical prompts:

```text
Create a brief for a new product page about automated reporting.
```

```text
Write a landing page brief for our AI support offering.
```

```text
Update the brief for this existing help page: https://example.com/help/billing
```

```text
Use page-brief-builder to create a structured brief for a comparison page between our product and manual workflows.
```

It will:

- ask for missing context before it starts guessing
- look at relevant pages on your site
- check competitor or comparable pages
- brainstorm up to 3 viable page directions
- recommend one direction or pause and ask you to choose when multiple directions stay viable
- work through SEO, positioning, proof, objections, and CTA logic
- use [copywriting](.agents/copywriting/SKILL.md) to lock exact H1, metadata, section headings, supporting-content modules, and CTA labels inside the brief
- validate claims when needed
- return one concise locked implementation brief with exact page changes, required links, and CTA labels

It will not:

- write final marketing copy
- output HTML, CSS, JS, React, or components
- turn the brief into implementation code
- return a loose research summary disguised as a brief

## When to use [copywriting](.agents/copywriting/SKILL.md)

Use [copywriting](.agents/copywriting/SKILL.md) when you want actual page copy drafted, rewritten, or tightened.

If routing is ambiguous, name it directly:

```text
Use copywriting to write homepage copy for our analytics product.
```

It should also trigger from plain requests like:

- `Write copy for this landing page`
- `Rewrite this feature page`
- `Improve this page copy`
- `Give me headline help`
- `Give me CTA copy for this pricing page`

In this repo, the split is simple:

- `page-brief-builder` for the strategy and brief
- `page-brief-copy-playbook` for copy guidance inside that brief
- [copywriting](.agents/copywriting/SKILL.md) for the final page copy once the brief is clear

If you want both, just say so:

```text
Use page-brief-builder to create the brief first.
After that, use copywriting to draft the page copy.
```

## Review a draft without starting over

If the draft already exists and you only want one kind of pass, call the review skill directly.

- `content-humanizer`: remove AI tells early
- `content-tone-review`: check voice, stance, and personal-detail level
- `content-style-review`: tighten flow, readability, and persuasion
- `fact-check`: verify dates, names, numbers, product facts, and other unstable claims
- `source-url-check`: verify URLs in blog articles
- `blog-post-ramsay-review`: get a blunt late-stage review of a blog draft

## Store published content in the corpus

Use these skills when the writing already exists and you want it saved in the selected profile's corpus. Each skill also creates a One Horizon child initiative under the matching channel parent (`Ink - LinkedIn` or `Ink - Reddit`) in the selected profile workspace so your published work is tracked in one place.

- `linkedin-finalize-post`: final pass, then optional storage when approval is explicit
- `linkedin-store-post`: store content that was already shared or published
- `reddit-finalize-post`: final pass, then optional storage when approval is explicit
- `reddit-store-post`: store Reddit content that was already shared or published

## Run the One Horizon content pipeline

Use these skills when a local automation or manual prompt should move content through One Horizon. This repo defines the workflows; automation scheduling is configured outside the repo.

- `content-creation-runner`: finds planned `[Ink Idea]` records, drafts dedicated Blog/LinkedIn/Reddit outputs or generic channel handoffs, and updates Blog initiatives in place.
- `content-publishing-runner`: finds `[Ink Draft]` initiatives in `Planned` or `In Progress`, applies new comments, returns revisions to `In Review`, or prepares publish-ready output.

In this pipeline, the selected Ink profile's One Horizon workspace is the source of truth. Ideas, draft bodies, review notes, and publish handoffs all live there. Publishing, scheduling, sending, uploading, editing, or external tool execution still happens by hand unless a real integration exists and is explicitly used. Blog publishing rebuilds the reviewed draft and opens a pull request on the same Blog initiative.

When a workflow finds an existing Ink initiative outside the matching channel parent, it should move it under `Ink - Blog`, `Ink - LinkedIn`, `Ink - Reddit`, `Ink - Website Briefs`, `Ink - Programs`, or `Ink - Channel Content` before continuing.

Content Programs use `Ink - Programs` for `[Ink Program]` definitions and `[Ink Program Run]` manual or semi-manual run work. Specialized channel outputs still stay under their existing channel parents. Generic non-specialized outputs may use `Ink - Channel Content`. All can link back with optional `program_id`, `format_id`, `run_id`, and `campaign_id` metadata.

Publishing workflow:

```mermaid
flowchart TD
    A["Find a [Ink Draft] item in Planned or In Progress"] --> B["Load the record, comments, and channel"]
    B --> C{"Human feedback exists?"}
    C -- "Yes" --> D["Revise the draft in place"]
    D --> E["Set the initiative to In Review"]
    C -- "No" --> F{"Which channel?"}
    F -- "LinkedIn" --> G["Comment with final copy for manual LinkedIn publishing"]
    F -- "Reddit" --> H["Comment with final post and target subreddit"]
    F -- "Blog" --> I["Rebuild from ## Draft and open a PR"]
    F -- "Generic channel" --> K["Prepare final channel-native handoff"]
    G --> E
    H --> E
    K --> E
    I --> J["Comment with PR URL on the same Blog initiative"]
    J --> E
```

## Skill guide

### Core workflows

| Skill | Use it for |
| --- | --- |
| `one-horizon-context-setup` | Create missing One Horizon author context docs |
| `content-idea-finder` | Decide what to write next |
| `channel-content-writer` | Draft or prepare channel-native output for broad channels without dedicated Ink skills |
| `content-program-builder` | Create or update repeatable Content Program packs |
| `content-program-runner` | Create runs from an existing Content Program |
| `content-creation-runner` | Turn approved Ink ideas into review drafts |
| `content-publishing-runner` | Revise draft initiatives or prepare publish-ready output |
| `linkedin-social-writer` | Draft LinkedIn posts, replies, DMs, and reposts |
| `linkedin-finalize-post` | Final-pass a LinkedIn draft and store it when approved |
| `linkedin-store-post` | Store LinkedIn posts that already exist |
| `reddit-research` | Find the right subreddits, rules, and recent winning post patterns |
| `reddit-social-writer` | Draft Reddit posts and follow-up comment replies |
| `reddit-finalize-post` | Final-pass a Reddit draft and store it when approved |
| `reddit-store-post` | Store Reddit posts or replies that already exist |
| `blog-post-writer` | Write full blog drafts from brief to article |
| `page-brief-builder` | Create a concise locked brief for a new or updated website page |
| `copywriting` | Write, rewrite, or improve final marketing copy for website pages |

### Website page brief suite

| Skill | Use it for |
| --- | --- |
| `website-brief-intake` | Capture required inputs and missing context |
| `website-pattern-analyzer` | Inspect same-site page patterns and update-page changes |
| `competitor-page-research` | Research competitor or comparable pages |
| `page-seo-intent-planner` | Plan search intent, exact metadata, links, and overlap risk |
| `page-positioning-strategist` | Define value proposition, proof, objections, and claims ledger |
| `conversion-cta-planner` | Plan CTA logic, friction handling, and conversion support |
| `page-brief-assembler` | Assemble the final locked brief |
| `page-brief-page-playbook` | Apply local page-type defaults when site evidence is thin |
| `page-brief-seo-playbook` | Apply local SEO and internal-linking rules to the brief |
| `page-brief-copy-playbook` | Apply local hero, proof, CTA, and exact copy-atom rules to the brief |

### Review and quality passes

| Skill | Use it for |
| --- | --- |
| `content-humanizer` | Remove AI-sounding copy early |
| `content-tone-review` | Check whether the draft sounds like the author |
| `content-style-review` | Tighten structure, readability, and persuasion |
| `fact-check` | Verify unstable or external claims |
| `source-url-check` | Check blog source URLs before publishing |
| `blog-post-ramsay-review` | Pressure-test a blog draft late in the process |

### Optional image workflow

| Skill | Use it for |
| --- | --- |
| `blog-image-finder` | Search Unsplash and download candidate blog images into the selected profile's staging folder |
| `blog-image-uploader` | Upload approved blog images to the selected profile's configured S3 bucket; also used for docs screenshots and release-note changelog images via dedicated upload profiles |

## What stays local

The repo keeps the workflow. Your real context, drafts, and secrets stay on your machine.

Keep these local and uncommitted:

- `.local/context/ink-profiles.local.json` for profile routing and local content roots
- `.local/context/blog-publishing.local.md` for legacy/default machine-local blog path state
- any profile-specific blog path file referenced by `blogPublishingConfig`
- private Content Program packs under `.local/content-programs/<profile-id>/`
- private generic channel drafts, examples, assets, and performance notes under `.local/content/<profile-id>/channels/`
- `.secrets/` for API keys, image provider configs, image upload configs, and local image histories
- each profile's LinkedIn corpus root
- each profile's Reddit corpus root
- each profile's blog draft root
- any published blog source folder referenced by the selected profile's blog publishing config

## Advanced setup

Skip this section unless you want MCP research or the blog image flow.

### MCP setup

Ink ships repo-local MCP registration for local stdio servers only:

- `.mcp.json` for assistants that read workspace MCP config
- `.codex/config.toml` for Codex project-local MCP config

Required for live context and write-back:

- One Horizon MCP: follow the official setup for [Claude Code](https://onehorizon.ai/docs/integrations/claude-code), [Cursor](https://onehorizon.ai/docs/integrations/cursor), or [Codex](https://onehorizon.ai/docs/integrations/codex). Do not add One Horizon to repo-local MCP config.

Repo-local tools used by some writing workflows:

- `linkedin-social-research`: `uv run ./.agents/linkedin-social-writer/mcp/social-research/server.py`
- `blog-image-finder`: `uv run ./.agents/blog-image-finder/mcp/image-provider/server.py`
- `blog-image-uploader`: `uv run ./.agents/blog-image-uploader/mcp/blog-image-s3/server.py`

If you want to verify the local MCP setup:

```bash
uv run .agents/mcp/verify_servers.py
```

This script verifies the repo-local stdio servers only. Pass `--profile <profile-id>` when you want image config checks to use a specific Ink profile. It does not verify One Horizon, because One Horizon is configured in your assistant or user-level tooling.

### Unsplash setup for `blog-image-finder`

You need an Unsplash developer app before image search will work.

1. Create or sign in to your Unsplash account.
2. Open [your Unsplash apps](https://unsplash.com/oauth/applications) and create a new application.
3. Copy the app's `Access Key`.
4. Save that key in the selected profile's `imageProviderConfig` path, such as `.secrets/<profile-id>/image-provider.json`.

New Unsplash apps start in demo mode, which is enough for setup and testing. If you end up using this in a real workflow, apply for production access from the Unsplash dashboard after the integration works.

Create the selected profile's image provider config:

```json
{
  "provider": "unsplash",
  "access_key": "YOUR_UNSPLASH_ACCESS_KEY",
  "download_dir": "./.secrets/<profile-id>/downloads/blog-images",
  "history_path": "./.secrets/<profile-id>/image-download-history.json",
  "timeout_seconds": 30
}
```

Keep the key local. Do not commit it. If you plan to ship an Unsplash-backed workflow publicly, read the [Unsplash API documentation](https://unsplash.com/documentation) and the [API guidelines](https://help.unsplash.com/en/articles/2511245-unsplash-api-guidelines), especially the parts about attribution and download tracking.

### S3 setup for `blog-image-uploader`

Create the selected profile's image upload config at its `imageUploadConfig` path:

```json
{
  "bucket": "your-blog-images",
  "region": "your-region",
  "access_key_id": "YOUR_ACCESS_KEY_ID",
  "secret_access_key": "YOUR_SECRET_ACCESS_KEY",
  "session_token": "",
  "endpoint_url": "https://your-s3-endpoint.example.com",
  "public_base_url": "https://cdn.example.com/your-blog-images",
  "key_prefix": "images/posts",
  "history_path": "./.secrets/<profile-id>/blog-image-upload-history.json",
  "addressing_style": "path",
  "timeout_seconds": 30
}
```

Use `addressing_style: "path"` for path-style S3 endpoints. Use `virtual` for bucket-subdomain hosts with matching TLS support. Do not point a profile at another profile's bucket/CDN unless that sharing is intentional.

### S3 setup for release note / changelog images

Release-note hero images on the One Horizon website use a **separate bucket** from blog posts and docs screenshots.

| Surface | Object key prefix | Public bucket | Upload profile |
| --- | --- | --- | --- |
| Blog | `images/posts/...` | `one-ui-blog` | Ink blog `imageUploadConfig` |
| Docs screenshots | `images/screenshots/...` | `one-ui-docs` | `docs-screenshots` |
| **Changelog** | **`images/changelog/...`** | **`one-ui-website`** | **`release-notes-images`** |

Program pack: `.local/content-programs/local/release-notes/`

Create the local credentials file at `.secrets/release-notes-s3.json` (gitignored):

```json
{
  "bucket": "one-ui-website",
  "region": "<region>",
  "access_key_id": "YOUR_ACCESS_KEY_ID",
  "secret_access_key": "YOUR_SECRET_ACCESS_KEY",
  "session_token": "",
  "endpoint_url": "https://<project>.storage.supabase.co/storage/v1/s3",
  "public_base_url": "https://auth.onehorizon.ai/storage/v1/object/public/one-ui-website",
  "key_prefix": "",
  "history_path": "./.secrets/release-notes-upload-history.json",
  "addressing_style": "path",
  "timeout_seconds": 30
}
```

Upload with the `release-notes-images` profile via `image-upload-profile.local.json` in the release-notes program. Pass an explicit `object_key` such as `images/changelog/2-4-0/roadmap.png`. Reference uploaded assets in release-note MDX with `getImageUrl('changelog/2-4-0/roadmap.png')` — not `getDocsScreenshotUrl`.

Capture dashboard screenshots per `.local/content-programs/local/release-notes/references/screenshot-capture.md` (monorepo visual regression README and Playwright helpers).

### Manual blog path setup

Only use this if you want to set the blog path without running `Setup ink`.

Create the selected profile's blog publishing config with the required fields. For the legacy/default One Horizon profile this is `.local/context/blog-publishing.local.md`:

```md
# Blog Publishing Local Config

This file stores machine-local blog path values for one Ink profile.

## Active Paths

- `source_articles_dir`: `/absolute/path/to/published/articles`
- `publish_output_dir`: `/absolute/path/to/published/articles`
- `last_confirmed_on`: `YYYY-MM-DD`
```

## Troubleshooting

- Codex does not show the repo skills:
  Run `./scripts/sync_repo_skills.sh codex`, then restart the Codex app or CLI and open the repo again.
- One Horizon MCP tools are missing in Codex:
  Follow the official [Codex setup](https://onehorizon.ai/docs/integrations/codex), authenticate One Horizon, then start a fresh thread from the repo root.
- One Horizon MCP tools are missing in Claude Code or Cursor:
  Follow the official [Claude Code setup](https://onehorizon.ai/docs/integrations/claude-code) or [Cursor setup](https://onehorizon.ai/docs/integrations/cursor), authenticate One Horizon, then start a fresh session from the repo root.
- Other MCP tools are missing:
  Make sure you opened the repo root so the assistant can see `.mcp.json` or `.codex/config.toml`. Start a new session if the server does not appear.
- Writing feels generic:
  Run `Setup ink` again or ask Ink to refresh your context from your website and LinkedIn.
- Unsplash image search does not work:
  Confirm you created an Unsplash app and saved the `Access Key` in the selected profile's `imageProviderConfig`.

## Repo layout

- [.agents](.agents): the repo skills, references, templates, and MCP helpers
- [.local](.local/README.md): local profile setup contract, starter templates, and ignored runtime context
- [content/linkedin](content/linkedin/README.md): legacy/default LinkedIn corpus workspace
- [content/reddit](content/reddit/README.md): legacy/default Reddit corpus workspace
- [content/blog](content/blog/README.md): local blog workspace
- [scripts](scripts): repo helper scripts

## License

This repo is released under [Apache-2.0](LICENSE).

## Contributing

Contributions are welcome, especially for setup fixes, doc fixes, new skills, and integration support.

If you want to contribute:

1. Open an issue first for larger changes, new workflows, or new integrations.
2. Keep each pull request focused on one clear change.
3. Explain the user-facing impact, not just the implementation details.
4. Update the README or skill docs when setup or behavior changes.
5. Never commit `.local/`, `.secrets/`, private corpora, or other local-only content.

The repo also includes:

- a pull request template for describing the change, review path, and checks
- a bug report template for setup, workflow, MCP, and skill issues
- a feature request template for new workflows and improvements

### Versioned social review bundles

`scripts/social_batch.py <batch.json>` validates an explicit profile/workspace
bundle and prints its canonical approval hash. `scheduling_intents` requires the
expected reviewer ID, exact approved hash, future timezone-aware slots, sources,
alt text and public media URLs. Persist each idempotency key before a provider
write; an uncertain result must be reconciled, never blindly retried. The helper
produces intents only. Real scheduling and read-back use the connected Metricool
MCP, with channel/brand IDs verified from the live account.

`scripts/render_social.mjs` renders a brand-owned HTML template and JSON payload
with explicit Playwright module and font paths. It escapes copy, loads the brand
font and rejects safe-area overflow. Brand contracts can require an explicit
allowed layout and minimum content font size; visible content descendants are
checked too, so a large container cannot hide undersized or overflowing copy. Fit Horizon keeps its existing GTM renderer;
this renderer does not replace its store asset workflow. Brand templates, private
programs, drafts, credentials and performance data do not belong in Ink's public
repository.

Non-One Horizon profiles must set their own `gtmReleaseLock`. A lock can specify
an exporter path within its source repo and the snapshot hash field. This avoids
using One Horizon's release pin or exporter assumptions for another brand.

`render_batch.mjs <profile> <batch.json> [registry.json]` routes each unique slide through the
profile's `socialRenderer` adapter and hashes the actual PNG bytes. Changed bytes
invalidate the previous media URL and approval hash. Configure `gtm-cli` for an
existing brand renderer or `html` for a brand-owned template, font and explicit
Playwright module. No implicit brand or workspace fallback is allowed.

An explicit run registry can select an adopted composition library for new batches
without changing historical profile defaults. Batch rendering rejects a repeated
photograph across concepts or slide positions, including resized or renamed
copies identified by source ID or SHA-256. Give channel adaptations of one concept
the same `conceptId`; they may share the photograph at the same slide position.
Keep photo history, release-feature coverage, editorial variation and individual
mobile QA in the private program workflow. The renderer does not infer semantic
variety or grant publication approval.

`knowledge_mcp.py` reads the selected profile's private `knowledgeMcpConfig` and
supports only `search`/`retrieve` tool calls using MCP 2026-07-28 discovery and
per-request metadata. Follow the exact IDs, dates and warnings in each result.

`write_release_log.py` writes only reviewed release metadata to the selected
profile's bucket. This JSON writer is separate from the images-only skill. All
writers must run on the same Mac through its exclusive local lock: the configured
Supabase S3 endpoint was tested and does not honor conditional PUT headers.

Brand HTML templates now carry an adjacent `template-contract.json` and asset
manifest. The renderer embeds approved logo/icon files, safely injects structured
JSON, waits for fonts/images/paint and rejects template script errors, overflow
or repeated footer domains. Each template declares its profile; batch rendering
rejects a different brand's template. Visual data stays structured and editable,
while layout decisions remain in the owning brand repository.

A brand can opt a visual kind into a product image layout through
`imageVisualLayouts` in its template contract. The payload's visual supplies a
PNG filename beside the payload and its alt text. The renderer embeds the file
and the owning brand template defines its placement and scaling.

Social batches specify primary channel plus explicit `channels`: Instagram always
uses `["instagram", "facebook"]` in one scheduled item. LinkedIn uses its own
caption and all reviewed teaching slides; `documentTitle` is required for the
PDF carousel conversion. Single-image payloads must have an empty `slideLabel`.
`metricool_update_payload` preserves the full current post and selected network
settings/tags while removing unselected network defaults rejected by Metricool.
Always reconcile provider UUID/ID and read back every amended post; do not turn
an uncertain update into a new post. Brand header-box contracts reject carousel
position drift independently of normal font-size and overflow checks.

### Blog image review

Inspect every [final crop](.agents/blog-image-finder/SKILL.md#visual-check) against the article's subject, language and market. Keep the observations private. For blogs using Latin script and euros, set `"blogImagePolicy": "latin-euro"` in the selected local profile to enforce this review in the release writer. The check uses Swift and macOS Vision locally. It blocks images with two or more detected non-Latin letters or a non-euro currency symbol. OCR can miss text and cannot distinguish all languages or document types.

Keep `image-inventory.json` beside `reviewed.mdx` and the `assets/` directory, or set `article` and `imagesDir` in the inventory to the actual paths relative to that file. Include one entry per distinct cover and inline file. Preserve existing source and rights fields.

```json
{
  "assets": [
    {"file": "lunch.webp", "sha256": "<final file hash>", "localeFit": "neutral", "localeEvidence": "Restaurant table with plates and glasses. No visible writing."},
    {"file": "receipt.webp", "sha256": "<final file hash>", "localeFit": "local", "localeEvidence": "Dutch receipt showing lunch items, btw and euro amounts."}
  ]
}
```

Run `python3 scripts/check_blog_images.py path/to/image-inventory.json` before staging. Confirm the deployed assets match those hashes. Pass `--image-review path/to/image-inventory.json` to `scripts/write_release_log.py` once per new record. The writer rechecks each local file and matches the reviewed MDX hashes to new records before writing. Existing history needs no new inventory. The writer's standalone `--check` validates record structure only.

### Explicit historical blog dates

The release-log writer accepts an explicit `backfill: true` record for a historical
editorial date only when a user requests it. Keep the real `sourceReviewedAt` and
`publishedAt` timestamps on the same actual Amsterdam day. New backfill records
require `scripts/write_release_log.py --allow-backfill`; ordinary scheduled runs
do not use this flag. Existing backfill records remain part of immutable history
and can be preserved by later normal releases without renewed backfill authority.
The reader must support the flag before the log is written. `--check` validates
record structure; the write path also verifies history and authorization under
the existing exclusive local publication lock.

### Creative direction reviews

`node scripts/render_creative.mjs <profile> <creative-manifest.json> <explicit-adapter.json>`
renders experimental, review-only v8 layouts from the owning brand repository.
The adapter is supplied for this run; it never replaces the production profile
renderer. A manifest contains eight directions: seven unpaginated pairs and one
complete six-slide carousel, twenty images in total. Each direction carries its
brief, sources, alt text and independent Instagram/Facebook and LinkedIn copy.
Six captions are substantial and two medium; channel limits include credits.

Assets remain inside the private run, with exact SHA-256, source and alt metadata.
Brand contracts define allowed layouts, asset counts and header anchors per
composition family. Different compositions can keep their own anchors. Long
copy fails instead of shrinking type. Inspect every full-size and 360px export;
a successful geometry check is only one part of visual review. Candidate creation
never grants publication approval. Select directions first, then prepare a new
exact-hash social batch through the existing approval flow.
