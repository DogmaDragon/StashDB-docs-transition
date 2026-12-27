---
title: Merging Tags
hide:
---

# Merging Tags

Guidelines unique to merging two or more tags together are listed below, roughly sorted by importance. Individual guidelines are also listed in the right-hand sidebar for quick navigation.

For tag guidelines covering different subjects, please see the sidebar to the left.

Guidelines follow a particular format, separating information into a few different sections and sometimes callout boxes. For more details, please see [this section](/faq/index.md#why-are-guidelines-written-that-way) of the FAQ.

---

## Tag Merge Targets

#### Guideline

{==

**Click "Merge" on the page of the tag you want to keep, then select any tags that should be removed and merged.**

==}

#### Explanation

If you click the big blue "Merge" button at the top of a tag's details page, that tag becomes the target of your merge request. In other words, any additional tags selected in the edit request form will be absorbed into that initial tag. Always merge into the tag you intend to keep.

#### Guidance

Often it will be the only "sorted" tag in your merge with a category and/or definition assigned to it. If you are merging previously "unsorted" tags, your preferred merge target is usually the most frequently used variation (meaning, it has the most scenes attached). Also please note roughly how many scene entries a tag has in your [edit comment](/edits/index.md#edit-comments) before merging. There is no easy way to find these numbers after a merge and they are often taken in consideration when choosing [primary names](/tags/details/name.md#changing-a-tags-primary-name). If you would prefer to change the primary name of the tag as well, it is best to save that for a separate edit after the merge is approved.

!!! note "Needs review"

    This guideline is waiting on a possible rewrite. Open points:

    - Since v0.10.0 the merge form fills in the target's aliases with the names and aliases of the tags being merged into it, and fills in a missing description or category from them, flagging any that differ. The guidance above doesn't mention this yet
    - Renaming the target to the name of a tag being merged into it makes the merge fail: the target is renamed before the merged tags are deleted, and two active tags can't share a name. A separate rename edit afterwards, as advised above, avoids this
    - Not yet confirmed: merged tags keep their aliases after the merge, and an alias can only belong to one tag, so carrying them over to the target may also make the merge fail

## Merging Sorted Tags

#### Guideline

{==

**"Sorted" tags (already has category/description) shouldn't be considered eligible to be deleted or merged. Ask on Discord first if you think you've found an exception.**

==}

#### Explanation

If a tag has already been assigned a description, then it has already been organized by another editor. These can be considered ["sorted" tags](/faq/index.md#sorted-vs-unsorted-tags). It could be used as a merge target, but shouldn't be considered eligible to be deleted or merged into something else at this time.

#### Guidance

If you feel you've found an exception to this, please ask in the **#ministry-of-truth** channel on [Discord](/guides/joining-discourse-and-discord.md) first.

!!! note "Needs review"

    This guideline is waiting on a possible rewrite. Open points:

    - Most tags are now sorted, so "shouldn't be considered eligible … at this time" may be out of date. Merging a sorted tag isn't forbidden, but reviewers expect a much stronger case for it
    - Discussion is encouraged but not required. The Ministry of Truth also has a [category on Discourse](https://discourse.stashapp.cc/c/stashdb/ministry-of-truth/){:target="_blank"}
    - Merges are destructive edits in stash-box: they stay open for a minimum voting period, and need more YES than NO votes to pass
