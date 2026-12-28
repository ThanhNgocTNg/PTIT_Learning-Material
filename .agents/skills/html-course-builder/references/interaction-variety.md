# Meaningful interaction variety

> **Ghi chú khi gộp vào repo (28/12/2026):** tài liệu này ghi các quyết định trước ngày 16/12/2026. Khung mô phỏng phần mềm, các chặng Luyện tập, Ôn tập, Vận dụng và việc ẩn lý thuyết sau câu hỏi đã được bỏ. Khi khác nhau, theo mục 1 của [SKILL.md](../SKILL.md).

On 2026-12-04, the user explicitly asked for more creative, varied course readings, including flashcards and fill-in-the-blank exercises. They found the repeated pattern of typing a response and then revealing knowledge monotonous. Apply this preference to future course builds and instructional redesigns. A consistent brand and navigation can remain shared.

## Design decisions

Plan interactions across the whole course, not one lesson in isolation. Record the concept, learner action, feedback, and neighboring activity types in the lesson-to-activity map. Vary what learners actually do and how they reason; changing colors, labels, questions, or card borders does not provide substantive variety.

Select formats from the content rather than rotating them mechanically. Avoid one repeated discovery sequence across all lessons. Reuse a format when the underlying skill warrants it, without requiring every lesson or course to contain all formats or satisfy an arbitrary count.

| Format | Good fit | What makes it meaningful |
| --- | --- | --- |
| Flashcards / dialog cards | Recall, terminology, examples, distinctions | Ask learners to retrieve before flipping; support flipping back; keep the back hidden initially |
| Fill in the blanks | Key relationships, concise terminology, formulas | Leave meaningful gaps; accept declared equivalent wording and sensible normalization; explain the complete relationship |
| Sort cards into categories | Classification and boundary cases | Require a deliberate category assignment; explain the actual placements; allow removal and correction |
| Connect pairs | Correspondences, question-to-evidence, problem-to-solution | Rearrange the candidate order; make chosen connections visible; provide a tap/keyboard alternative to dragging |
| Contrast two proposals | Criteria, tradeoffs, judgment | Compare concrete proposals against a named criterion, then explain why the choice fits or needs revision |
| Find the error | Misconceptions and critical reading | Mix defensible claims with plausible errors; explain both; do not turn it into arbitrary trick wording |
| Rebuild a sequence | A genuinely ordered framework or process | Let learners change the order; explain dependencies; do not force a nonsequential concept into a sequence |
| Explore hotspots | Parts and roles of a meaningful visual | Each point reveals its relevant content; let learners inspect in their own order; avoid disconnected decorative dots |
| Predict and vary a parameter | Quantitative or causal relationships with stated assumptions | Capture a prediction; change visible output from actual input; distinguish model assumptions from real measurements |
| Branching scenario | Decisions whose consequences change the next problem | The first choice changes subsequent context/options; explain the chosen route; do not call a linear quiz a branching scenario |

These are examples, not a closed catalog. Other useful patterns include editing a flawed draft, assembling a concept map, ranking evidence, constrained case decisions, or comparing before/after artifacts when the subject supports them. Give each a real action and useful feedback rather than adding novelty for its own sake.

Vary retrieval too: alternate free recall, a flashcard, reconstruction, a short cloze, or explanation from a new case. Do not attach the same required textarea to every concept. A self-generated initial draft can replace multiple choice when the learning task is construction or communication.

The five learning functions—predict, discover, apply, retrieve, connect—describe intent. They need not become identical five-screen rituals in every lesson. Group or interleave them where appropriate. Preserve a coherent lesson and manageable cognitive load rather than showing all interaction types at once.

## Learner agency and honest feedback

Offer hints, an explicitly assisted route when stuck, and local retries. Wrong conceptual attempts should still lead to reasoning. Do not mark assisted viewing, visiting hotspots, flipping cards, or filling required fields as mastery. Present short-answer matching as matching declared expected variants, not semantic grading. Open reasoning remains self-assessment unless a valid assessment method exists.

Retain earlier notes and progress when upgrading an existing course. An old “opened” flag can preserve source access, but must not imply the learner completed the new exercise. Replaying an interaction should reset that instance without erasing other lesson work.

