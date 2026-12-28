# SKL105: approved visual approach

Use this reference when building or refreshing course-reading visuals. The user approved this approach for later courses: keep the course shell consistent, but choose visual structures for the content rather than applying one renderer everywhere.

## Pattern choices demonstrated

| Source concept | SKL105 composition | What the structure communicates |
| --- | --- | --- |
| Competency gap | ASK supports and a bridge | Diagnose a gap, then cross it with evidence of practical work |
| Learning goals | Rising terraces and a foundation hierarchy | Specify an outcome, learn in the right order, complete milestones |
| Recall and understanding | Facing notebook pages | Contrast familiar-looking information with independent retrieval |
| Deliberate practice | Bullseye and leverage column | Focus effort on a specific weakness rather than repeat easy work |
| Six-step self-study | Serpentine route | Preserve a sequential process without repeated bordered cards |
| Practice and products | Workshop with input, processing, document output | Turn knowledge into a packaged, useful deliverable |
| Evidence of competence | Open stage gates on a rail | Show the successive actions from understanding to improvement |
| AI-assisted study | Human-controlled checkpoints and a feedback wheel | Keep independent thinking and verification around AI support |
| Personal knowledge management | Career map feeding a four-drawer cabinet | Organize knowledge for retrieval and reuse |
| Ninety-day development plan | Blueprint, dated ruler, three monthly milestones | Connect planning components with time and deliverable reviews |

These are examples of semantic matching. A new course may need different structures or fewer distinct patterns. Do not require a unique layout for every diagram when the same relationship repeats.

## Saved implementation

- [flow-renderer.js](../assets/skl105-visual-reference/flow-renderer.js): source-graph parsing, explicit design registry, topic-specific templates, and checks for dropped nodes or edges.
- [course-visuals.css](../assets/skl105-visual-reference/course-visuals.css): shared typography plus scoped compositions and responsive rules.
- [visual-design-map.json](../assets/skl105-visual-reference/visual-design-map.json): the approved lesson-to-composition map.

These files are working SKL105 snapshots, not a generic drop-in renderer. They contain SKL105 lesson identifiers, topic annotations, and assumptions about simple linear source graphs. Read and adapt only relevant patterns; replace the registry and source-specific annotations for the new course. Preserve the original relationships instead of forcing new graphs into the sample topology.

The sample builder calls `renderFlow(source, { sourceFile, diagramIndex })`, includes the visual CSS after shared course CSS, and writes the same visual output into the combined page and individual readings. The rendered figures expose `data-visual-design`, `data-flow-node`, and `data-flow-edge` to support meaningful source-fidelity checks. These attributes are implementation aids, not required UI.

## Delivery checks that mattered

- Compare rendered node labels and directed connections with the current source, separately from surrounding reading text. Keep original prose and comparison tables intact.
- Make a contact sheet of the course's visuals to detect repeated structure disguised by colors. Keep shared branding, warning treatments, and summaries consistent where useful.
- Inspect each visual at approximately 1440, 768, and 390 pixels; choose other widths when the course requires them. Check inner text and connector bounds, since a parent can hide clipping even when the page has no horizontal overflow.
- Adapt the layout on small screens while retaining its meaning: a route becomes vertical, a notebook retains two distinct pages, and monthly milestones remain explicitly dated.
- After a content refresh, synchronize packaged source copies, rebuild the combined page and standalone readings, verify them, and regenerate the delivery ZIP.
