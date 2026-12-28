---
title: FAQ
hide:
    - navigation
---

# Frequently Asked Questions

## The Basics

### What is StashDB?

StashDB.org is the shared public instance of Stash-Box, the metadata database software built for Stash. It holds information about scenes, performers, studios and tags that you can pull into your own installation of Stash. It does not host any video files, or link to anywhere they can be downloaded.

Very few users will ever need to host a Stash-Box of their own. If the terminology is confusing, just focus on [connecting StashDB to Stash](/getting-started/accessing-stashdb.md#connecting-to-stash). Other public Stash-Boxes are listed in [Accessing Stash-Boxes](/guides/accessing-stash-boxes.md).

### What is the goal of StashDB?

StashDB's goal is to give Stash users accurate metadata to organize their collections with. Stash, Stash-Box and StashDB are all part of the same project, so pulling information from StashDB into Stash is easier and more versatile than from other sources, and thanks to [perceptual hashes](#whats-a-phash), your files will often match a scene on StashDB even when they aren't identical to anyone else's copy.

StashDB puts accuracy and quality ahead of speed. Other databases aim to cover as much as possible, and fill themselves with automated scrapers. StashDB is deliberately built on manual edits, made by a community of contributors: every edit has to [name its sources](/edits/index.md#edit-comments), and stays open to [votes](/edits/index.md#voting) from other editors before it's applied.

That makes StashDB slower to grow, and that is intended. If you aren't interested in contributing that way, StashDB isn't for you, and your energy is better spent on other projects.

### What's a pHash?

A [perceptual hash](https://hackerfactor.com/blog/index.php%3F/archives/432-Looks-Like-It.html){:target="_blank"} (pHash) is a fingerprint generated from what a video looks like, rather than from the exact bytes of its file. Your file doesn't have to match anyone else's exactly: as long as it _looks_ similar enough to a fingerprint someone has submitted, Stash can match it to the scene on StashDB. In Stash, pHashes are also used by the "Scene duplicate checker" in the "Tools" tab of the Settings page.

pHashes still match when a video has a different resolution or encoding, or even a small watermark, but a different duration easily throws them off: a trimmed intro or an added outro is often enough. They are also less reliable for very short videos, and for static ones where little changes on screen, such as a single performer talking to the camera, which can match other videos that look alike.

Stash doesn't generate pHashes by default. Turn on "Generate video perceptual hashes" when you scan, or run the "Generate" task with "Video perceptual hashes" selected. Your pHashes are submitted along with your other fingerprints when you match scenes in the Scene Tagger, and are included automatically when you [submit a draft](/guides/submitting-drafts.md).

### What's a StashID?

A StashID is the unique identifier of an entry on StashDB, the string of numbers and letters at the end of its URL. When you match a scene, performer, studio or tag in Stash's Tagger, or with the Identify task or a Stash-Box scraper, its StashID is saved to the entry in Stash. This links your entry to StashDB for future matches and scrapes, even if you rename it.

### Where do I report mis-matched fingerprints?

If the only wrong fingerprints on a scene are ones you submitted, remove them yourself: open the scene's "Fingerprints" tab on StashDB, and click the check mark next to the submission count of each one.

Anything else goes in our [backlog spreadsheet](https://docs.google.com/spreadsheets/u/0/d/1eiOC-wbqbaK8Zp32hjF8YmaKql_aH-yeGLmvHP1oBKQ/edit){:target="_blank"}, where we log corrections that can't be made from StashDB's UI until they can be handled. It has several pages, so make sure you find the right one.

### Can I get a copy of the database?

No. StashDB is backed up, but the backups aren't public, and won't be made public any time soon. To use StashDB's information, [connect it to Stash](/getting-started/accessing-stashdb.md#connecting-to-stash).

---

## Editors

### How do I update my pending edit?

Open the edit's own page by clicking its heading in the top left of the edit card, such as "Create Scene" or "Modify Performer". The "Update Edit" button at the bottom of the page opens the edit form as you submitted it. Make your changes, and leave an [edit comment](/edits/index.md#edit-comments) explaining them before you submit it again.

Each edit can only be updated a limited number of times, and the edit page shows how many updates you have left. Once they're used up, you'll have to [cancel the edit](#how-do-i-cancel-my-pending-edit) and submit a new one.

Updating an edit resets it: every YES and NO vote is changed to ABSTAIN, and its voting period starts over. By default, everyone who voted gets a notification asking them to review the changes and vote again.

Every update slows down the edit queue, so make your changes in as few updates as you can, or better still, get the edit right the first time. Excessive and unnecessary updates are an [abuse of the edit system](/moderation/enforcement.md#abuse-of-the-edit-system_1).

### How do I cancel my pending edit?

You might want to cancel your edit when it needs more changes than you have updates left, or when it has collected NO votes and you'd rather not have it rejected.

Open the edit's own page by clicking its heading in the top left of the edit card, and click the red "Cancel Edit" button at the bottom of the page.

Cancelling can't be undone, and a cancelled or rejected edit can't be revived: to try again, you'll have to submit a new edit from scratch.

### When can I vote on somebody else's edits?

You get the VOTE role automatically once 10 of your edits have been accepted: you don't need to ask for it. Your user page shows your roles.

Every edit on StashDB is accepted or rejected by the votes of other editors. If you can vote, check the [edit queue](https://stashdb.org/edits){:target="_blank"} now and then, and follow the [voting guideline](/edits/index.md#voting). Voting on more edits than you submit helps keep the queue moving for everybody.

Abusing the voting system can cost you your edit access: see [what counts as abuse](/moderation/enforcement.md#abuse-of-the-voting-system_1). Only [ask for votes](/edits/index.md#asking-for-votes) on your own edit in the situations the guideline allows.

### How many votes does it take to accept or reject an edit?

That depends on whether the edit is destructive. Destructive edits are mostly merges and destroys.

A _**non-destructive**_ edit is accepted as soon as it has three YES votes and no NO votes, and rejected as soon as it has three NO votes and no YES votes. Otherwise it stays open for the full voting period of 7 days, and is accepted at the end if it has at least as many YES votes as NO votes.

A _**destructive**_ edit always stays open for a minimum period, whatever the votes. With three YES votes and no NO votes, or the reverse, it closes after 3 days. Otherwise it stays open for the full 7 days, and is only accepted if it has more YES votes than NO votes: a tie rejects it.

[Updating an edit](#how-do-i-update-my-pending-edit) resets its votes and starts its voting period over. Moderators can also approve an edit, which applies it straight away, whatever its votes.

To check where an edit stands, hover over "Voting closes in…" in the top right corner of the edit card. It shows when voting closes, and whether the edit will pass or fail if no other votes are cast.

### What does the ABSTAIN vote do?

ABSTAIN doesn't count towards an edit's vote total. Use it when you can't check any of the information in an edit, or to take back a YES or NO vote you've changed your mind about.

It does count for the edit queue's "Voted" filter. The queue only shows edits you haven't voted on by default, so voting ABSTAIN hides an edit you don't intend to vote on. The "Abstain" option shows them all again, which some editors use to save edits for later.

Voting ABSTAIN also subscribes you to the edit: by default, you get a notification for every comment and update it receives. That's useful if you'd like to follow an edit before voting on it, but it can mean a lot of notifications if you only use ABSTAIN to hide edits.

### Why are guidelines written that way?

Each guideline is broken down into the following sections:

#### Guideline

{==

**A single sentence containing a brief explanation.**

==}

The short statements highlighted in blue represent the official guideline itself. Admins may reword a guideline to make it clearer, but changing what it means requires an [official approval process](LINKZ).

#### Explanation

These sections represent an overview of the most important information relating to the subject. They define terms, address important considerations, and describe the intent behind each guideline. We try to keep these summaries brief, saving many specifics for the following section, but some guidelines are more complex and require more explanation.

Explanations are all reviewed (and usually written) by StashDB admins, but changes do not require an official approval process. The language here may be modified at any time to improve clarity or reflect changes in the codebase, shared consensus, moderation practices, etc.

Any notable exceptions will be called out in an orange box at the bottom of this section. Typically these link to a different guideline that takes precedence in certain situations, like this:

!!! warning "Exceptions"

    - [This scenario]() follows a different set of rules, please see the linked guideline for more details

#### Guidance

These final sections provide more in-depth advice on how to interpret, apply, and enforce each guideline. They are often the longest section as well, serving as mini-guides that may include tips and tricks, descriptions of specific edge-cases, or walkthroughs of a suggested workflow.

Just like explanations, guides are all reviewed (and usually written) by StashDB admins, but changes do not require an official approval process.

Often examples will be listed in a gray box at the bottom of the section, like this:

!!! quote "Examples"

    :white_check_mark: **[Correct Example]()**
    :   - *Brief explanation of why it's correct*
        - *Correct examples usually link to a real-world example whenever possible*

    :x: **`Incorrect Example`**
    :   - *Brief explanation of why it's incorrect*
        - *Incorrect examples are usually unlinked variations of the good example above it*

### Which sources can I trust?

Information on StashDB should come from **primary sources** whenever possible: the studio's own website, the release itself (such as the 2257 notice in a video or the back of a DVD cover), and the performers' own verified accounts.

Secondary and tertiary sources, such as databases and other sites that collect their information from elsewhere, can fill gaps when no primary source is available. Any information taken from them needs extra scrutiny, in proportion to how trustworthy the source is. What matters most is who adds information to a source, and whether a person checks it before it goes in:

- **Databases curated by a small group of experienced contributors**, such as [IAFD](https://www.iafd.com/){:target="_blank"} and [Indexxx](https://www.indexxx.com/){:target="_blank"}, have a good reputation and are often used. [Data18](https://www.data18.com/){:target="_blank"} is also useful, but less reliable than these.
- **Sites that anyone can edit with little oversight**, such as FreeOnes and Babepedia, have far more contributors with lower standards for accuracy, and should be treated with suspicion.
- **Sites populated by automated scrapers** can cover a huge amount of content very quickly, but mistakes slip through because nobody reviews them. [ThePornDB](/guides/accessing-stash-boxes.md#theporndb) takes this approach, so its metadata is less reliable as a source for StashDB. If you're submitting metadata that you've sourced from ThePornDB we ask that you scrape it using a Community scraper first to ensure that the metadata matches our standards.
- **Sites that offer pirated content**, through magnet links or otherwise, are never acceptable as a source.

This is the reason StashDB works the way it does: every submission is reviewed and voted on by other editors before it is added to the database. Whatever your source, say where your information came from in the [edit comment](/edits/index.md#edit-comments), so that voters can check it.

### Can I link to piracy sites?

No. StashDB catalogues content that was published by its rightful owners, and does not point anyone towards pirated copies: links to piracy sites are not allowed anywhere on StashDB, including performer and studio profiles, scenes and edit comments.

This covers sites that host or link to pirated videos, such as tube sites with stolen uploads, file hosts, torrent trackers and sites offering magnet links. It also covers databases that offer downloads alongside their metadata, such as JAV Library and JAV Guru.

Piracy sites are not acceptable as a source either. If a piracy site is the only place you can find some metadata, find an official source before submitting it. Edits that link to piracy sites will be rejected, and repeat offenders will face [moderation action](/moderation/enforcement.md).

### Where can I find out how to handle a specific studio?

Some studios structure their metadata in ways that need extra explanation, such as where to find their studio codes or which of their sites to use. Contributors often write these up on our Discourse forum under the [#metadata-structure](https://discourse.stashapp.cc/tag/metadata-structure){:target="_blank"} tag. Check there before adding scenes from an unfamiliar studio, and consider writing one up yourself once you have worked out a tricky studio.

---

## Performers

### I found a profile containing scenes from multiple performers with the same name. What should I do?

Many performer entries are considered "ambiguous", with multiple performers sharing the same entry on StashDB. This happens most often to single names with no last name or initial, for example "Anna" or "Tony". Currently, the only way to handle these is to reassign the performer on every scene individually which can be tedious and time-consuming. This also often requires the creation of multiple performer entries that do not exist separately yet, which slows down the process even more.

There have been proposals to split these problem entries into multiple performers by studio/network to speed up the process with simple merges, but this method is not possible yet.

### How does StashDB decide the order of performer images? Is there a way to manually rearrange them?

Images are ranked by their [labels](/performers/images.md#performer-image-labels). StashDB's admins set a default order, which puts headshots first, and every user can set their own order in their StashDB account settings. That order is used everywhere you are signed in, including when Stash scrapes a performer with your API key, so the first image Stash imports is the one you prefer.

Images without a label for the type you prefer are ranked after those with one. Images that are otherwise equal are sorted by whether a moderator has reviewed their labels, then by their date, newest first, and finally by shape, with vertical images before horizontal ones.

---

## Scenes

### Duplicate Scenes

{: .important }
**Search using keywords, filters, and pHashes.**

Before submitting a scene to StashDB, always check for duplicates first. Duplicates will [likely be rejected or removed]({{ site.baseurl }}/docs/scenes/create/duplicate-scenes/). If you couldn't find a match through Stash's [Scene Tagger]({{ site.baseurl }}/docs/faq_getting-started/stashdb/using-stashdb/), the easiest way to check is to rely on [pHash]({{ site.baseurl }}/docs/faq_getting-started/stashdb/whats-a-phash/) detection when [submitting a draft]({{ site.baseurl }}/docs/faq_getting-started/stashdb/using-stashdb/) to StashDB. Your draft edit will have a warning sign (⚠) at the top if your pHash matches existing scenes in the database. These are not always duplicate scenes and may be due to someone [submitting incorrect fingerprints]({{ site.baseurl }}/docs/faq_getting-started/stashdb/backlog-spreadsheet/). Duplicates may also be found by searching for the title on StashDB or by filtering by studio on a performer's page. Also be aware that even if your scene isn't on StashDB yet, someone could have a pending edit to create the same scene. Best way to check for this is to click the favorite star (⭐) on the relevant studio or performer in your submission and [filter for favorites in pending scene creations](https://stashdb.org/edits?favorite=true&operation=create&status=pending&type=scene){:target="_blank"} on the Edits page.

### Check Performers

{: .important }
**Find missing performers and avoid ambiguous entries.**

When submitting a new scene, make sure that you are not [missing any performers]({{ site.baseurl }}/docs/scenes/edit/scene-performers/missing-performers/). If they are listed on the studio page, in the title, or in the description, you will be expected to include them in your submission. Also make sure that none of your included performers link to [ambiguous performer entries]({{ site.baseurl }}/docs/faq_getting-started/performers/ambiguous-performers/). These are most often single-name performers with nothing in their disambiguation field. Both of these may put your scene creation at risk of being rejected.

---

## Tags

### Read Tag Edit Histories

**The comments in a tag's edit history often explain why it is organized the way it is: read them before editing the tag.**

Open the "Edits" tab on a tag's page, under its list of aliases. The comments on past edits often explain, sometimes at great length, why a tag is named, described or organized the way it is. An idea you have for a tag may already have been considered there, along with the reasons it wasn't adopted.

### Check Tag Usage

**Look through a tag's scenes to see how it is actually used before changing its description or merging or deleting it.**

A tag's description should [match how it is used](#scraped-vs-manual-tags), and that can be different from what its name suggests. How consistently a tag is used, which studios its scenes come from and how many scenes it is on all affect what can be done with it.

### Scraped vs. Manual Tags

**Most tags on scenes were scraped from studios, so a tag's usage often follows the studios rather than its description.**

Most scenes are tagged by scraping the studio, and fixing tags by hand one scene at a time is far too slow to change how a tag is used across thousands of scenes. Studio tags are often inaccurate, as described in [Studio Tags](/scenes/details/tags.md#studio-tags), so a tag can be on scenes that don't match its description on StashDB. Curated tags rank above scraped ones, and editors are welcome to correct a scene's tags by hand, but a tag's overall usage changes slowly. Its [edit history](#read-tag-edit-histories) often explains any peculiarities.

### Sorted vs. Unsorted Tags

**Almost every tag on StashDB has a category and description: the few that don't are left over from the seed data and should be avoided.**

A tag with a [category](/tags/details/category.md#assigning-tag-categories) and description has been organized by other editors. A handful of tags from StashDB's original seed data still have neither: their meaning hasn't been settled, and they may still be merged or deleted. Avoid adding them to scenes by hand, but don't worry if they come in with scraped tags. The [Tag Categories page](https://stashdb.org/categories){:target="_blank"} lists every tag that has a category.

### Merging and Destroying Tags

**Merging or deleting a tag changes every scene it's on, so keep a tag whenever there's doubt.**

Merges and deletions are hard to undo, and are usually [discussed first](/tags/generic-actions/merge.md#merging-sorted-tags). The question to ask is: does this tag have a unique and helpful meaning? If it does, keep it. If it doesn't, merging it into a similar tag is preferred over [deleting it](/tags/generic-actions/destroy.md#destroying-tags). A merge should leave the target with a consistent meaning: if including a tag would muddy that meaning, leave it separate. The merge form adds the merged tags' names [as aliases](/tags/details/aliases.md#adding-tag-aliases) for you: remove any that aren't useful.

