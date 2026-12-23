# Dense Color Comic Visual Workflow

## Outcome

Produce a full-color comic that feels as dense and deliberate as a high-quality black-and-white manga: decisive darks, precise contour work, dramatic focal lighting, varied panel rhythm, environmental storytelling, readable dialogue, and controlled color. The result must not look like a pale corporate webtoon or an infographic with character stickers.

The outcome above and section 2 describe default `dense-ink` rendering. When `rough-anime` is selected, use `style-options.md` instead for linework, detail density, proportions, lighting, and color. The integrated-text, identity, and requested-layout rules still apply.

## 1. Script and dialogue lock

Before generating or editing artwork, follow the entrypoint's story approval gate: present the cast and page-by-page narrative, including reading order, cover and spread placement, essential dialogue, and transitions; wait for explicit approval. A proposal should let the user understand the story without seeing the artwork. Check that each question, example, reaction, and conclusion has the setup it needs, including across page and spread boundaries. Preserve user-approved story continuity when correcting generated mistakes.

After approval, prepare a panel ledger with:

- panel purpose and visual beat;
- speaker and visible listener;
- exact dialogue or caption;
- speech register and emotional subtext;
- required prop, evidence, diagram, or screen;
- transition to the next panel.

### Conversation pass

Write the scene as spoken dialogue before assigning panels. Give each speaker a reason to talk and something specific to respond to. Let them explain a cause, qualify an assumption or tell a small story in a continuous turn. Vary sentence length with character and emotion. Reserve fragments for motivated interruptions, disbelief or comic timing. Avoid mechanical question-answer chains, invented filler and uniformly long speeches. Let captions carry a connected thought across the scene.

Read the exchange without panel notes. If it sounds like outline bullets, restore the missing connections. For example, “냉장고인 줄 알았어요.” “그럼요?” “옆집 드릴이요.” can become “아까 그 소리, 냉장고에서 나는 줄 알았는데 옆집에서 드릴을 쓰고 있었어요.” Use only details the story supports.

Fit the layout around the exchange. Leave room for a longer turn, simplify competing visuals or combine redundant panels. Where a speaker naturally pauses, use linked balloons in reading order or continue over a reaction shot with clear attribution. Line wraps do not require new sentences. Preserve exact scripts, readable type and page boundaries.

The dialogue is part of the composition, not post-production copy. The model must know the final wording while choosing the speaker's expression, gesture, balloon size, tail direction, empty space, and panel crop.

### Humor and timing

Choose humor in context. In ordinary scenes, look for a small gap between expectation and reality, a knowing glance, or a delayed reaction. For example, someone declares the desk tidy and the next view reveals the listener holding the entire pile. Use the existing setting and character relationships. Avoid invented factual claims, ridicule or a running gag that crowds out the point. No joke quota. Let danger, grief, sensitive subjects and quiet endings land without a gag when levity would weaken them.

### Staging and acting

Before generating even the first spread, scan the planned panels in reading order. For each page identify what the reader should notice first, what changes, and where the eye rests. Sketch this in words in the existing ledger. For a single illustration apply the same logic within the frame.

- For each panel specify the focal subject, camera distance and viewpoint, placement or action, and how it leads to the next beat. Choose the view for its effect. A shared wide shot establishes distance, a listener's viewpoint reveals evidence, and an interrupted hand movement can carry a moment of doubt. Let dialogue continue over a reaction or detail when the speaker remains unmistakable. Preserve eyelines, screen direction and prop positions.
- Track what each recurring character expects and what changes their mind. Translate the shift into visible cues in the ledger and prompt. Use gaze, brow tension, lips, weight, hands or interpersonal distance as appropriate. Give the listener an independent reaction. Match intensity to the genre. In a quiet scene a fading smile or a hand falling still can carry the turn. For faceless subjects use motion, spacing and silhouette.
- Compare neighboring beats and all page anchors, including nonadjacent reveals. If two could trade places without changing the visual story, redesign the weaker one. Vary who owns the viewpoint, foreground depth, dominant shape, panel duration or use of silence. Changing border angles, zooming the same pose or adding effects alone rarely solves repetition. Preserve deliberate echoes, fixed views and user-specified layouts. Identify the change the reader should detect in the repeated frame. Avoid quotas for angles or emotions.

