# Mathematics for AI and Robotics

Working draft v2: 16-week map with weekly plans. Updated 23 December 2026. Resources were inspected on 13 or 14 December 2026, with a few added for Week 13 on 23 December 2026, and each carries its own verification label (see "Verification labels").

This roadmap teaches the mathematics that AI and AI-robotics students need to understand modern systems and the technologies that follow them. The mathematics comes first. Applications in model training, inference, robotics and DSP, controllers, simulation, hardware, and databases appear only as short examples that show why a topic matters and how it is used. Engineering depth belongs to the later technical roadmaps.

<a id="guide-key-idea"></a>

## Key idea of this roadmap

The roadmap teaches mathematics, not software. Every subject is taught as mathematics that students can calculate by hand, and every week is tied to a few short real-world examples from AI and robotics so that students see why the mathematics matters. A small set of ideas is reused again and again: a matrix is a map, a function can be approximated by a line, uncertainty can be computed, and a rotation or a wave is a complex number. The techniques used when a trained model runs (quantization, distillation, sampling, mixture-of-experts routing, and similar) are not extra subjects; they are examples that appear inside the subjects students already study.

The aim is that a student who has finished the 16 weeks can open a new AI or robotics paper, recognise the mathematics underneath it, and check the key equations without waiting for a specialist course.

<a id="guide-strengths"></a>

## Key strengths

- **One thread from basics to current practice.** The same mathematics (dot products, Taylor expansion, expectation, eigenvalues, rotation) returns from week to week, so each new technique is seen as a variation on something already learned.
- **Examples carry the motivation, not the course.** Each week has a short "Why this week matters" note and a "Connecting the mathematics to examples" list. Applications stay short, so the mathematics remains the subject.
- **Built-in connections between weeks.** From Week 3 on, every week names the earlier weeks it builds on and ends with a bridge problem that needs them. The order is chosen so that a tool is taught before it is used: complex numbers in Week 1 before complex eigenvalues, difference equations in Week 7 before Kalman filtering, and Fourier last, once students can treat it as linear algebra.
- **Inference mathematics without a bigger syllabus.** Quantization, distillation, sampling, and expert routing are covered as worked examples.
- **A daily routine that works without a lecturer.** Every day has the same five steps (Watch, Read, Task, Check, Keep), and every Task has a Check line with a recomputed answer. A student can find out the same day whether the work was right.
- **Checkpoints with a repair path.** Day 6 of each week is a closed-notes checkpoint, and each checkpoint says which day to redo for each failed part.
- **Honest resources.** Material is drawn from well-known university courses (for example MIT, Stanford, Harvard, Oxford), chosen by weekly unit. Each resource carries a verification label that says what was and was not checked, so a teacher knows what to preview.
- **Load is planned.** Weeks are rated light, medium, or heavy, and the heavy ones (Weeks 2, 3, 15, 16) are chosen deliberately, with Weeks 13 and 14 left light.

What the roadmap does not claim: it is not an engineering course in AI or robotics, it does not replace a teacher's judgement about pace, and its video portions were inspected but not watched (see "Verification labels").

<a id="guide-distinction"></a>

## How this roadmap differs from a normal one

| Aspect | A typical topic-list roadmap | This roadmap |
|---|---|---|
| What organises it | A list of topics or courses in textbook order | Mathematical subjects in an order chosen so each tool is taught before it is used |
| Link to AI and robotics | Left to the student, or deferred to a later course | Every week opens with why it matters and lists short examples, tagged by field (Train, Inf, Rob, Ctrl, Sim, HW, DB) |
| Inference mathematics | Usually absent | Treated as examples inside existing subjects, with no extra subjects |
| Connection between topics | Topics stand alone | Named prerequisites and one bridge problem per week from Week 3 |
| Daily work | "Read the chapter and do the exercises" | Watch, Read, Task, Check, Keep, with a checked answer for every Task |
| Assessment | A final exam, or none | A closed-notes checkpoint every sixth day, with a repair path |
| Resources | A list of links | A resource table per week with role, access, and verification label, plus solved practice and known gaps |
| Workload | The same amount for every week | Weeks rated light, medium, or heavy; 16 weeks, six sessions a week, 288 hours in total |
| Scope | Broad | Limited to what later AI and robotics work needs; Laplace and Z transforms are left out |
