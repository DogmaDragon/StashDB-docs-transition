---
title: Creating Scenes
hide:
---

# Creating Scenes

Guidelines unique to the creation of a new scene are listed below, roughly sorted by importance. Individual guidelines are also listed in the right-hand sidebar for quick navigation.

For scene guidelines covering different subjects, please see the sidebar to the left.

Guidelines follow a particular format, separating information into a few different sections and sometimes callout boxes. For more details, please see [this section](/faq/index.md#why-are-guidelines-written-that-way) of the FAQ.

---

## Eligible Scenes

#### Guideline

{==

**Scenes must be sourced from the studio's own website using a community scraper, and any exception must be explained in the edit comment.**

==}

#### Explanation

Every scene on StashDB needs a first-party source: the studio's own website, or for amateur creators the [clip platforms](#clip-platform-scenes) they publish on. Third party retailers ([Adult Empire](https://www.adultdvdempire.com/){:target="_blank"}, [Hot Movies](https://www.hotmovies.com/){:target="_blank"}, etc.), databases ([IAFD](https://www.iafd.com/){:target="_blank"}, [Data18](https://www.data18.com/){:target="_blank"}, etc.) and physical releases (DVD, VHS, etc.) are not accepted as a scene's source, because it is too hard to verify which release a file belongs to. This is also why [full movies](#full-movie-entries) and [scenes split from movies](#split-movie-scenes) are only allowed in limited circumstances.

Scenes should be scraped from that source with a scraper from the [community scrapers](https://github.com/stashapp/CommunityScrapers){:target="_blank"} repository, so that every entry is filled in the same way.

!!! warning "Exceptions"

    - [JAV scenes](#jav-scenes) may be sourced from r18.dev when the studio's website does not have the release, please see the linked guideline for more details

#### Guidance

Use the page the scene was first released on. Some studios also publish trailers, teasers or copies of a scene on other pages of their site, and these are not separate scenes, see [Remasters, Redistributions, and Re-Releases](#remasters-redistributions-and-re-releases).

If you could not use a community scraper, or had to fill in any information from somewhere other than the studio's website, say so in the [edit comment](/edits/index.md#edit-comments) of your Create Scene edit, along with where the information came from.

If a scene is no longer available from the studio's website, or the website no longer exists, it can still be added. An archived copy of the scene's page (from the [Wayback Machine](https://web.archive.org/){:target="_blank"}, for example) is almost always the best source, and may be used as the studio link. An archive of any other page (home page, tour page, performer profile, list of scenes, etc.) should only be mentioned in the edit comment. If no archived page can be found, information may be taken from third party databases instead. Remember to add the [Missing or Removed](https://stashdb.org/tags/22384646-7809-48e9-b96b-bc00b855a20d){:target="_blank"} tag to scenes that are no longer available.

## Duplicate Scenes

#### Guideline

{==

**No exact duplicates, prefer to keep entries with more fingerprints.**

==}

#### Explanation

Two entries are duplicates when they represent the same release of a scene. They usually have the same studio, release date, studio link and duration, but not always: a studio can publish one release on several pages, such as a trailer or teaser page, a version in another language, or a copy on its tube site, and entries made from those pages are still duplicates of each other. Duplicates should always be rejected or removed.

Scenes that look alike are often not duplicates at all: [remasters, redistributions and re-releases](#remasters-redistributions-and-re-releases) are separate scenes on StashDB, and mistaking them for duplicates is the most common reason a deletion is rejected.

#### Guidance

When removing a duplicate, keep the entry with the most unique fingerprints and fingerprint submissions.

Accidental duplicates usually happen when a studio offers the same scene in several resolutions or languages with different intros or outros. The files then have different durations and their pHashes do not match, so someone creates a second entry instead of matching the first. To fix this, submit a deletion for the entry with fewer fingerprints and link the entry you are keeping in the edit comment.

To avoid creating one, check whether the scene already exists before submitting it: search StashDB for its title, and filter the performers' scenes by the studio or its network. When you create a scene, the form warns you about existing scenes and pending edits with the same title and studio, or with the same fingerprints as your [draft](/guides/submitting-drafts.md).

A fingerprint match isn't always a duplicate. Someone may have [submitted the wrong fingerprints](/faq/index.md#where-do-i-report-mis-matched-fingerprints) to a scene, and [pHashes](/faq/index.md#whats-a-phash) of very short or very static videos can match videos that only look alike, so compare the scenes before you decide.

The warning only catches pending edits with the same title and studio. To find other pending scenes from the same studio or performer, mark them as favorites with the star on their page, then [filter the edit queue for favorites](https://stashdb.org/edits?favorite=true&operation=create&status=pending&type=scene){:target="_blank"}.

## Remasters, Redistributions, and Re-Releases

#### Guideline

{==

**Distinct remasters/redistributions/re-releases are allowed with unique studio links.**

==}

#### Explanation

- A **remaster** is a higher quality release of an old scene by the same studio or network.
- A **redistribution** is a release of a scene by a different network.
- A **re-release** is a release of a scene again by the same network.

Each of these is allowed as its own scene when the scene is actually released again, with its own page on a studio website. Extra pages for the same release are not re-releases: trailer and teaser pages, versions in other languages, and copies on the studio's own tube site all belong to the original release, and should be added as links to that scene rather than as new entries. Neither is a studio changing the release date shown on an existing page to make an old scene look new. For an example of a studio that does all of this, see the [write-up for Cum Louder](https://discourse.stashapp.cc/t/cum-louder/2599){:target="_blank"}.

#### Guidance

Fill in every field from that particular release, not from other releases: title, details, cover image, scene aliases and the [release date](/scenes/details/date.md#preferred-scene-dates). The one exception is the [production date](/scenes/details/production-date.md#preferred-production-dates), which is shared by every release of the same footage.

Also add the [Remaster](https://stashdb.org/tags/faf494d6-9092-4dd5-86d7-0978c596b547){:target="_blank"}, [Redistribution](https://stashdb.org/tags/1a3906db-b644-41e3-9fe3-d0a26abb0930){:target="_blank"} or [Re-release](https://stashdb.org/tags/8ffe05b5-9a21-4dba-a94c-c1e441790ece){:target="_blank"} tag as appropriate.

## Cross-Posted Amateur Scenes

#### Guideline

{==

**Amateur scenes posted to several clip platforms only need one entry, combining the best information from each.**

==}

#### Explanation

Amateur scenes are organized by creator, not by platform: each creator is their own [studio](/studios/generic-actions/create.md#amateur-studios). The same scene posted to ManyVids, Clips4Sale and IWantClips is therefore a single scene on StashDB, with a link to each platform.

#### Guidance

Scrape the scene from every platform it was posted to. Use the earliest release date and the highest resolution cover image from any of them.

For the title, always pick one platform's title rather than combining several. If the titles differ, use the earliest one. Some platforms force creators to censor or change their titles, for example replacing "mommy" with "stepmommy": if another platform (or the video itself) shows the original wording, use that title instead. Take the description from the same page as the title.

Leave out clutter that describes the file rather than the scene, such as "4K", "HD" or "1080p": the scene is the same whatever resolution a user's copy is.

## Clip Platform Scenes

#### Guideline

{==

**Must be original scenes made and uploaded by verified creators.**

==}

#### Explanation

This applies to every clip platform that StashDB accepts as an [amateur studio](/studios/generic-actions/create.md#amateur-studios), such as PornHub, ManyVids and Clips4Sale. These platforms verify the age of every creator before they can upload, so StashDB can rely on everyone in the scene being an adult.

Tube sites that let anyone upload without verification are never catalogued: they have no quality control, and their uploads can include stolen or illegal content.

Scenes must be original content uploaded by the creators themselves. Not allowed:

- scenes uploaded by a third party
- trailers and cut-down versions of scenes from professional studios
- fan-made content like compilations or PMVs

#### Guidance

Use the [creator's studio](/studios/generic-actions/create.md#amateur-studios) as the scene's studio, never the platform alone: a scene with just "PornHub" or "ManyVids" as its studio is not allowed.

## Full Movie Entries

#### Guideline

{==

**Full movies are only allowed when the studio's own website offers the whole movie as a single download.**

==}

#### Explanation

A scene entry can represent a full movie, but only when the studio itself sells or offers the full movie as one digital download. This is rare today: most studios release individual web scenes instead. As with any scene, a movie that is only available from third party retailers or databases is [not eligible](#eligible-scenes).

JAV releases are the main exception in practice, since they are almost always released as full movies rather than split scenes. Please see [JAV Scenes](#jav-scenes) for where to source them from.

## JAV Scenes

#### Guideline

{==

**JAV scenes should link to the studio's own page where possible, with r18.dev as the fallback, and never to tertiary databases.**

==}

#### Explanation

JAV is an exception to several other guidelines on StashDB:

- [Eligible Scenes](#eligible-scenes): r18.dev may be used when the studio's website does not have the release
- [Full Movie Entries](#full-movie-entries): JAV is almost always released as full movies, and these are allowed
- [JAV Titles](/scenes/details/title.md#jav-titles): the release's code is used as the title
- [JAV Descriptions](/scenes/details/details.md#jav-descriptions): the translated title is used as the description
- [JAV Studio Codes](/scenes/details/studio-code.md#jav-studio-codes): the same code is used as the studio code
- [JAV Names](/performers/personal-information/name.md#jav-names): performer names follow their own rules for order and spelling

As with any other scene the studio's own page for the release is the preferred source for all metadata. Many JAV releases are only sold through FANZA, however, which is geoblocked outside Japan. StashDB's contributors are spread around the world and most of its reviewers speak English, so they need a source they can open and read for themselves. [r18.dev](https://r18.dev/){:target="_blank"} mirrors FANZA's metadata in English and is available everywhere, so it is accepted as a fallback when there is no studio page.

Tertiary databases like JAV Library and JAV Guru are not valid sources for StashDB, and links to them are forbidden in submissions. Besides copying their metadata from elsewhere, these sites often offer magnet links or other ways to pirate the videos they list.

#### Guidance

If there is no community scraper for the studio's website, use the R18.dev scraper from the [community scrapers](https://github.com/stashapp/CommunityScrapers){:target="_blank"} repository. Community scrapers also exist for JAV Library and JAV Guru, but those are for Stash users' own libraries: their results should not be submitted to StashDB.

If you used any source other than the studio's website or r18.dev, say so in the [edit comment](/edits/index.md#edit-comments) of your Create Scene edit. Scenes whose only source is a tertiary database will be rejected.

StashDB's JAV metadata is in English. If you want the original Japanese metadata for your own JAV collection, we encourage you to use [JAVStash](https://docs.stashapp.cc/metadata-sources/stash-box-instances/#javstash){:target="_blank"}, a separate stash-box focused on JAV and its original metadata in Japanese.

## Split Movie Scenes

#### Guideline

{==

**Scenes split from movies are only allowed when offered by the studio's own website, not third party storefronts.**

==}

#### Explanation

Like any other scene, a scene split from a movie must come from the studio's own website, and every field (release date, title, description, scene aliases, etc.) should match that release. A scene that was never released digitally by its studio is not eligible: rips of DVDs, VHS tapes and other physical releases can't be reliably verified, and neither can scenes split by third party retailers.

#### Guidance

Scenes that have since disappeared from the studio's website can still be added from an archived copy, see [Eligible Scenes](#eligible-scenes). Third party storefronts are never acceptable as a studio link, but may be mentioned in the edit comment if they were used as a supplemental source.
