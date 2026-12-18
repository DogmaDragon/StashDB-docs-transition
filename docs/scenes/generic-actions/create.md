---
title: Creating Scenes
hide:
---

# Creating Scenes

Guidelines unique to the creation of a new scene are listed below, roughly sorted by importance. Individual guidelines are also listed in the right-hand sidebar for quick navigation.

For scene guidelines covering different subjects, please see the sidebar to the left.

Guidelines follow a particular format, separating information into a few different sections and sometimes callout boxes. For more details, please see [this section](/faq/index.md#why-are-guidelines-written-that-way) of the FAQ.

Some guidelines will have an "unconfirmed" label inside a green callout box. While the language has not been officially approved yet, editors are still expected to follow and enforce these unconfirmed guidelines. Please see [this section](/faq/index.md#what-are-unconfirmed-guidelines) of the FAQ for more information.

---

## Eligible Scenes

#### Guideline

{==

**Scenes must be sourced from the studio's own website using a community scraper, and any exception must be explained in the edit comment.**

==}

!!! tip ""

    Unconfirmed guideline, subject to change pending formal approval.

#### Explanation

Every scene on StashDB needs a first-party source: the studio's own website, or for amateur creators the [clip platforms](#clip-platform-scenes) they publish on. Third party retailers ([Adult Empire](https://www.adultdvdempire.com/){:target="_blank"}, [Hot Movies](https://www.hotmovies.com/){:target="_blank"}, etc.), databases ([IAFD](https://www.iafd.com/){:target="_blank"}, [Data18](https://www.data18.com/){:target="_blank"}, etc.) and physical releases (DVD, VHS, etc.) are not accepted as a scene's source, because it is too hard to verify which release a file belongs to. This is also why [full movies](#full-movie-entries) and [scenes split from movies](#split-movie-scenes) are only allowed in limited circumstances.

Scenes should be scraped from that source with a scraper from the [community scrapers](https://github.com/stashapp/CommunityScrapers){:target="_blank"} repository, so that every entry is filled in the same way.

#### Guidance

If you could not use a community scraper, or had to fill in any information from somewhere other than the studio's website, say so in the [edit comment](/edits/index.md#edit-comments) of your Create Scene edit, along with where the information came from.

If a scene is no longer available from the studio's website, or the website no longer exists, it can still be added. An archived copy of the scene's page (from the [Wayback Machine](https://web.archive.org/){:target="_blank"}, for example) is almost always the best source, and may be used as the studio link. An archive of any other page (home page, tour page, performer profile, list of scenes, etc.) should only be mentioned in the edit comment. If no archived page can be found, information may be taken from third party databases instead. Remember to add the `Missing or Removed` tag to scenes that are no longer available.

## Duplicate Scenes

#### Guideline

{==

**No exact duplicates, prefer to keep entries with more fingerprints.**

==}

!!! tip ""

    Unconfirmed guideline, subject to change pending formal approval.

#### Explanation

Two scenes are exact duplicates when they have the same studio, the same release date, the same studio link and the same duration. Exact duplicates should always be rejected or removed.

Scenes that look alike are often not duplicates at all: [remasters, redistributions and re-releases](#remasters-redistributions-and-re-releases) are separate scenes on StashDB, and mistaking them for duplicates is the most common reason a deletion is rejected.

#### Guidance

When removing a duplicate, keep the entry with the most unique fingerprints and fingerprint submissions.

Accidental duplicates usually happen when a studio offers the same scene in several resolutions with different intros or outros. The files then have different durations and their pHashes do not match, so someone creates a second entry instead of matching the first. To fix this, submit a deletion for the entry with fewer fingerprints and link the entry you are keeping in the edit comment.

## Remasters, Redistributions, and Re-Releases

#### Guideline

{==

**Distinct remasters/redistributions/re-releases are allowed with unique studio links.**

==}

#### Explanation

- A **remaster** is a higher quality release of an old scene by the same studio or network.
- A **redistribution** is a release of a scene by a different network.
- A **re-release** is a release of a scene again by the same network.

Each of these is allowed as its own scene when it has its own page on a studio website. If a studio only changes the release date shown on an existing page to make an old scene look new, that is not a re-release and does not get a separate entry.

#### Guidance

Fill in every field from that particular release, not from other releases: title, details, cover image, scene aliases and the [release date](/scenes/details/date.md#preferred-scene-dates). The one exception is the [production date](/scenes/details/production-date.md#preferred-production-dates), which is shared by every release of the same footage.

Also add the [Remaster](https://stashdb.org/tags/faf494d6-9092-4dd5-86d7-0978c596b547){:target="_blank"}, [Redistribution](https://stashdb.org/tags/1a3906db-b644-41e3-9fe3-d0a26abb0930){:target="_blank"} or [Re-release](https://stashdb.org/tags/8ffe05b5-9a21-4dba-a94c-c1e441790ece){:target="_blank"} tag as appropriate.

## Cross-Posted Amateur Scenes

#### Guideline

{==

**Amateur scenes posted to several clip platforms only need one entry, combining the best information from each.**

==}

!!! tip ""

    Unconfirmed guideline, subject to change pending formal approval.

#### Explanation

Amateur scenes are organized by creator, not by platform: each creator is their own [studio](/studios/generic-actions/create.md#amateur-studios). The same scene posted to ManyVids, Clips4Sale and IWantClips is therefore a single scene on StashDB, with a link to each platform.

#### Guidance

Scrape the scene from every platform it was posted to and combine the results: use the earliest release date, the highest resolution cover image, and the most complete title and description.

## Clip Platform Scenes

#### Guideline

{==

**Must be original scenes made and uploaded by verified creators.**

==}

!!! tip ""

    Unconfirmed guideline, subject to change pending formal approval.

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

!!! tip ""

    Unconfirmed guideline, subject to change pending formal approval.

#### Explanation

A scene entry can represent a full movie, but only when the studio itself sells or offers the full movie as one digital download. This is rare today: most studios release individual web scenes instead. As with any scene, a movie that is only available from third party retailers or databases is [not eligible](#eligible-scenes).

JAV releases are the main exception in practice, since they are almost always released as full movies rather than split scenes.

## Split Movie Scenes

#### Guideline

{==

**Scenes split from movies are only allowed when offered by the studio's own website, not third party storefronts.**

==}

!!! tip ""

    Unconfirmed guideline, subject to change pending formal approval.

#### Explanation

Like any other scene, a scene split from a movie must come from the studio's own website, and every field (release date, title, description, scene aliases, etc.) should match that release. A scene that was never released digitally by its studio is not eligible: rips of DVDs, VHS tapes and other physical releases can't be reliably verified, and neither can scenes split by third party retailers.

#### Guidance

Scenes that have since disappeared from the studio's website can still be added from an archived copy, see [Eligible Scenes](#eligible-scenes). Third party storefronts are never acceptable as a studio link, but may be mentioned in the edit comment if they were used as a supplemental source.
