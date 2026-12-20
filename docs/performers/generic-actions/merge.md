---
title: Merging Performers
hide:
---

# Merging Performers

Guidelines unique to merging two or more performers together are listed below, roughly sorted by importance. Individual guidelines are also listed in the right-hand sidebar for quick navigation.

For performer guidelines covering different subjects, please see the sidebar to the left.

Guidelines follow a particular format, separating information into a few different sections and sometimes callout boxes. For more details, please see [this section](/faq/index.md#why-are-guidelines-written-that-way) of the FAQ.

---

## Merge Candidates

#### Guideline

{==

**Only merge entries that represent the same single performer.**

==}

#### Explanation

A merge moves every scene of the merged entries to the merge target, and is not easily reversed. Make sure every entry you are merging is the same person, and that each one represents only that person.

Never merge [ambiguous performers](/faq/index.md#i-found-a-profile-containing-scenes-from-multiple-performers-with-the-same-name-what-should-i-do): entries containing scenes from several people who share a name. These are usually single-name performers without a disambiguation, many of them from the data StashDB was originally seeded with. Merging one into a performer's profile would move everyone else's scenes along with it. Instead, reassign the performer's scenes to their own profile one by one, see [Ambiguous Performers](/scenes/details/performers.md#ambiguous-performers).

!!! warning "Exceptions"

    - [Mid-Career Transitions](/performers/personal-information/gender.md#mid-career-transitions): a performer who has fully transitioned during their career, like [Lance Hart](https://stashdb.org/performers/dced84c8-4728-46f5-be3d-88ecd4b62da0){:target="_blank"} who later performed as [Lucy Hart](https://stashdb.org/performers/5e2b0539-e43a-472d-a7ff-f5fd298ed7b4){:target="_blank"}, deliberately has separate profiles that should not be merged, please see the linked guideline for more details


## Merge Targets

#### Guideline

{==

**Merge into the entry that already has the preferred name, if there is one.**

==}

#### Explanation

To merge, click the blue "Merge" button on the performer entry you want to keep: this is the merge target. The next page lets you choose one or more performers to merge into it.

No two performers on StashDB can share the same name and disambiguation, and a merge edit renames the merge target before it removes the entries merged into it. Renaming the target to the name of one of those entries therefore makes the whole merge fail. Pick the entry that already has the performer's [preferred name](/performers/personal-information/name.md#preferred-names) as the target instead, even if another entry has more information.

#### Guidance

The merge form starts out with the information of every entry combined: aliases, links, images, tattoos and piercings from all of them, with each merged performer's name added as an alias, and empty fields on the target filled in from the other entries. Fields where the entries disagree, such as two different birthdates, are listed under "Conflicting fields": choose the correct value for each. Also remove anything from the combined lists that does not belong to the performer, as everything left in the form is kept.

If none of the entries has the preferred name, you can rename the merge target in the merge edit, as long as no other performer already has that name and disambiguation.


## Update Performance Aliases

#### Guideline

{==

**Leave the performance alias box checked, unless a merged performer's name was never credited by a studio.**

==}

#### Explanation

A performance alias (or scene alias) is the name a performer was [credited with on a particular scene](/scenes/details/performers.md#preferred-scene-aliases).

The merge form has a checkbox labelled "Update scene performance aliases on merged performers to old performer name". When it is checked, every scene of a merged performer that has no performance alias gets that performer's name as one. This keeps the name the studio credited, which would otherwise be lost once the scenes move to the merge target.

Merging performers with the same name as the merge target never adds a redundant alias like "Jane Doe (credited as Jane Doe)": performance aliases identical to the target's name are removed again, and the box starts out unchecked when every merged performer has the target's name.

#### Guidance

Uncheck the box when a merged performer's name was never credited on their scenes, such as a duplicate created with a typo in the name. Otherwise that name becomes the performance alias on all of its scenes.

If only some of the performers you are merging have such a name, split the merge into two submissions: one for those performers with the box unchecked, and one for the rest with the box checked.
