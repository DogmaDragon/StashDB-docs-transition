---
title: Scene Studio Code
hide:
---

# Scene Studio Code

Guidelines relating to a scene's studio code are listed below, roughly sorted by importance. Individual guidelines are also listed in the right-hand sidebar for quick navigation.

For scene guidelines covering different subjects, please see the sidebar to the left.

Guidelines follow a particular format, separating information into a few different sections and sometimes callout boxes. For more details, please see [this section](/faq/index.md#why-are-guidelines-written-that-way) of the FAQ.

---

## Preferred Studio Codes

#### Guideline

{==

**Only codes assigned by the studio itself, left empty when the studio has none.**

==}

#### Explanation

The studio code is optional, and for most studios it should be left empty for every scene: unlike JAV, western studios rarely have publicly available codes, and there is no common format for the ones that do. A studio code is a code the studio itself assigned to the scene, often made of the studio's initials followed by a number that goes up with each release.

Two kinds of value are often mistaken for studio codes:

- **URL slugs**, such as `study-night-with-step-sis`. These only repeat the scene's title and URL, which StashDB already has. Some other databases, including ThePornDB, fill in a slug as the studio code because their systems need an ID for every scene, but StashDB does not.
- **Numeric IDs assigned by a platform**, such as the numbers in the URLs of Clips4Sale or ManyVids scenes, or IDs from the system a studio's website runs on. These were assigned by the platform, not by the studio.

!!! warning "Exceptions"

    - [JAV studio codes](#jav-studio-codes) follow a uniform format and are used for every JAV scene, please see the linked guideline for more details

#### Guidance

Studio codes are unique to a studio or network so there can be no general rule for what to consider a studio code. Before adding one, look at the most recently submitted scenes for the same studio to see whether it has codes and what they look like. There may also be a write-up for the studio on our Discourse forum, see [Where can I find out how to handle a specific studio?](/faq/index.md#where-can-i-find-out-how-to-handle-a-specific-studio). Some codes cannot be scraped at all, because they only appear in the video itself, for example on the intro card.

A discrete identifier taken from the scene's URL could be a valid studio code, but most often it is not. It is only a studio code when the studio itself assigned it, such as an internal ID the studio also uses elsewhere, which can look like a year or a random number. When in doubt, leave the field empty.

!!! quote "Examples"

    :white_check_mark: **`AP15822`**
    :   - *Ass Parade, from the BangBros network: the studio's initials followed by BangBros' internal ID*
        - *Only shown on the intro card in the video, so the scraper cannot get it*

    :white_check_mark: **`2026`**
    :   - *Teens Love Anal, from the TeamSkeet network: looks like a year, but is the internal ID used by TeamSkeet's own API*

    :white_check_mark: **`TF #689`**
    :   - *TeenFidelity, from the Kelly Madison Media network: the studio's initials followed by a number that goes up with each release*

    :x: **`364180381`**
    :   - *A numeric ID from the system or platform the studio distributes through, not assigned by the studio*

    :x: **`study-night-with-step-sis`**
    :   - *Just the scene's title as it appears in the URL*

## JAV Studio Codes

#### Guideline

{==

**JAV scenes use the release's code as their studio code, the same code used as their title.**

==}

#### Explanation

Every JAV release has a code made of a label prefix and a number, such as `ABC-123`. It is used both as the scene's [title](title.md#jav-titles) and as its studio code, so that the code can be searched for and matched like any other studio code.
