---
name: dense-color-comic
description: Create or revise dense full-color instructional comics and 16:9 two-page comic spreads using ink-forward manga composition, integrated speech-bubble text, and consistent recurring characters. Includes bundled character sheets, panel-layout and selectable style references, including 러프 애니 (rough-anime). Use for 만화, 코믹, 교육 만화, comic slide, 양면 펼침, or v9-color-dialogue style requests; do not use for ordinary non-comic slides.
metadata:
  short-description: Dense color comics with integrated dialogue
---

# Dense Color Comic

Create finished color comics with integrated dialogue and consistent characters. The default rendering is ink-forward, dense full-color manga; select an alternative through [references/style-options.md](references/style-options.md). Generate final color directly, without a monochrome intermediate.

## Self-contained reference package

This folder includes the current 10-character cast, two layout/rhythm references, four v9 style samples, and seven user-selected visual references. Copy the entire `dense-color-comic/` folder to reuse it; copying SKILL.md alone loses the images. All paths are relative to this skill directory.

1. Read [references/visual-workflow.md](references/visual-workflow.md) for each comic task.
2. Read [references/inchangwon-profile.md](references/inchangwon-profile.md) for the bundled default cast, visual references and relationship-sensitive Korean dialogue. Follow its image-opening instructions before generation.
3. Current user instructions and supplied script take priority. For an unspecified multi-person cast, select recurring characters of different genders, including a woman with a meaningful speaking and explanatory role; do not default to the CAST-00/CAST-08 male pair. Choose roles for the story, vary who leads and teaches, and preserve each chosen identity across the series. User-specified casts and single-character stories take priority. For a different requested cast, style or format, replace only those defaults; do not impose the lecture story on unrelated work.
4. [references/asset-manifest.json](references/asset-manifest.json) records source paths and SHA-256 for the bundled images. Source paths are provenance, not runtime dependencies. Preserve approval statuses in the cast and preferred-selection indexes.

## Rendering style selection

Read [references/style-options.md](references/style-options.md) when choosing or changing the drawing style. Keep `dense-ink` as the default; `rough-anime` / `러프 애니` is an additional option. Record the selected style in the panel ledger and generation prompt. An explicit selection overrides conflicting default rendering instructions in this skill, the visual workflow, and the Inchangwon profile. Use only that option's style images, while retaining the requested cast, story, integrated text, and layout contract. Do not combine opposing density instructions or silently change an ongoing series' style.

## Story approval before artwork

Before generating or editing comic artwork, prepare and present a readable text proposal for the requested scope. Describe the recurring characters, their roles and relationships, and the story of every page in reading order, including what happens, the essential dialogue or information, and how it connects to adjacent pages. State page numbers, left/right spread pairings, and how the cover is counted when applicable. For a targeted revision, present the affected pages and the context needed to judge their continuity. Keep the proposal in the project's output location and account for user-specified cast and story details.

Ask the user to approve this concrete proposal, then stop and wait for their explicit approval before any image-generation or image-editing call. Silence, elapsed time, or a generic initial request to make a comic is not approval of an unseen proposal. If the user requests changes, revise and present the affected story again; obtain approval before proceeding. Existing explicit approval of the same story and cast in the conversation remains valid. Respect a later explicit instruction to skip approval. After approval, maintain the approved narrative and character roles in the panel ledger and generated art; if a correction requires a material story or cast change, present that change and obtain approval first.

## Opening and ending of a complete comic

Make the first page or first spread immediately feel like a beginning: give the work a prominent title and an opening scene that introduces the topic, situation, or question before the explanation starts. Plan and show this opening in the story proposal; respect any user-specified cover and page-count conventions.

Make the final page or spread unmistakably feel like the end. For left-to-right two-page spreads, reserve the lower right of the right-hand page for the final concluding beat: a concise closing caption, statement, or clearly final scene that resolves the narrative. Guide reading from the left page through the right page to that lower-right endpoint; do not put the definitive closing banner at the lower left while substantial story continues on the right. The ending wording and visual form should suit the approved story, not repeat a fixed slogan. Keep it within the right page and clear of the center gutter. Apply this rule to a complete work; a requested excerpt or an isolated middle-page edit does not need an artificial opening or ending. Explicit user layout or reading-order instructions take priority.