Every interactive format needs functional checks: incomplete and wrong attempts where meaningful, actual state-dependent feedback, retry, keyboard/touch operation, reload, and readable phone/tablet layouts. Verify hidden answers are truly hidden; connecting lines meet the chosen endpoints; branch choices alter the next context; and parameter changes update outputs. Avoid controls that move away under hover or focus.

## Tested MKT101 example

The revised MKT101 has 38 discovery activities using ten formats, plus eight existing application engines and three retrieval modes. Every lesson has its own discovery sequence. These counts describe that implementation, not quotas for later courses.

Saved code in `assets/mkt101-active-reading-reference/`:

- `discovery-content.js`: lesson-specific format choices, data and feedback; enriches `learning-content.js`.
- `discovery-runtime.js`: native offline interaction engines, normalization, observed state and notebook descriptions.
- `discovery.css`: scoped responsive layouts, paired connectors and retrieval cards.
- `learning-runtime.js`: calls discovery engines and provides choice/draft entries, retrieval variants, migration, local storage, retries and source reference mode.

Integration: load `discovery-runtime.js` before `learning-runtime.js`, include both CSS files, and pass enriched lesson data. The content file requires `discovery-content.js`; keep them together. The engine's `read` callback reads current state so resets do not leave stale object references. Adapt source selectors, IDs, storage keys, section indices, subject data and editorial notes for the new course.

## Design references

The native implementation was informed by the official [H5P content-type library](https://h5p.org/content-types-and-applications), especially [Flashcards](https://h5p.org/flashcards), [Fill in the Blanks](https://h5p.org/fill-in-the-blanks), and [Branching Scenario](https://h5p.org/branching-scenario). H5P is an optional reference, not a required dependency. Do not claim an H5P package, installation, or proven learning outcome when delivering a native HTML implementation.


## Varied openings: AI101 follow-up

On 2026-12-06 the user stressed that variety must begin before the lesson explanation: repeating multiple choice and “sure / fairly sure” across lessons is monotonous. Treat the opening as a designed activity, not a universal survey. A shared navigation shell is fine; the initial action, situation, and thinking demand should vary with the subject.

AI101 used 13 opening formats across 15 lessons: sorting, matching, selective cleanup of a fictional data record, editing a flawed prompt, building a brief, a branching clarification interview, pattern completion, sequencing, finding errors, comparing proposals, exploring different users, flashcard retrieval, and allocating a limited testing budget. These counts describe that course, not a target for future courses. Reuse formats where they fit; avoid identical neighboring openings or an entire course that swaps only text in one opening form.

Preserve the actual first response and revisit it during transfer. Do not turn editing/field completion into automatic semantic grading. An allocation can reveal coverage gaps without claiming a universally correct distribution. For a redaction exercise, use fictional data and label the limits: removing the preselected fields in a toy example is not a real anonymization certification. A branching interview must alter later context or questions. Prefer short, specific opening titles and useful hints instead of a repeated generic heading and generic advice.

Opening confidence is optional. Use it if comparing calibration is a lesson objective, and avoid making every learner select a confidence label before every activity. A hint/assisted route can retain access to conceptual explanations; assisted viewing is recorded as assisted rather than as mastery.

The tested, resolved AI101 snapshot is saved in [the opening reference assets](../assets/ai101-opening-reference/active-design-map.json):

- [active-catalogue.json](../assets/ai101-opening-reference/active-catalogue.json): resolved examples of entries, discovery activities, application, retrieval and transfer; replace subject data for a new course.
- [interaction-engine.js](../assets/ai101-opening-reference/interaction-engine.js): independent interactive formats, contextual missing-input messages, responses and notebook descriptions.
- [active-runtime.js](../assets/ai101-opening-reference/active-runtime.js): entry/discovery/practice integration, independent state, initial-response comparison and retrieval.
- [active-reading.css](../assets/ai101-opening-reference/active-reading.css) and [interaction.css](../assets/ai101-opening-reference/interaction.css): responsive layouts and controls.

These are examples, not a generic drop-in template. The runtime assumes AI101 source selectors, seven numbered major sections with theory in section 3, particular simulator hooks and an AI101 storage prefix. Replace those assumptions, IDs, feedback, export names and editorial source notes. Load the interaction engine before the active runtime, pass the adapted catalogue, and preserve existing authentic images/simulators where the source includes tool-operation lessons. Keep a simulator accessible when progressive disclosure hides its original container; AI101's launch button opens the necessary source region before showing the dialog.