Example of a restrained reversal in a single room: begin with a relaxed two-shot as the guide smiles and offers a document. Cut to the reader's view of a finger stopping halfway down the page. Return to the same two-shot: the reader looks up, the guide's smile has faded and the offered hand is still extended. The repeated view makes the shift legible.

### Clean digital finish

Apply across styles, including simplified or sketch-like linework. Preserve expressive strokes, anatomical creases and deliberate object patterns. Build richness through forms, overlapping planes, light and line weight. Do not copy surface artifacts from references or earlier artwork. When revising, remove conflicting texture cues from inherited prompts before generation.

Include this direction in each generation or edit unless the user explicitly chooses another finish:

> Clean digital color artwork with crisp contours, smooth uninterrupted fills and clearly shaped shadows. Use flat cel shading or smooth tonal transitions as appropriate. Keep skin, hands, clothes, backgrounds and dark areas clean. No print halftone dots, screentone grids, stippling, crosshatched fills, paper grain, noisy brush texture, photocopy speckles, dithering or distressed overlays. Ignore these artifacts in reference images.

## 2. Single-pass color, monochrome-manga logic

For `rough-anime`, skip the dense-rendering prescription in this section and use its selected style profile. For default `dense-ink`: do not render a monochrome page and colorize it later. Instead, plan the final color image as though an expert manga artist had already solved the page in ink:

- establish three clear value bands: deep blacks, structural midtones, and protected whites;
- reserve the darkest masses for focal depth, night interiors, clothing, furniture, machinery, or dramatic backgrounds;
- use tapered outlines, solid shadow masses, controlled speed lines, and distinct architectural and prop details, rim light, and selective bloom where narratively motivated;
- let quiet panels breathe while keeping hero panels visually rich;
- keep faces, hands, key props, and dialogue readable against the dense background;
- use color to separate story information, not to replace value contrast.

Suggested palette: black, graphite, deep navy, steel blue, cool white, natural skin tones, and restrained cyan/teal or coral accents. A night-office palette is preferred when it supports the story, but scene logic has priority. Avoid beige or sepia casts, washed-out pastel fills, glossy photorealistic skin, and romance-cover glamour.

Useful style phrasing:

> Finished full-color Korean office manga with the density of premium black-and-white serialized manga: bold ink hierarchy, detailed environments, deep navy-black shadows, crisp white speech balloons, restrained cool color, dramatic but readable lighting, expressive reaction panels, and cinematic focal scenes. Design the page in monochrome values internally, but output only the final color artwork.

## 3. Two-page spread contract

- Canvas: 1920x1080, 16:9.
- Treat the canvas as an open book with left and right pages.
- Reading order: finish the left page, then read the right page.
- Use horizontal and vertical 90-degree rectangles for ordinary dialogue and process scenes, but treat them as a readable baseline rather than a rigid grid.
- Vary panel size and aspect ratio. Contrast one large anchor scene with smaller reaction, evidence, close-up, or transition panels so the page does not become a uniform wall of boxes.
- Use diagonal borders for a motivated discovery, collision, rapid motion, decisive gesture, surprise, emotional rise, or climax. Usually use 0-1 diagonal transition per page and at most two; do not tilt every row or panel.
- A speech balloon may cross an internal panel border when it improves dialogue overlap, emphasis, or eye flow. It must remain on the same page and keep an unambiguous tail.
- A head, hand, body part, prop, sound effect, or motion line may break an internal panel frame at a key moment. Use this selectively for visual force, never as decoration on every panel.
- Give each page at least one strong anchor panel; use smaller reaction or evidence panels around it.
- Typical total: roughly 6-9 panels, adjusted to the script rather than forced into a fixed grid.
- Keep balloon tails unambiguous and balloons close to their speakers without covering faces, hands, or evidence.

