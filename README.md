# Personalized Wimmelbook

A [Codex skill](https://developers.openai.com/codex/skills/) for turning family photos into a personalized seek-and-find picture book and finding a printer that delivers to your city.

A *Wimmelbook* is a picture book full of little stories to discover. The reader finds the child once on each illustrated page, then looks for the smaller stories.

The skill works in stages. You can use just the printer comparison, review two sample illustrations, revise one scene or finish a complete book. The instructions are in English. Ask for the book and conversation in your preferred language.

## Sample pages

Meet Milo, a fictional child. Can you spot the crescent moon on his hat in both scenes?

| At the tide pool | In the apple orchard |
| :---: | :---: |
| [![Milo crouches on a rock and points at an orange crab as seals bask in the distance.](tide-pool.jpg)](tide-pool.jpg) | [![Milo ducks under an apple branch as a red squirrel drops a hazelnut above him.](apple-orchard.jpg)](apple-orchard.jpg) |
| Where is the octopus hiding? | Who is peeking over the apple basket? |

The first illustration was generated from text. It was the only visual reference for the second. No family photos were used.

## Install

The repository root is the skill folder. Choose **one** installation method.

### Ask Codex

Paste this into Codex with the built-in skill installer available.

```text
Use $skill-installer to install the skill from the root of
https://github.com/lilyok/personalized-wimmelbook-skill
using --path . --name personalized-wimmelbook.
```

### Or use Git

For a user-level installation on macOS or Linux, run the following commands.

```sh
mkdir -p "$HOME/.agents/skills"
git clone https://github.com/lilyok/personalized-wimmelbook-skill.git "$HOME/.agents/skills/personalized-wimmelbook"
```

On Windows, use PowerShell.

```powershell
New-Item -ItemType Directory -Force -Path "$HOME/.agents/skills"
git clone https://github.com/lilyok/personalized-wimmelbook-skill.git "$HOME/.agents/skills/personalized-wimmelbook"
```

Open a new Codex conversation in a **separate private folder**. Type `$personalized-wimmelbook` to select the skill. If it does not appear, restart Codex and check that the installed folder directly contains `SKILL.md`. For a Git installation, update with `git -C "$HOME/.agents/skills/personalized-wimmelbook" pull --ff-only`.

## Try it

Start with a printer search. This step needs web access and no personal images.

> Use $personalized-wimmelbook to compare services that can deliver one custom hardcover photo book to Bristol, UK. Compare portrait formats near A4, about 20 illustrated pages and a layflat option. Show real product photos, total delivered cost, production time and arrival dates. Flag any discount you cannot verify. Stop after the comparison.

Once you choose a format, supply a private folder of photos you have permission to use. A few expressive faces at different angles, a full-body view and a group photo make good starting material.

> Use $personalized-wimmelbook with my photos in ./references. Plan a wildlife adventure in Spanish. Put the child exactly once on each story page. Give me a one-sentence idea for each page, then wait. After I approve the plan, make two sample pages in natural watercolor. Keep all files local until I authorize an upload.

For a targeted revision, give the page number and the details to preserve.

> Use $personalized-wimmelbook to revise page 7 only. Keep the approved face and palette. Turn the hips and feet into the direction of the run, and put the squirrel on the branch the child is looking at. Show me the revised page before rebuilding any PDF.

To finish the book, specify what may leave the workspace.

> Use $personalized-wimmelbook to add an opening dedication and a closing collage with the original family photographs. Show me the two spreads. After approval, make a full-resolution reader PDF and a smaller PDF with facing pages. Do not upload or order anything.

For a vendor check, name the printer and approved files explicitly.

> Use $personalized-wimmelbook to upload the approved exports to the printer I selected. Reopen the saved preview, check every crop and confirm a single copy in the cart. Recheck my discount and shipping. Stop before placing the order or paying.

## What you need

| Task | Capability |
| --- | --- |
| Scene plan and review | Codex and the project brief |
| Current prices and delivery | Web access to regional printer sites |
| Illustrated pages | An available image tool that can use authorized reference photos |
| Layout and PDFs | Local layout and PDF tools suited to the chosen printer |
| Upload or cart verification | Browser access and your sign-in if required |

The skill bundles instructions and an optional local file checker. It provides no hosted service, photo collection, image model or vendor account. A print preview cannot guarantee physical trim or color. Keep originals, family details and generated books outside this public repository. Review any image tool's data handling before providing family pictures.

## Optional file check

[preflight.py](preflight.py) checks an ordered CSV against your expected number of scenes. It uses Python 3.10+ and Pillow. You can skip it for research, for a PDF-only upload or when your printer needs different assets.

Copy [example.csv](example.csv) to your private book folder as `book.csv`. The example is fictional. Replace every path, approval state and dimension with your own. Paths are relative to the CSV folder. Set each target size from the printer's upload template, including required bleed.

From the skill directory, with [uv](https://docs.astral.sh/uv/) installed, run the following command for the example structure.

```sh
uv run --with Pillow python preflight.py /path/to/private/book.csv --pages 2 --cover wrap --opening --closing
```

With Pillow already installed, use `python preflight.py` with the same arguments. Choose `--cover separate` for `front` and `back` rows, or `--cover none` to check just the inner files. Omit either endpaper flag and its row when unused. Number interior slots from 1 in reading order.

The checker reads local JPEG and PNG exports. It reports missing or out-of-order slots, unreadable files, wrong pixel sizes, non-upright EXIF orientation, EXIF GPS tags, unapproved rows and byte-identical files. It never uploads files. A passing result still needs visual review for similar images, source quality, spelling, faces, safe margins and binding.

## Inside the skill

- [Workflow and approval stages](SKILL.md)
- [Photo selection, illustration prompts and visual checks](illustration.md)
- [City-specific quotes, print preparation and cart checks](printing.md)

Run the offline checks with `uv run --with Pillow python -m unittest -v test_preflight`. They create temporary synthetic images and need no family files.
