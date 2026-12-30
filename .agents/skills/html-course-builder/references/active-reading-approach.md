# Approved active-reading approach

> **Ghi chú khi gộp vào repo (28/12/2026):** tài liệu này ghi các quyết định trước ngày 16/12/2026. Khung mô phỏng phần mềm, các chặng Luyện tập, Ôn tập, Vận dụng và việc ẩn lý thuyết sau câu hỏi đã được bỏ. Khi khác nhau, theo mục 1 của [SKILL.md](../SKILL.md).

The user approved the MKT101 redesign on 2026-12-04 for subsequent course readings. Its purpose is to make learners think before explanation, discover ideas gradually, apply them, retrieve them from memory, and connect them to a new situation. Preserve that intent, not MKT101's lesson count, exact questions, or fixed activity quota.

## Plan from the subject

Make a small lesson-to-activity map before implementation: the decision or misconception to surface, the source subsections to reveal, the concept-appropriate practice, the retrieval prompts, and the transfer task. For a content refresh, check the map against the changed source so new subsections and relationships receive appropriate treatment.

Use the approved loop as a default, with flexible grouping. These are learning functions, not mandatory identical screens. For the subsequent user request to diversify beyond repeated response-and-reveal, see [interaction variety](interaction-variety.md).

| Part | Learner action | Design decision |
| --- | --- | --- |
| Predict | Choose or state an initial explanation, optionally noting confidence and a reason | Show a concrete dilemma before the explanation; preserve the initial response for later comparison |
| Discover | Predict, connect, sort, explore, reconstruct or decide about a meaningful concept, then compare with its explanation | Keep the complete subsection together; provide a hint when useful; avoid making every paragraph a separate click |
| Apply | Manipulate, classify, compare, construct, calculate, or diagnose | Choose the interaction from the underlying skill; give feedback about the learner's actual response |
| Retrieve | Explain from memory before viewing the source or model response | Initially hide explanations; support a hint when stuck, explicit comparison and self-assessment |
| Connect | Revisit the first prediction and apply the concept to a different situation | Ask for a concrete use, assumption to verify, or next action rather than a checkbox saying “understood” |

Do not require a correct conceptual prediction to access the explanation. Do not force lengthy writing at every reveal; a short optional note or a deliberate reveal after thinking can be sufficient. For software-operation practice, follow the skill's separate requirements for authentic instructional images and a simulation that advances on the actual taught action.

## Choose meaningful interactions

- Classification fits distinct categories; comparison fits criteria and tradeoffs. Preserve the dimensions of source matrices rather than turning them into unrelated cards.
- Sequencing fits an actual ordered process. Offer keyboard-accessible move controls rather than requiring drag-and-drop.
- Construction fits writing a target, framework, or plan. Checking that fields are present is not evidence that an open response is substantively correct; label the limit clearly.
- Calculation needs stated quantities, units, denominators, tolerance where appropriate, and feedback explaining the arithmetic. Label invented datasets as practice data.
- Diagnosis should separate observations, possible causes, and interventions. A high drop-off rate alone does not establish causation or the best business priority.
- A conceptual visual experiment may use a clearly labeled schematic or simulation. Do not present it as an authentic screenshot or measured result from a real company.

MKT101 used POEM classification, a 5A sequence, a segmentation evidence matrix, pain-point classification, a SMART builder, problem/solution matching, brand-role classification, a schematic UX experiment, intent classification, a landing-page sequence, KPI calculations, and funnel diagnosis. These illustrate semantic matching; they are not a required catalog for other subjects.

## Retain source fidelity and learner control

Keep original reading material, section/subsection frames, tables, references, node labels, numerical values, and directed relationships available in full-reference mode. Revealing material must not duplicate or discard source content.

Separate authored exercises and editorial notes from source material. If a source conclusion conflicts with its own numbers, show the reasoning and label the inconsistency; do not silently teach the conflicting conclusion as the answer. Reassess such notes on refresh so a repaired source does not inherit an obsolete warning.

Opening full-reference mode does not complete activities. Record a reveal as “opened,” and a completed path as an activity round; neither is a claim of mastery. Learners should be able to return to earlier stages, retry, and export their own notes.

## State and implementation

Keep subject-specific questions/data separate from the shared UI and runtime. Bind designs to stable lesson keys and verify that discovery coverage matches the current source subsection map.

Use per-course, per-lesson storage keys. Persist predictions, notes, answers, feedback state, self-assessments and applications as appropriate. Keep instances independent in combined and standalone HTML. Explain local browser storage in learner-facing terms and provide a download for portable notes; do not promise synchronization between browsers or file paths.