Internal panel borders are flexible storytelling devices; the center gutter is not. The center gutter is an absolute hard boundary. Keep visible white safety space on both sides. Nothing may touch or cross it, including hair, hands, shadows, speed lines, balloon tails, and decorative effects. Never direct a frame-breaking element toward the gutter and do not use a panorama across both pages.

Include this in generation prompts:

> Treat the 16:9 canvas as an open two-page comic spread. Finish the left page before reading the right page. Use horizontal and vertical 90-degree rectangular panels as the readable default, but avoid a monotonous uniform box grid. Vary panel scale and rhythm. Use diagonal panel edges for motivated dynamic moments. Speech bubbles and key characters, hands, props, or effects may selectively cross an internal panel border when useful, but must remain inside the same page. The vertical center gutter is an absolute hard boundary: no panel, person, body part, object, speech bubble, tail, effect line, shadow, or decoration may touch or cross it.

### Opening and ending of the series

- In the story proposal and ledger, explicitly identify the opening title and hook, then the final conclusion and its page and position. The first page or spread should clearly introduce the topic or situation as the start of the work.
- In the final spread's generation prompt, specify that the final closing caption, statement, or concluding scene occupies the lower-right region of the right-hand page and is the last element in reading order. It must be integrated with the art and remain clear of the gutter. Lead up to it with the preceding panels, and do not put the definitive conclusion at the lower left of the spread while the right page still continues the story.
- Give the final beat enough space and visual emphasis to feel conclusive; use wording and imagery appropriate to the approved story. Do not mechanically reuse a particular phrase or banner design.
- Apply this to a complete comic, not an isolated excerpt or middle-page edit, unless the user directs otherwise. Preserve explicitly requested reading order and layout.

## 4. Integrated text contract

Generate the art and all visible language together. This includes title lettering, speech balloons, captions, labels, diagram text, interface-like cards, and sound effects.

For every text element, provide the exact string in quotation marks and bind it to a panel and speaker. Ask for Korean glyphs that are large, high-contrast, correctly spaced, and centered within naturally shaped balloons. Allocate sufficient space for the locked text at reading size.

Forbidden workflows:

- generating empty speech balloons and adding text later;
- generating art first and overlaying captions afterward;
- covering incorrect text with a rectangle and replacement text;
- placing detached text near a character without a clear tail;
- accepting gibberish because the rest of the picture looks good.

When a typo occurs, regenerate the whole spread when errors are systemic. For an isolated error, redraw the complete affected panel or region so background, character acting, balloon, tail, and corrected text are regenerated as one visual unit. A later overlay is not an acceptable repair.

## 5. Character continuity

Select the cast under the profile’s mixed-gender default before writing the ledger. Give the woman meaningful dialogue and action in the ledger and generation prompts, and check her role and consistent appearance in the finished series. Use the current identity sheet for every selected recurring character while preserving its recorded approval status. State `identity reference`, `supporting cast reference`, or `style reference` explicitly. Preserve face shape, hair silhouette, age, body type, outfit, badge, and role across panels and spreads.

Vary camera distance and expression without redesigning the cast. Supporting characters must not inherit the protagonist's face. Match posture to hierarchy: a mentor may lean in or point casually; a junior may listen, question, or confirm without becoming timid or childlike.

## 6. Prompt assembly template

