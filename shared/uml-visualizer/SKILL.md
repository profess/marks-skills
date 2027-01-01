---
name: uml-visualizer
description: Draw a UML-style diagram of the low-level design of any code change - the classes, structs, functions, tables or components it adds, alters or removes, their new fields, and how they connect. Works for a plan that isn't built yet, uncommitted work, a commit, a branch or a pull request, in any language. Use when the user asks to see or visualize a change, wants a UML, class or type diagram, or asks which classes or types were added. Do not use for charts of numbers, or for a full written walkthrough or review of a change.
---

# UML Visualizer

Show what a change does to the design, so that the reader gets it at a glance. You describe
the change in a small JSON file; `scripts/render.py` checks it and draws the page. Don't write
the HTML yourself.

## 1. Find the facts

Settle which change is meant: the one the user names, else the one this conversation is about,
else the uncommitted work, else the branch against its base.

- **Built:** read the diff (`git diff <base>`, `git show <commit>`) and untracked files
  (`git status --short`), then the definitions of the types in the final code. Take names,
  fields and links from the code, not from memory or from a plan.
- **Not built:** read the plan. Set `"status": "planned"`, so nobody thinks that the code exists.
- **Partly built:** set `"status": "partial"`, draw what the code has, and say in `source` what is
  missing. Put planned parts in a section of their own whose title says so.

Mark each box by comparing before and after: `new`, `changed`, `removed` or `same`.
A renamed type is `changed`, with its old name in `kind` ("struct, was BulkCut").

## 2. Choose what to show

- Split the change into 1 to 5 sections, one idea each, in the order that makes them easiest to
  understand: usually data first, then what changes it, then who calls that, then what is shown.
- At most 9 boxes and 3 columns per section. Leave out tests, generated files, small helpers and
  formatting. If you leave out something that matters, say so in your reply.
- A box is anything with a name and a job: class, struct, interface, function, operation, table,
  endpoint, UI component. Put unchanged (`same`) boxes in only where a changed one connects to them.
- List new and removed members, and only the old ones that help to recognise the type. Group
  similar fields on one line ("outline, shadow, box").
- Draw a link only if the code or plan has it. Labels say what happens: "calls", "returns", "many".

## 3. Write the JSON

Copy the shape of [references/example.json](references/example.json). Save your file in a temporary
folder, not in the repository.

| Key | Meaning |
|---|---|
| `title` | Name of the page |
| `status` | `built`, `partial` or `planned` |
| `source` | What it was drawn from: "commit b517321", "uncommitted changes", a plan's name |
| `sections[]` | `title`, `note` (one line, such as the folder), `boxes`, `links` |
| `boxes[]` | `id` (unique in the section), `name`, `kind`, `change`, `col` (1 to 3), `row` (from 1), `members` |
| `members[]` | Text. Start with `+ ` new, `- ` removed, `~ ` changed, or no mark for unchanged |
| `links[]` | `from`, `to`, `type`, `label` (optional) |

| Link `type` | Meaning | Drawn as |
|---|---|---|
| `owns` | `from` holds `to` as a part | solid line, diamond at `from` |
| `uses` | `from` calls, takes, returns or passes on `to` | dashed arrow |
| `extends` | `from` inherits from `to` | solid line, hollow triangle at `to` |
| `implements` | `from` implements the interface `to` | dashed line, hollow triangle at `to` |

Placing: put linked boxes next to each other, in the same row or in neighbouring rows. Data
flows left to right or top to bottom. Put a parent type above its children. The script refuses links
that would run through a box and says which; move a box and run it again.

## 4. Draw it

`<skill>` is the folder of this file.

```
python3 <skill>/scripts/render.py change.json -o change.html           # a page of its own
python3 <skill>/scripts/render.py change.json -o change.html --embed   # for html_render
```

- **If the tools `html_preview` and `html_render` exist** (T3 Code): use `--embed`. Preview the file
  by its path, look at the picture, fix what is wrong, then render it with the height
  (`contentHeight`) that the preview gave.
- **Otherwise:** make the page without `--embed`. Look at it once if you can take a screenshot of a
  local file. Then give the user its absolute path, and on their own computer open it
  (`open` on a Mac, `xdg-open` on Linux).

Look for: words cut off, labels on top of each other, lines that are hard to follow. Fix them by moving
boxes or by splitting a section, not by editing the HTML. If you couldn't look at it, say so.

Don't publish the page or send it to an outside service unless the user asks.

## 5. Reply

Don't repeat the diagram in words. Say in a few lines what it can't show: whether the change is built,
the one or two design choices that matter most, and where to start reading. Follow any reply style that
the user has set.