If storage is unavailable, retain in-session usability and offer note export. Learning interactions and their deterministic feedback should remain usable offline; send learner data to external services only when a separate authorized feature actually requires it.

When an answer changes, invalidate the previous result or self-assessment visibly. Support starting a fresh retrieval round with models hidden and earlier responses retained in the notebook. Reset only the requested lesson after an explicit in-product confirmation, and preserve state on cancellation.

Escape learner-authored content when inserting it into HTML. Keep forms labeled, disclosures keyboard-operable, controls stable under hover/focus, and long selected answers readable on phones. Respect reduced motion.

## Working implementation snapshots

These are saved, tested MKT101 examples, not a generic drop-in course template:

- [learning-content.js](../assets/mkt101-active-reading-reference/learning-content.js): lesson-specific dilemmas, discovery prompts, activity data, feedback, retrieval and transfer tasks.
- [learning-runtime.js](../assets/mkt101-active-reading-reference/learning-runtime.js): progressive source disclosure, eight application engines, varied discovery integration, three retrieval modes, state, local storage and notebook export.
- [learning.css](../assets/mkt101-active-reading-reference/learning.css): responsive controls, discovery frames, feedback, practice layouts and source connectors.
- [learning-design-map.json](../assets/mkt101-active-reading-reference/learning-design-map.json): the approved lesson-to-activity map.

The revised snapshot also requires `discovery-content.js`, `discovery-runtime.js`, and `discovery.css` in the same asset directory. See the interaction-variety reference for their load order and usage.

Before reuse, replace the MKT101 identifiers, storage prefix, exported filenames, subject text, data and source-specific notes. Adapt the runtime's assumptions about source section order and markup (`.lesson-panel`, `.prose`, section frames and numbered subsection frames). Reconcile scoped CSS with the actual course shell rather than copying a large old template wholesale.

The snapshot connector renderer uses source node/edge metadata, boundary-to-boundary paths, shared merge junctions, and side rails on narrow screens. Adapt its routing to the new graph topology; do not assume every graph is a simple sequence. Keep the relevant explanatory labels readable alongside connectors.

## Acceptance checks

Verify observable journeys in generated HTML, not merely the presence of activity classes:

- A fresh learner sees the dilemma before the explanation, and a wrong initial prediction can still lead to discovery.
- Progressive reveals and hints expose the intended subsection; full-reference mode retains the source without awarding completion.
- Each practice engine handles missing input, a plausible wrong response, specific feedback, a corrected response and a retry.
- Retrieval models begin hidden; a learner can ask for a hint, compare an attempted answer and self-assess. A fresh retrieval round hides old models and keeps earlier notes.
- Reload resumes the correct lesson state; changing answers invalidates old results; resetting one lesson leaves others intact; cancellation retains notes; export includes the learner's work.
- Complete journeys work in both combined and standalone files. Test keyboard interaction, storage failure, reduced motion and offline use where the package is intended for local delivery.
- Inspect practice and source visuals at desktop, tablet and phone widths. Check readable long answers, clipping, source labels, shared junctions and connector paths around unrelated nodes.
- Rebuild the combined page, individual readings, source snapshots, design map and delivery ZIP together. Keep the course's existing layout and source validators in the workflow.

## User-supplied design references

The user supplied four examples featuring initial predictions, progressive concept discovery, classification, small experiments and review. Use them as interaction-design references, not as subject content or a replacement brand:

- [Bài 1.1 — Khái niệm chung](https://d2bcs3ywvma445.cloudfront.net/TRAINX/reading-html/1793007830046_cfde3998-3994-4df5-b666-4a26343218f0/BaiDoc_1.1.html)
- [Bài 1.2 — Bài toán khai phá dữ liệu đa phương tiện](https://d2bcs3ywvma445.cloudfront.net/TRAINX/reading-html/1793007841656_6be0ea01-12b4-4bb0-a9f4-867156a75683/BaiDoc_1.2.html)
- [Bài 2.1 — Làm sạch dữ liệu](https://d2bcs3ywvma445.cloudfront.net/TRAINX/reading-html/1793008123851_11b3853f-ce8e-4318-bf84-1482a446b134/BaiDoc_2.1.html)
- [Bài 2.3 — Trích chọn đặc trưng văn bản](https://d2bcs3ywvma445.cloudfront.net/TRAINX/reading-html/1793008147351_09ee54a3-a5e7-47ca-b70f-5181f52969f8/BaiDoc_2.3.html)