## Generation and delivery

Use an available image-generation/editing tool that accepts reference images and integrated text. Inspect local reference images before attaching them; explicitly label identity, supporting cast, layout and style roles. Use the tool's supported reference mechanism. If no image tool is available, provide the script and generation prompt and clearly state that artwork was not generated.

Save the panel ledger, exact generation prompt and versioned final image in the user's output location (default `output/comic/<topic>/`). Never overwrite reference assets. Request 1920x1080 for default FHD spreads and verify actual dimensions; if the generator returns a different size, report it and obtain the requested canvas using supported image generation/editing. Do not assert FHD from the prompt alone. Inspect text and layout again after any correction. A request to create or update this skill does not itself require a paid sample-image generation.

## Dialogue rhythm

Apply the [conversation pass](references/visual-workflow.md#conversation-pass) before presenting the story and again after lettering. Write the actual exchange first, then fit panels to the voices. Preserve user-supplied wording and intentional pauses. No fixed line count per balloon.

## Humor preference

Default to light situational humor when it fits. Accept natural requests for no humor, subtle humor or stronger comedy without requiring an option selection. Explicit tone, audience, approved dialogue and scene purpose take priority. Reflect the intended tone in the story proposal. A serious work can stay entirely straight.

## Clean digital finish

Use the [clean finish rule](references/visual-workflow.md#clean-digital-finish) for all styles, character sheets, new art and revisions. Keep color fields clean even when references show print artifacts. Include the rule in each image prompt and check the result at native resolution. Only an explicit user request for a particular texture overrides this default.

## Composition and acting

For every style, plan the visual progression across the requested scope before rendering. Follow [the staging and acting pass](references/visual-workflow.md#staging-and-acting) in the ledger, individual generation prompts and final side-by-side review. Character sheets preserve identity while the scene determines pose and expression. For revisions, compare with available neighboring panels and preserve approved continuity.

## Workflow

1. Prepare and present the characters and page-by-page story; wait for explicit user approval as described above. Then lock the message, exact dialogue, speaker, register, and reading order before image generation. Preserve locked wording when fitting the layout. Revise unapproved prose for voice and clarity before locking it.
2. Design each 16:9 spread as two independent pages with a hard center gutter. Use rectangular panels as a readable baseline, not a rigid box grid: vary panel size, use motivated diagonals, and allow limited internal frame-breaking by a character, prop, effect, or balloon when it strengthens the scene. Give each page one dominant scene and supporting action, reaction, evidence, or detail panels. Vary the rhythm across spreads.
3. Apply the selected rendering profile. For default `dense-ink`, use value-first planning, precise line weight, clean shadow shapes, environmental detail, and strong focal lighting. For `rough-anime`, use the sparse background, fine lines, and shallow cel shading in the style options. Keep story and dialogue readable in either style.
4. Generate each spread directly as finished color artwork. Generate artwork, characters, speech balloons, exact dialogue, captions, labels, and sound effects together in the same image operation.
5. Use character sheets as identity references and samples matching the selected rendering as style references. State each reference's role explicitly in the generation prompt.
6. Inspect the actual output at full size. Check dialogue accuracy, speaker attribution, page order, gutter clearance, character identity, selected-style fidelity, and legibility. For a complete work, verify that the opening reads as a start and that the final conclusion lands at the lower right of the right-hand page after the rest of the story.
7. If text is wrong, regenerate the affected spread or redraw the affected panel with its art, balloon, and text together. Never patch a blank balloon with a later text layer and never place replacement text over existing artwork.

## Non-negotiable constraints

- No blank-balloon-first or art-first/text-later workflow.
- No separate monochrome image followed by automatic colorization.
- No center-gutter contact or crossing by panels, people, balloons, tails, props, effects, shadows, or decoration.
- No invented facts, product UI, numbers, achievements, or company details.
- No repeated template across every spread; preserve narrative variety.
- No claim of completion until the final rendered images have been visually inspected.

Treat “single pass” as one finished-color generation per spread, not one call for an entire book. Establish the series contract once, then generate and verify spreads individually so dialogue and character continuity remain controllable.