```text
Create one finished 1920x1080 full-color two-page instructional comic spread.

STORY PURPOSE
[One-sentence message and emotional turn.]

STYLE
[Include the Clean digital finish direction above, even when using an alternative style prompt.]
[Name the selected style and insert its rendering prompt; use the ink-forward phrasing only for dense-ink.]
This is a direct final-color generation. Use the selected style's value and shading rules; do not output a monochrome intermediate or colorize a previous grayscale page.

REFERENCES
- Image 1: [character] identity reference.
- Image 2: [character] supporting cast reference.
- Image 3: selected-style reference (do not attach dense-ink samples for rough-anime).
- Image 4: two-page layout reference.

LAYOUT
[Describe left-page panels, then right-page panels.]
[Include the hard center-gutter paragraph.]
[For the opening spread, specify the prominent title and opening hook; for the final spread, specify the last concluding beat at the lower right of the right-hand page.]

TONE AND TIMING
[Carry the chosen tone into the prompt. For a comic beat specify setup, pause and payoff through approved words or visible action. For a serious beat specify the emotion to preserve. Keep fixed scripts intact.]

PANEL DIRECTION
[For each panel include the planned viewpoint, framing, focal action and visible reaction cues beside its panel ID. Specify the visual change from the preceding beat in concrete terms so this prompt works independently. Identify any deliberate repeated framing and what changes within it. Do not print direction notes.]

EXACT INTEGRATED TEXT
[Keep complete turns verbatim. Specify any linked balloons, their order and common speaker. Wrap at natural phrase boundaries without adding punctuation.]
- Left panel 1, [speaker]: "[exact dialogue]"
- Left panel 2, caption: "[exact caption]"
- Right panel 1, [speaker]: "[exact dialogue]"
[Continue only for essential visible text.]
Render every quoted string inside the artwork during the same generation. Match acting, balloon size, and tail direction to the text. No empty balloons and no post-added text.

CHARACTER ACTING AND REGISTER
[Identity, relationship, posture, emotional subtext, honorific/casual register.]

AVOID
[Project-specific prohibitions, factual inventions, character drift, gutter crossing, selected-style exclusions, photorealism, and text overlays.]
```

## 7. Visual QA

Inspect every spread at full size and as a thumbnail.

- Read the rendered dialogue in order across page turns. Check for clipped clauses, lost connectors, repeated prompts for information, ambiguous speaker changes or cramped type. Correct the layout and regenerate affected art with approved wording intact.

- Surface check: at 100% inspect faces, fingers, midtone shadows, flat backgrounds and dark fills wherever present. Zoom to 200% if dots or grain are ambiguous. Check exported pages too. If the original shows print noise, regenerate the affected region with clean fills and intact lettering. If only the export introduces it, correct the export and verify again. Avoid global blur that softens contours or text.

- Exact text: spelling, spacing, punctuation, speaker, and register are correct.
- Integrated composition: balloons feel native to the art and tails point to the correct speaker.
- Reading flow: the left page finishes before the right page; panel order is obvious. Across pages, each example and response has the necessary setup and follows the approved narrative.
- Layout expressiveness: panel sizes vary, diagonals have a story reason, and selective internal frame-breaking adds emphasis without becoming a repeated gimmick.
- Gutter: no contact or crossing at the center.
- Density: match the selected style. Dense-ink uses meaningful environment detail; rough-anime uses quiet space and only necessary setting/evidence cues. Small panels add reaction or progression in either style.
- Value: the story remains readable when mentally reduced to grayscale.
- Color: accents guide attention without flattening the ink hierarchy.
- Identity: face, hair, age, build, and clothing remain consistent.
- Facts: every label, number, screen, and result comes from the supplied script or source.
- Series rhythm: successive spreads vary composition while retaining the same visual contract.
- Complete-work endpoints: the first page or spread clearly opens the story; the final conclusion is the last reading beat, in the lower right of the right-hand page, and is visually conclusive.

Check whether humor lands at the intended moment, suits the audience and leaves the key information and emotional turn clear. If it distracts, soften or omit optional visual business while preserving the approved story and dialogue.

Compare all rendered pages together at thumbnail size in reading order. Trace the largest shapes and panel rhythms, then mentally hide the dialogue. Can you locate the turning point from posture, expression or action? Check recurring faces at full size for the same three-quarter angle, parted lips and identical reactions across different emotions. Compare actual artwork with the ledger even when each prompt was distinct. For a single page compare panels, for an isolated revision use available context. Record intentional echoes or the specific failed beat in the ledger. If the generator flattened a change, rewrite that panel's staging and acting cues, regenerate within the authorized scope with integrated lettering, then recheck its neighbors, text and continuity.

If any item fails, regenerate before calling the spread complete.
