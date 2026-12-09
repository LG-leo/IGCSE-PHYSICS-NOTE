# IGCSE Physics 0625 – Topic 4: Electricity and Magnetism
> 🌐 **Bilingual companion:** this English edition matches `IG(E)_TOPIC4_completely_cn.md`; both editions are updated together. The Chinese edition includes Chinese/English comparisons for the key ideas, examples and answer templates.
> 📘 **Learning-order edition:** the **Part 2 section content** is the same as `IG(E)_TOPIC4_en.md`; only the order differs. The differences are:
>
> ① Part 2 reordered into learning order (numbers stay as syllabus numbers); ② one preamble added to Part 2; ③ two openers added to 4.5 (causal order + “how the generator/transformer works”); ④ *Study order* / *Hard prerequisites* columns added to Part 1; ⑤ the Part 1 memory hook removed — 0.1 now carries it; ⑥ 0.2's route map redrawn in learning order, with a new cross-link note; ⑦ the Contents line for Part 2 changed to the learning order; ⑧ 0.1 now ends with “the study order is in 0.2”; ⑨ Part 2.6 now states that examples follow syllabus numbering.
>
> Both editions come from the same commit (`e7f1bbf`). That commit also corrected the syllabus-order edition itself (`end effects`, `brushes`, example numbering, the `¥0.50` kettle cost), so it is not “unchanged”.
- 这份笔记由 LG-leo 整理和维护。如果你觉得这份笔记对你有帮助，欢迎在 GitHub 上关注我或给我一个 ⭐，这能帮助我持续产出更多免费的学习资源。
- 我的其他课程笔记：https://github.com/LG-leo?tab=repositories
- This note is maintained by LG-leo. If you find it helpful, feel free to follow me or leave a ⭐ on GitHub. It helps me keep producing more free study resources. Check out my other notes: https://github.com/LG-leo?tab=repositories
- 🇨🇳 国内镜像（GitCode）：https://gitcode.com/oiiioiiiooiiioio/IGCSE_physics_note

> ⚠️ **A note on AI chat tools for this chapter.** **Do not use GPT to study this chapter.** In testing (Dec 2026) GPT was the only assistant that gave *confident but wrong* explanations here: it silently fixes a quantity you never fixed (for example, treating the power wasted in the cable as a constant and then “deducing” that the cable resistance must increase), and it covers the missing premise with hedging. Claude, DeepSeek, Qwen, GLM and MiniMax did **not** do this in the same tests. If you ask GPT anyway, make it state **which quantity is fixed and which quantity changes** before it answers, and check every formula against this note or the syllabus — **a formula that cannot be derived from a syllabus statement or from two known equations does not exist.**


> 🎯 **This is an IGCSE 0625-focused revision note.** Everything is organised around one question: **what does CAIE IGCSE Physics 0625 actually test, and how do you earn marks?**
>
> - 🚫 **Content marked “extension / not examined”** is for understanding only and is **not required in the exam**. Skip it on your first pass.
> - 🧪 The “IGCSE examples” below are **original questions written in 0625 style**. The mark schemes use the usual **M1 / A1 / B1** style; they are not official past-paper mark schemes.

## Important Notes

This document follows the **CAIE 0625 Syllabus for 2026, 2027 and 2028** (Version 2) point by point, and adds exam keywords and common traps based on Paper 2 and Paper 4 questions.

Points to note compared with older resources:

- **Digital electronics / logic gates are not in the syllabus** (NOT, AND, OR, etc. have been removed).
- Current structure: **4.4 is Electrical safety** and **4.5 is Electromagnetic effects**; older numbering such as "4.4 Digital electronics, 4.5 Dangers, 4.6 EM effects" is out of date.

Sources:

- [CAIE 0625 Syllabus 2026–2028 (official PDF)](https://www.cambridgeinternational.org/Images/697209-2026-2028-syllabus.pdf)
- [xtremepape.rs](https://papers.xtremepape.rs/) – past paper index
- [Save My Exams](https://www.savemyexams.com/igcse/physics/cie/23/) – topic-wise questions and answers
- [IITian Academy](https://www.iitianacademy.com/igcse-physics/) – topic-wise questions

---

## Contents

- Part 0 Read This First: study route, command words, boundaries
- Part 1 Syllabus Structure (4.1–4.5.6)
- Part 2 Knowledge Points (learning order: 4.2 → 4.3 → 4.4 → 4.1 → 4.5.3 → 4.5.4 → 4.5.5 → 4.5.1 → 4.5.2 → 4.5.6)
- Part 2.5 Intuitive Understanding
- Part 2.6 Worked Examples + Mark Schemes (16 questions)
- Part 2.7 Knowledge Connections
- Part 3 Equations and Constants
- Part 4 Common Traps
- Part 5 Paper 4 Answer Templates
- Part 6 Keyword Glossary
- Part 7 Final Self-check
- Appendix A Underlying Principles (4.2.1–4.2.5, not examined)

---

## Part 0: Read This First (IGCSE Study Route)

### 0.1 Topic 4 in one sentence

**Electricity and magnetism belong to the same family.** Charges exert forces on each other; moving charges form a current; a current creates a magnetic field; a changing magnetic field can produce electricity. Topic 4 splits this chain into five examinable parts (listed in syllabus order; the study order is in 0.2):

1. **Magnetism (4.1)** – magnets, magnetic fields, induced magnetism.
2. **Electrical quantities (4.2)** – charge Q → current I → voltage V → resistance R → power P / energy E.
3. **Circuits (4.3)** – connecting components; series, parallel and potential dividers.
4. **Safety (4.4)** – fuses, earth wires and switches.
5. **Electromagnetic effects (4.5)** – electromagnets, induction, motors, generators and transformers.

### 0.2 Knowledge map: the order to study (not the syllabus order)

> The vertical line shows **reading order only**, not cause and effect. Real prerequisites are in the Part 1 table.

```text
① 4.2 Electrical quantities    Q → I → V → R → P
   │
   ▼
② 4.3 Circuits                 series / parallel / potential divider
   │
   ▼
③ 4.4 Safety                   fuse, earth wire, double insulation
   │
   ▼
④ 4.1 Magnetism                poles, field lines, soft iron vs steel
   │
   ▼
⑤ 4.5.3 Magnetic effect        right-hand grip rule
   │
   ▼
⑥ 4.5.4 Force on a conductor   left-hand rule
   │
   ▼
⑦ 4.5.5 d.c. motor             commutator
   │
   ▼
⑧ 4.5.1 Induction              right-hand rule
   │
   ├──> ⑨ 4.5.2 a.c. generator
   └──> ⑩ 4.5.6 Transformer ──> high-voltage transmission
```

**Cross-links (not drawn, to keep the map readable):**
- 4.1 soft iron → 4.5.6 transformer core
- 4.2.5 `P = IV` → 4.5.6 high-voltage transmission
- 4.2.2 current (moving charge) → 4.5.4 charged-particle beam (a magnetic force acts only on a moving charge)

**Four stages (in learning order):** ①②③ electrical basics → ④ magnetism → ⑤⑥⑦ current → field → force → motor → ⑧⑨⑩ changing field → induction → generator / transformer. (0.1's “five stages” follows the syllabus numbering 4.1–4.5; the two groupings do not conflict.)

**Three main threads:**

| Thread | From → to | Typical IGCSE question |
|---|---|---|
| **Electrical quantities** | Q → I → V → R → P → E | Calculations, units, graphs, experiments |
| **Electrical circuits** | series / parallel / potential divider | Find current, p.d. and resistance; explain brightness |
| **Electricity ↔ magnetism** | current → magnetic field; changing field → induced current | Hand rules, generator, motor, transformer |

### 0.3 Three everyday analogies (understanding only)

| Analogy | Physics quantity | One-line meaning |
|---|---|---|
| Water flow | current I | water per second = charge per second |
| Water pressure / pump | voltage V / e.m.f. | the pump gives energy per coulomb; components take energy away |
| Pipe width and length | resistance R | a narrower, longer pipe is harder to push water through |

> ⚠️ Analogies are only for intuition. In the exam, write the physics: “current is the rate of flow of charge”, not “current is like water”.

### 0.4 IGCSE command words and mark schemes

| Command word | What the examiner wants | Length |
|---|---|---|
| **State / Give** | a fact, directly | a word or one sentence |
| **Define** | a complete definition with the key physics | one sentence |
| **Describe** | say what happens | in order, no reason needed |
| **Explain** | say why it happens | use physics: because → so → therefore |
| **Calculate** | produce a numerical answer | formula → substitution → answer → unit |
| **Determine** | obtain a value from a graph/table/experiment | show the reading or calculation |
| **Suggest** | apply physics to a new situation | a sensible, physically correct answer |

**Mark-scheme symbols:**

| Symbol | Meaning | What to do |
|---|---|---|
| **M1** | method mark | correct formula, substitution or method |
| **A1** | accuracy mark | correct value, unit or direction |
| **B1** | independent mark | one correct physics statement |
| **any two from** | choose any two valid points | extra correct points usually do not hurt |
| **ecf** | error carried forward | a later correct method can still earn marks |
| **unit penalty** | marks lost for a missing/wrong unit | always write the unit |

**Calculation routine:**

```text
① formula → ② substitute → ③ calculate → ④ unit
```

**Explanation routine:**

```text
cause (because…) → mechanism (so…) → result (therefore…)
```

> 📌 IGCSE marking is point-based, not length-based. **A clear key phrase earns more than a long vague paragraph.**

### 0.5 IGCSE boundary: do not waste time on these

- 0625 does **not** require Coulomb’s law calculations, `E = V/d`, internal-resistance calculations, drift-velocity calculations or r.m.s. calculations.
- Lenz’s law, electromagnetic induction and transformer principles are required **qualitatively** (plus the stated equations); you do not need university-level derivations.
- The **underlying principles** in Appendix A are for understanding only. In the exam, use the syllabus statements in each section.
- If a question looks like A Level, ask: **does the 0625 syllabus actually require this formula?** Most of the time it only asks you to explain a phenomenon.

### 0.6 How to use this note (three passes)

| Pass | Focus on | Goal |
|---|---|---|
| **Pass 1: Understand** | **🧠 One-line idea** + **🏠 Everyday example** + **the knowledge points** | know what each section is about |
| **Pass 2: Practise** | **Part 2.6 examples + mark schemes** + **Part 5 answer templates** | turn knowledge into marks |
| **Pass 3: Connect** | **Part 2.7 knowledge connections** + **Part 4 traps** + **Part 7 self-check** | find gaps and build the whole picture |

**Quick finder:**

| I want to… | Go to |
|---|---|
| understand a concept | the “one-line idea” at the start of each section |
| see worked examples and marking | **Part 2.6** |
| connect ideas across the chapter | **Part 2.7** |
| revise equations | Part 3 |
| avoid common mistakes | Part 4 |
| practise Paper 4 wording | Part 5 |
| test myself before the exam | Part 7 |
| read the deeper physics (not examined) | Appendix A (skip on the first pass) |

> ✅ **IGCSE revision rule:** secure the fundamentals first, then tackle harder work. Explain definitions and phenomena clearly before chasing hard calculations.

---

## Part 1: Syllabus Structure

| No. | Content | Chinese | Study order | Hard prerequisite |
|-----|---------|---------|:-----------:|-------------------|
| 4.1 | Simple phenomena of magnetism | 简单磁现象 | ④ | — |
| 4.2 | Electrical quantities | 电学量 | ① | — |
| 4.2.1 | Electric charge | 电荷 | ① | — |
| 4.2.2 | Electric current | 电流 | ① | 4.2.1 |
| 4.2.3 | Electromotive force and potential difference | 电动势与电势差 | ① | 4.2.2 |
| 4.2.4 | Resistance | 电阻 | ① | 4.2.2, 4.2.3 |
| 4.2.5 | Electrical energy and electrical power | 电能与电功率 | ① | 4.2.2, 4.2.3 |
| 4.3 | Electric circuits | 电路 | ② | 4.2.4 |
| 4.3.1 | Circuit diagrams and circuit components | 电路图与元件 | ② | — |
| 4.3.2 | Series and parallel circuits | 串联与并联 | ② | 4.2.4 |
| 4.3.3 | Action and use of circuit components | 元件的作用 | ② | 4.2.4, 4.3.1 |
| 4.4 | Electrical safety | 用电安全 | ③ | 4.2.5, 4.3.2 |
| 4.5 | Electromagnetic effects | 电磁效应 | — | 4.1 |
| 4.5.1 | Electromagnetic induction | 电磁感应 | ⑧ | 4.1 |
| 4.5.2 | The a.c. generator | 交流发电机 | ⑨ | 4.5.1 |
| 4.5.3 | Magnetic effect of a current | 电流的磁效应 | ⑤ | 4.1, 4.2.2 |
| 4.5.4 | Force on a current-carrying conductor | 磁场对通电导体的力 | ⑥ | 4.5.3 |
| 4.5.5 | The d.c. motor | 直流电动机 | ⑦ | 4.5.4 |
| 4.5.6 | The transformer | 变压器 | ⑩ | 4.5.1, 4.2.5, 4.1 |

> **How to read this table:** rows stay in **syllabus order**, so any syllabus point can be looked up directly. The *Study order* column gives the reading sequence used in Part 2. A `—` in that column marks a heading, not a teaching unit. Rows that share a number are studied as one stage; inside 4.2, keep the 4.2.1 → 4.2.5 order.

---

## Part 2: Knowledge Points

> **This part is arranged in study order, not syllabus order.** Section numbers are still the syllabus numbers, so `4.5.3` appears before `4.5.1`. To look up a syllabus point, use the table in Part 1.

### 4.2 Electrical Quantities

- 4.2 answers five questions about charge: **how much** (Q), **how fast it flows** (I), **how much energy each coulomb carries or gives up** (e.m.f. and p.d.), **how hard the flow is** (R), and **how fast energy is transferred** (P).
- All the equations come from the definitions: `I = Q/t`, `V = W/Q`, `R = V/I`, `P = IV`, `E = IVt`.
- ⚠️ The **underlying-principles** material in this chapter goes beyond the syllabus and is for understanding only; in the exam, write the syllabus statements. Numbers marked "not required" will not be examined.

#### 4.2.1 Electric Charge

> 🧠 **One-line idea:** friction transfers **electrons**, not protons; like charges repel and unlike charges attract; electric field direction = force on a **positive charge**.
> 🏠 **Everyday examples:** a spark when taking off a jumper, a rubbed balloon sticking to a wall, an electroscope.
> 🔗 **Knowledge links:** moving charge is the 4.2.2 current; current creates a magnetic field (4.5.3); a changing magnetic field induces an electric field (4.5.1).

- Two types of charge: **positive** and **negative**.
- **Like charges repel, unlike charges attract**.
- A **neutral** object contains **equal amounts** of positive and negative charge — it is not "charge-free".
- **Charging by friction**: rub two insulators together (e.g. a plastic rod or balloon on a cloth); the rubbed object attracts small pieces of paper; an **electroscope** can detect the charge.
- **The mechanism**: only **negative charge (electrons)** is transferred; protons do not move.
  - Losing electrons → positive charge; gaining electrons → negative charge.
  - The two objects receive **equal and opposite** charges.
- **Conductor/insulator test**: connect a cell, a lamp and two leads with a gap; place the material across the gap. The lamp lights if the material is a conductor; it does not light if it is an insulator.
- **Electroscope**: bring a charged object near or touch it to the cap. If touched, charge is **transferred** and spreads to the stem and leaf; if only brought near, the electroscope's charge is **redistributed** (cap: opposite charge to the object; stem and leaf: same charge as the object). Like charges on the leaf repel, so it diverges. More charge → larger angle. Charging by contact gives the same sign; charging by induction gives the opposite sign.
- **Electron model**:
  - Conductors (copper, aluminium, graphite) have **free electrons** that can move;
  - Insulators (plastic, glass, dry wood) have electrons that are not free to move.
- Charge is measured in **coulombs (C)**.
- **Electric field**: a region in which an electric charge experiences a force.
- **Direction of an electric field**: the direction of the force on a **positive charge**.
- **Field patterns**:
  - around a point charge: radial;
  - around a charged conducting sphere: radial outside, like a point charge;
  - between two oppositely charged parallel conducting plates: **uniform field**, from the positive plate to the negative plate.
- The syllabus states that **end effects are not examined**.
- Field lines are **imaginary** and **never cross**.

> 🚀 **Skip this on the first pass.** IGCSE only needs the syllabus points above; for the deeper picture see **Appendix A.1**.

**Common traps**
- Friction transfers **electrons**, not protons.
- Electric field direction is defined by the force on a **positive** charge.
- An uncharged light object can be attracted by a charged object because of induced polarisation; attraction alone does not prove it has the opposite charge.

  - **Electric field strength `E` is a *vector* (1.1 S6) and is *not* calculated in 0625:** a field is a region where a charge experiences a force, and its direction is the direction of the force on a **positive** charge (4.2.1 item 9). The formula `E = F/Q` is **A-Level only** — it is not in the 0625 syllabus, so do not use it in an answer.

#### 4.2.2 Electric Current

> 🧠 **One-line idea:** current is **charge flowing per second** (`I = Q/t`); conventional current is + → −, while electrons drift − → + in a metal; an ammeter is connected **in series**.
> 🏠 **Everyday example:** water flowing through a pipe; 1 A means 1 C of charge passes each second.
> 🔗 **Knowledge links:** current comes from moving charge (4.2.1); a larger current gives a stronger magnetic field (4.5.3); fuses are chosen from the current (4.4).

- Electric current is related to the **flow of charge**.
- `I = Q / t`, unit ampere (A), 1 A = 1 C/s.
- **Ammeter**: connected **in series**; analogue and digital ammeters have different ranges. Choose a range larger than the expected current, as close to it as possible; read an analogue meter to half a division.
- **Electrical conduction in metals**: a metal already contains **free electrons** moving at high speed **at random**, so by themselves they carry **no net current**. Apply a p.d. and the resulting **electric field** pushes every electron the same way, adding a small **drift** on top of the random motion; that drift *is* the current.
  - Drift is very slow (≈ 0.1 mm/s), yet the lamp lights instantly: it is the **field** (and the energy it carries) that spreads at nearly the speed of light, not the electrons.
- **Conventional current**: from the **positive** terminal of the supply, through the external circuit, to the **negative** terminal.
- **Free electrons** actually flow in the **opposite** direction (from negative to positive).
- **Direct current (d.c.)**: current flows in one direction; **alternating current (a.c.)**: current repeatedly reverses direction.
- **Why a.c. behaves like this (the underlying reason):**
  - An **a.c. generator** is a coil spinning in a magnetic field. During one half-turn the left side of the coil moves upward through the field while the right side moves downward; half a turn later the two sides have swapped places, so the side that was cutting upward is now cutting downward. The induced e.m.f. therefore **reverses every half-turn** — alternating current is what a rotating coil produces naturally, not a design choice. *(The a.c. generator itself is Supplement 4.5.2; this paragraph is the “why”.)*
  - **Why the graph is a smooth sine, not a square wave:** the *rate* at which the sides cut the field lines changes continuously — greatest when the coil plane is **parallel** to the field (sides moving straight across the lines), zero when the coil plane is **perpendicular** (sides moving along the lines). A greater rate of cutting gives a greater e.m.f., so the e.m.f. rises and falls smoothly and passes through zero twice per turn. *(4.5.1 Core 3 — factors affecting the magnitude of an induced e.m.f.)*
  - **Why 50 Hz:** the frequency is fixed by the rotation speed (and the number of pole pairs) — 50 Hz means 50 complete turns every second, so the direction reverses 100 times a second.
  - **Why the grid uses a.c. and not d.c.:** a transformer works only when the current in the primary is **changing** — a steady d.c. gives a steady magnetic field and induces no e.m.f. at all. a.c. therefore makes transformers possible, transformers make high-voltage transmission possible, and **high-voltage transmission wastes less energy in the cables** (Core 4.5.6 items 4–5). *(The transformer principle and the `P = I²R` loss calculation are Supplement 4.5.6 items 6 and 8.)*
  - **Common misconception:** in a.c. the electrons do **not** travel from the power station to the house. At 50 Hz they only vibrate back and forth by a fraction of a micrometre (≈0.2 µm for 1 mm² copper carrying 1 A); the **energy** is carried by the electromagnetic field, not by electrons making the journey.
- **A microscopic view — two layers of electron motion:**
  - Every free electron in the wire is (i) moving **randomly** in all directions at about 10⁶ m/s and (ii) **drifting** along the wire at about 10⁻⁴ m/s. Random motion gives **no net current** — only the drift carries charge. The two speeds differ by about **10¹⁰**, so “switching on” hardly disturbs the random motion at all.
  - **Direction of motion — the only real difference:** in **d.c.** the drift keeps the **same direction**, so each electron's net displacement keeps growing one way (≈0.07 mm every second); in **a.c.** the drift **reverses every half-cycle** (100 times a second at 50 Hz), so an electron only shuffles back and forth through ≈0.2 µm and its **net displacement is zero**.

```text
d.c. — direction only (not to scale); left → right is TIME, not position

conventional current   ────────────────►
electron drift         ◄────────────────
                       every electron drifts the same way all the time

a.c. (50 Hz) — direction only; left → right is TIME, not position

                       0–0.01 s        0.01–0.02 s     0.02–0.03 s
conventional current   ────►           ◄────           ────►
electron drift         ◄────           ────►           ◄────
reversal at                 ↑               ↑               ↑
                       (at every zero crossing — every 0.01 s)
```

  - **Why energy flows one way even though the electrons only shake:** across a resistor the p.d. and the current **reverse together**, so the instantaneous power `P = VI` is **always positive** — two minus signs make a plus. Energy therefore flows from the supply into the load during *both* halves of the cycle. *(Charges shaking ≠ energy shaking.)*
  - **Two consequences that only make sense at this level:** (i) a transformer responds only to a **changing** current — a steady d.c. gives a steady field, so the flux linking the secondary never changes and no e.m.f. is induced; (ii) a filament lamp does **not** appear to flicker at 50 Hz, because the filament cannot cool down within the 10 ms of one half-cycle.
  - *(These are reasoning aids. The examined statement is 4.2.2 Core 4 — know the difference between a.c. and d.c.)*
  - **λ (wavelength) does not belong here — for either d.c. or a.c.:**
    - **d.c.** has **no repeating cycle** at all, so it has **no period and no wavelength**;
    - **a.c.** repeats in **time**, which gives it a **period `T`** (and `f = 1/T`), but the current in a wire is not a travelling wave, so **λ is not used** for it;
    - **λ** is the **distance** between neighbouring crests of a **wave** (Topic 3), in metres. Watch out: on a displacement–**time** graph the mark for “one full cycle” looks exactly like the λ mark on a displacement–**distance** graph — same picture, different quantity (time vs distance).
  - **Reading the a.c. waveform** (the graph of current or e.m.f. against time):
    - **amplitude `A`** (also written `I₀` or `V₀`): the maximum value measured from the zero line — the height of a peak. A symmetrical a.c. supply has the same amplitude in both directions;
    - **peak** = **crest** (波峰): the maximum value in one direction; **trough** (波谷): the maximum in the opposite direction — for a symmetrical supply the two are the same size;
    - **zero**: the instant the current changes direction — the graph crosses the axis and the current is momentarily zero;
    - **period `T`**: the time for one complete cycle; **frequency `f = 1/T`**. At 50 Hz, `T = 1/50 = 0.02 s`: every 0.02 s there is **one peak, one trough and two zeros**, and the direction reverses at each zero.
    - *(Sketching/reading these graphs and linking peaks, troughs and zeros to the coil position is Supplement 4.5.2 item 2.)*

![a.c.: the current reverses every half cycle](images/topic4_ac_current.png)

> Figure: the current reverses direction every half cycle; red and blue show the two opposite directions.
> **Image labels (Chinese → English):** 前半周期 = first half-cycle; 后半周期 = second half-cycle; 电流表 = ammeter; 灯 = lamp; a.c. 电源 = a.c. supply; 方向反转 = direction reverses; 又反向 = reverses again.

- At a junction, the current entering equals the current leaving (conservation of charge).

> 🚀 **Skip this on the first pass.** IGCSE only needs the syllabus points above; for the deeper picture see **Appendix A.3**.

**Common traps**
- Conventional current and electron flow are in opposite directions.
- Electrons do not travel at the speed of light; the **field/energy** does.
- An ammeter must be in series; connecting it in parallel can short-circuit the supply.
- Current is the **rate of flow of charge**, not the amount of charge; it is not "used up".

#### 4.2.3 Electromotive Force and Potential Difference

> 🧠 **One-line idea:** voltage is **energy transferred per coulomb**; the source gives energy (**e.m.f.**) and a component transfers it away (**p.d.**); a voltmeter is connected **in parallel**.
> 🏠 **Everyday analogy:** a battery is a pump; a lamp is a turbine that takes energy from the flow.
> 🔗 **Knowledge links:** `V = IR` (4.2.4), `P = IV` (4.2.5), p.d. sharing in series (4.3.2) and the transformer voltage ratio (4.5.6) all use voltage.
>
> 📌 **Terminology:** p.d. is often called “voltage”; in this chapter they mean the same quantity.

- **e.m.f.**: the electrical work done by a source in moving **unit charge** around a **complete circuit**; measured in **volts (V)**.
- **p.d.**: the work done by **unit charge** as it passes through a **component**; measured in **volts (V)**.
- **Voltmeter**: connected **in parallel** across the component or supply; analogue and digital voltmeters have different ranges. Choose a range larger than the expected p.d.; read an analogue meter to half a division.
- `E = W / Q` (e.m.f.)
- `V = W / Q` (p.d.)
- In a resistor: `V = I R` (link to 4.2.4).
- ⚠️ **Symbol alert:** `E` carries three meanings in this chapter — **e.m.f.** (`E = W/Q`), **electrical energy** (`E = IVt`) and **electric field strength** (`E = F/Q`, Appendix A.1). Read the context, and in your answers write the quantity name next to the symbol.

> 🚀 **Skip this on the first pass.** IGCSE only needs the syllabus points above; for the deeper picture see **Appendix A.4**.

**Common traps**
- Both are "work per unit charge" in volts, but e.m.f. refers to the **source/complete circuit** and p.d. refers to a **component**.
- e.m.f. is **not** a force; it is energy per unit charge.
- Terminal p.d. is **less than** e.m.f. when current flows (internal resistance; extension — no calculation required); they are equal only at open circuit.
- e.m.f. is measured when **no current** flows (open circuit, high-resistance voltmeter).
- A voltmeter is connected in parallel, never in series.

#### 4.2.4 Resistance

> 🧠 **One-line idea:** resistance is **how difficult it is for current to flow** (`R = V/I`); a longer wire has more resistance and a thicker wire has less; a hot filament has more resistance.
> 🏠 **Everyday examples:** a narrow pipe is harder to push water through; the heating element of a kettle has significant resistance and gets hot.
> 🔗 **Knowledge links:** series/parallel resistance (4.3.2); thermistors, LDRs and potential dividers (4.3.3); `P = I²R` (4.2.5); cable losses (4.5.6).

- `R = V / I`, unit **ohm (Ω)**.
- **Experiment to determine resistance**:
  - ammeter in series with the resistor; voltmeter in parallel across it;
  - use a variable resistor to obtain several pairs of V and I;
  - calculate `R = V / I` for each pair.
- **Qualitative relationship for a metallic wire**:
  - the longer the wire, the greater the resistance;
  - the greater the cross-sectional area, the smaller the resistance.
- **Quantitative relationships (syllabus item 5)**: for a uniform metallic conductor, `R ∝ L` and `R ∝ 1/A` — you must be able to **calculate**: double the length → double the resistance; double the cross-sectional area → half the resistance.
- **Ohm's law**: for a metallic conductor at **constant temperature**, the current is **proportional** to the p.d. (so `R` is constant).
- **I–V graphs**:
  - **fixed resistor**: a straight line through the origin (constant resistance);
  - **filament lamp**: a curve; as current and temperature increase, resistance increases and the curve flattens;
  - **diode**: negligible current in reverse; in forward direction it conducts only after a certain voltage.

> 🚀 **Skip this on the first pass.** IGCSE only needs the syllabus points above; for the deeper picture see **Appendix A.5**.

**Common traps**
- Resistance is not the same as **resistivity** (extension): R depends on the object's dimensions, ρ is a material property.
- `R = V/I` is the **definition** of resistance, but filament lamps and diodes are **non-ohmic**; their I–V graphs are not straight lines.
- `V = IR` is **not** a statement of Ohm's law: it is the definition of resistance rearranged, and it applies to any component at any instant.
- Ohm's law is: for a metallic conductor at **constant temperature**, the current is **proportional** to the p.d. (`I ∝ V`, so `R` is constant).
- **Why the old wording is wrong:** a filament lamp still satisfies `V = IR` at any instant (with its instantaneous `R`); what fails is Ohm's law, because `R` is not constant.
- In reverse, a diode has **negligible (almost zero) current**; do not call it a perfect insulator.
- For a metal, resistance **increases** with temperature; for an NTC thermistor it **decreases**.
- Do not swap the ammeter and voltmeter connections.
- Axis convention: exam questions may plot either **I against V** or **V against I**. If I is on the vertical axis (I–V graph), the filament curve **flattens**; on a V–I graph it **steepens**. `R = V/I` is the ratio of the coordinates at one point, not the slope — this matters for curved (non-ohmic) graphs; for an ohmic straight line through the origin, the V–I gradient does equal R.

#### 4.2.5 Electrical Energy and Electrical Power

> 🧠 **One-line idea:** power is **energy transferred per second** (`P = IV`); energy is **power × time** (`E = IVt`); electricity bills use **kWh**.
> 🏠 **Everyday example:** a 2 kW kettle used for 1 hour transfers 2 kWh of energy; the “unit” on a bill is 1 kWh.
> 🔗 **Knowledge links:** use `I = P/V` to choose a fuse (4.4); use `P = I²R` to explain why high-voltage transmission reduces cable heating (4.5.6).

- Circuits transfer energy from a source (cell or mains supply) to components and then to the surroundings.
- Power: `P = I V`, unit **watt (W)**.
- Energy: `E = I V t`, unit **joule (J)**.
- **Kilowatt-hour (kWh)**: a practical unit of energy; `1 kWh = 3.6 × 10⁶ J`.
- **Definition**: the energy transferred by a 1 kW appliance operating for 1 hour (`1 kWh = 1000 W × 3600 s = 3.6 × 10⁶ J`).
- Cost: `cost = energy used in kWh × price per kWh`.

> 🚀 **Skip this on the first pass.** IGCSE only needs the syllabus points above; for the deeper picture see **Appendix A.6**.

**Common traps**
- For kWh calculations use power in **kW** and time in **hours**; for joules use W and s.
- 1 kWh is 3.6 × 10⁶ J, not 1 J.
- In `P = IV`, V is the p.d. **across that component**.
- Power and energy are different: W is a rate, J and kWh are amounts.
- **`P = V²/R` — which `V`?** `V` must be the p.d. **across that particular resistor**, not the supply p.d. — unless the two happen to be equal.
  - **Series:** the supply p.d. is **shared**, so using it overstates `P`. Example: 12 V across two 6 Ω resistors in series → total 12 Ω → `I = 1 A`; each resistor has only 6 V across it, so `P = 6²/6 = 6 W`. Using 12 V would give `12²/6 = 24 W` — **four times too big**.
  - **Parallel:** each branch *does* have the **full supply p.d.** across it, so there `V` = supply p.d. is correct for that branch.
  - **Safer route:** if you know the current through the resistor, use `P = I²R` — in a series branch that current is the same everywhere, so there is no ambiguity.
  - *(For 0625: `P = I²R` is required by Supplement 4.5.6 item 8; `P = V²/R` does not appear in the syllabus at all — it is the same equation rearranged, so use it only when it helps.)*

---

### 4.3 Electric Circuits

#### 4.3.1 Circuit Diagrams and Circuit Components

> 🧠 **One-line idea:** learn the symbols and what each component does; ammeter in series, voltmeter in parallel; thermistor and LDR resistances **decrease** as temperature/light intensity increases.
> 🏠 **Everyday examples:** dimmer switches, automatic street lights, thermostat-controlled appliances.
> 🔗 **Knowledge links:** thermistors/LDRs in a potential divider (4.3.3); relays are electromagnetic switches (4.5.3); motors transfer electrical energy to kinetic energy (4.5.5).

**Recognise the symbols and know how the components behave**
| Component | Behaviour |
|---|---|
| cell / battery | source of e.m.f. |
| d.c. power supply (long line = +, short line = −) | steady d.c. source |
| a.c. power supply | a.c. source |
| generator | source of e.m.f. |
| switch | opens or closes the circuit |
| junction of conductors | where wires join (shown by a dot) |
| earth / ground | reference point; also the safety connection |
| fixed resistor | fixed resistance |
| variable resistor | resistance can be varied |
| potential divider | two resistors in series; tapped output voltage |
| heater | electrical energy → internal energy |
| thermistor (NTC only) | resistance **decreases** as temperature increases — **NTC**: heating releases more **charge carriers**, so the resistance falls |
| LDR (light-dependent resistor) | resistance **decreases** as light intensity increases |
| lamp | electrical energy → light/heat; filament is non-ohmic |
| motor | electrical energy → kinetic energy |
| bell | electrical energy → sound |
| ammeter | measures current; connected **in series** |
| voltmeter | measures p.d.; connected **in parallel** |
| magnetising coil | produces a magnetic field when current flows |
| transformer | changes an alternating voltage |
| fuse | melts when current is too large |
| relay coil | electromagnetic switch |

> 📌 The official list of symbols is **0625 syllabus p.49 “Electrical symbols”** — compare drawings with that page. Publishers differ in stroke details (e.g. how the fuse line and the transformer coils are drawn); if a paper shows a symbol, recognise it from that page rather than from one textbook.
- **Diode**: allows current in one direction only.
- **LED**: a diode that emits light when conducting.

![Standard circuit symbols](images/topic4_circuit_symbols_en.svg)

> Figure: standard circuit symbols (top) and additional symbols (bottom); the long line of a cell is the positive terminal.

**For understanding only — not examined: why an LDR's resistance falls in light**
- An LDR is a semiconductor device (e.g. cadmium sulfide). In darkness there are few free charge carriers, so the resistance is high. When light falls on it, photons give energy to bound electrons, exciting them into the conduction band; this increases the number of charge carriers, so the resistance decreases.
- Typical orders of magnitude: several MΩ in the dark, a few hundred Ω in bright light (orders of magnitude only — do not memorise values).
- Common use: an LDR in a potential divider converts a change in light intensity into a change in voltage (street lights, light-operated switches, burglar alarms). If the output is taken across the LDR: dim light → high LDR resistance → larger share of the p.d.; bright light → smaller share.
- The syllabus only requires: **resistance decreases as light intensity increases**; the mechanism and values above are not examined.

> ⚠️ The **mechanism** above is not examined, but the **potential-divider application** (LDR/thermistor) is examinable in 4.3.3.

**Common traps**
- Thermistor is **NTC**: temperature ↑ → resistance ↓; LDR: light ↑ → resistance ↓.
- A diode conducts in one direction only.
- A relay is an **electromagnetic switch** worked by an electromagnet from a **separate** small-current circuit, not an ordinary switch (details in **4.5.3**).

    - **What a relay is for:** a relay is an **electromagnetic switch** — a small current in one circuit switches a large current in a **different** circuit, and the two circuits are **not joined by any wire**. Use it when the part that *decides* cannot carry the load: a 5 V sensor or a dashboard button cannot carry the ~100 A of a car starter motor, and a thermostat should not sit at 230 V.
    - **How it is used — two separate circuits:**
      - **Step 1 · control circuit:** a small current is switched on through the **coil**.
      - **Step 2 · magnetise:** the **soft-iron core** becomes an **electromagnet**.
      - **Step 3 · attract:** it pulls the **armature** — a hinged iron bar that carries the contacts.
      - **Step 4 · switch the load:** as the armature moves, the **contacts close** (or open) → the **load circuit** is switched on (or off).
      - **Step 5 · release:** switch off the small current → the core loses its magnetism → a **spring** pulls the armature back → the contacts open again.
    - **Why not an ordinary switch:** **isolation** (the switch/sensor side stays at a safe low voltage), **current gain** (a few mA in the coil controls many A in the load), **automatic control** (a sensor, thermostat or timer does the switching), and **one signal can switch several contacts** at once.
    - **Examples of application** (4.5.3 asks for these): car starter motor and headlights; a room thermostat switching the boiler and pump; washing-machine, oven and immersion-heater elements; industrial motor control panels; burglar- and car-alarm sirens; electric door locks.
    - Contacts that are open when the coil is off are **normally open**, so if the control circuit fails the load stays off. *(understanding only)*

#### 4.3.2 Series and Parallel Circuits

> 🧠 **One-line idea:** **series = one path**: current is the same, p.d.s add and resistances add. **Parallel = many paths**: p.d. is the same, currents add and total resistance is less than any branch.
> 🏠 **Everyday examples:** household lamps are in parallel; a string of series fairy lights goes out if one lamp fails.
> 🔗 **Knowledge links:** the rules follow from `R = V/I` (4.2.4) and conservation of charge/energy; a potential divider is an application of series p.d. sharing (4.3.3).

- In a series circuit the **current is the same at every point**.
- Sources in series: the combined e.m.f. is the sum of the individual e.m.f.s **when they are connected in the same direction**; a reversed cell subtracts from the total.
- Resistors in series: `R = R₁ + R₂ + …`
- In series, the **total p.d. = sum of the individual p.d.s**.
- In parallel, the **p.d. across each branch is the same**.
- In a parallel circuit, the **current from the source is larger than the current in each branch**.
- The combined resistance of two resistors in parallel is **less than the resistance of either resistor**.
- For two resistors in parallel: `1/R = 1/R₁ + 1/R₂`.
- After adding the reciprocals you must **invert** to get `R`; the answer is in Ω, not Ω⁻¹.
- Example: two 6 Ω resistors in parallel → `1/R = 1/6 + 1/6 = 1/3` → `R = 3 Ω` (less than 6 Ω).
- Example: 4 Ω ∥ 6 Ω → `1/R = 1/4 + 1/6 = 5/12` → `R = 12/5 = 2.4 Ω` (less than 4 Ω).
- Shortcut: two **equal** resistors in parallel give **half** the resistance; `R = R₁R₂/(R₁+R₂)` also gives the answer in one step.
- Trap: stopping at `1/R = 1/3` and writing `R = 0.33 Ω` — the final inversion is missing.
- **Advantages of connecting lamps in parallel**: each lamp receives the full supply p.d.; if one lamp fails, the others continue to work; lamps can be switched independently.
- At a junction, the **sum of currents entering = sum of currents leaving**.
- Construct and use series and parallel circuits.

**Common traps**
- Series: current is the same, p.d. is shared. Parallel: p.d. is the same, current is shared.
- The combined resistance in parallel is **smaller** than either resistor, not the sum.
- The source current in a parallel circuit is larger than any single branch current, while the branch p.d.s are equal.

#### 4.3.3 Action and Use of Circuit Components

> 🧠 **One-line idea:** a potential divider divides the supply p.d. in the ratio of the resistances: `V₁/V₂ = R₁/R₂`; a thermistor or LDR in a divider converts a change in temperature or light into a change in voltage.
> 🏠 **Everyday examples:** volume controls, automatic street lights, temperature alarms.
> 🔗 **Knowledge links:** potential divider = series p.d. sharing (4.3.2) + sensors (4.3.1); safety circuits also use current limiting and voltage division.

- For a constant current, the p.d. across a conductor increases as its resistance increases (`V = IR`).
- **Variable potential divider**: a variable resistor connected as a three-terminal device. The **sliding contact** divides the resistance track into two parts, R₁ (input end to slider) and R₂ (slider to the other end); the output is taken across one part. Moving the slider changes the ratio `R₁/R₂`, so the output p.d. `V_out = V_supply × R₂/(R₁ + R₂)` changes **continuously** (shown for output across R₂; if the output is across R₁, swap R₁ and R₂).
- **Potential divider equation**: `R₁ / R₂ = V₁ / V₂`.
- **Sensor divider**: if the thermistor is `R₂`, temperature ↑ → `R₂` ↓ → `V_out` ↓. If the LDR is `R₂`, light ↑ → `R₂` ↓ → `V_out` ↓. Swapping the positions reverses the response.

**Common traps**
- The voltage ratio follows the **resistance ratio**, not simply the length ratio (unless the resistance wire is uniform).
- The output of a potential divider changes when a load is connected across it.

---

### 4.4 Electrical Safety

> 🧠 **One-line idea:** safety has three jobs: **prevent excess current (fuse)**, **prevent electric shock from a fault (earth / double insulation)** and **make sure the appliance is isolated from the high potential when switched off (switch in the live wire)**.
> 🏠 **Everyday examples:** three-pin plugs, fuses, residual-current devices, earthed metal cases.
> 🔗 **Knowledge links:** `I = P/V` for fuse choice (4.2.5); `P = I²R` explains cable heating (4.2.5); transformers and high-voltage transmission (4.5.6).

- **Hazards**:
  - damaged insulation;
  - overheating cables;
  - damp conditions;
  - excess current from overloading plugs, extension leads, single and multiple sockets on a mains supply.

**How to write each hazard on the exam paper** — every answer is **cause → consequence**, one or two sentences:

- **Damaged insulation:** the **live wire is exposed**, so a person touching it receives an **electric shock**; two exposed wires may touch and cause a **short circuit** or a **fire**.
- **Overheating cables:** the **insulation melts**, so the wires can touch (**short circuit**) or the cable **catches fire**.
- **Damp conditions:** water **lowers the resistance of the body**, so at the same voltage a **larger current** flows through the person and the **shock is more dangerous**.
- **Overloading** (extra plugs, extension leads, sockets): too many appliances draw an **excess current**, so the **cable overheats**, the insulation melts and may **start a fire**.
- Marking: “it is dangerous” scores **nothing** — the mark is for the **consequence** (shock / short circuit / fire).

- **Mains circuit**:
  - **live (line)** wire: at a high potential;
  - **neutral** wire: near earth potential;
  - **earth** wire: safety connection.
- A **switch must be connected to the live wire** so that the appliance is isolated when switched off.
- **Explain why:** the **live** wire is at a high potential and the **neutral** is near earth potential. If the switch were in the neutral wire, switching off would leave the appliance still joined to the live wire; anyone touching it would then complete the path live → body → earth and receive a shock.
- **Fuse**: melts when the current is too large; its rating should be **slightly greater** than the normal operating current.
- **Why it melts:** too large a current heats the thin fuse wire (`P = I²R`); when the wire reaches its melting point it melts and breaks the circuit.
- The fuse must also be in the **live** wire, for the same reason as the switch: once it has melted, the appliance is isolated from the high potential.
- **Trip switch**: switches off the circuit when there is excess current or a fault; it can be reset.
- **How it works:** the excess current makes an **electromagnet** strong enough to release a spring-loaded contact, so the circuit is broken quickly; unlike a fuse, no part is replaced — it is simply reset.
- The trip-switch setting should be slightly above the normal operating current but below the rating of the cable it protects.
- **Choosing a fuse rating:** find the working current with `P = IV` (`I = P/V`), then choose a fuse rated **slightly above** that current (working 2.6 A → 3 A fuse), so normal use does not melt it but a fault does.
- **Casing safety**:
  - a metal casing must be **earthed**;
  - or the appliance is **double-insulated**, with an insulating casing, so no earth connection is needed.
  - **Why earthing works:** if the insulation fails, the metal casing becomes live; a person touching it would complete a path through the body to earth. The earth wire holds the casing at **earth potential** (so there is no p.d. across the person) and lets a large current flow to earth, which melts the fuse or trips the switch.
  - **Why double insulation is enough:** a second insulating layer means a single fault cannot make the outer casing live, so the casing never becomes a shock hazard and no earth wire is needed.
- For a double-insulated appliance with no earth wire, the fuse still protects the circuit and cabling.

**Common traps**
- Both the switch and the fuse are connected to the **live** wire, not the neutral.
- The earth wire carries current only in a fault; it is not a normal current path.
- Never replace a fuse with copper wire or foil.
- Damp conditions lower the resistance of the human body, increasing the danger.

---

### 4.1 Simple Phenomena of Magnetism

> 🧠 **One-line idea:** Magnets have N and S poles; like poles repel and unlike poles attract; field direction is the direction of the force on a **N pole**; **soft iron is for electromagnet cores and steel is for permanent magnets**.
> 🏠 **Everyday examples:** fridge magnets, compasses, door catches, electromagnetic cranes.
> 🔗 **Knowledge links:** 4.1 fields → 4.5.3 current creates a field → 4.5.4 force on a current → 4.5.5 motor; soft iron is also used in the 4.5.6 transformer core.

- Magnetic poles: **north (N)** and **south (S)**; **like poles repel, unlike poles attract**.
- Magnets attract **magnetic materials** (iron, steel, nickel, cobalt); they do not attract non-magnetic materials such as copper, aluminium, plastic, glass and wood.
- **Induced magnetism**: a magnetic material placed near a magnet becomes magnetised; the end nearest the magnet acquires the **opposite polarity**.
- **Temporary vs permanent magnets**:
  - **Soft iron**: easily magnetised and easily demagnetised → used for **electromagnet cores**.
  - **Steel**: harder to magnetise but retains magnetism → used for **permanent magnets**.
- **Magnetic field**: a region in which a magnetic pole experiences a force.
- **Direction of a magnetic field** at a point: the direction of the force on the **N pole** placed at that point.
- **Field lines around a bar magnet**: outside the magnet they go from **N to S**; inside they go from S to N; field lines **never cross**.
- The **spacing** of field lines represents the relative strength of the field: closer lines = stronger field.
- **Plotting**: iron filings show the pattern; a **plotting compass** shows the direction.
- **Iron filings:** lay a sheet of paper over the magnet, sprinkle iron filings thinly and tap gently — each filing becomes an induced magnet and lines up along the field, showing the pattern.
- **Plotting compass:** mark where the N pole points, move the compass so that its S pole sits on the mark, mark the next N-pole position, and repeat to trace one field line; draw the arrow from N to S.
- **Uses**:
  - Permanent magnets: compasses, permanent magnets in loudspeakers, door catches, fridge magnets.
  - Electromagnets: cranes, relays, motors, generators, loudspeaker coils.
- Magnetic forces are due to **interactions between magnetic fields**.
- Each magnet brings its own field, and where the two fields overlap they **add**: between two like poles the two fields point in opposite directions there, so they oppose each other → repulsion; between unlike poles they point the same way and reinforce → attraction.

**Common traps**
- Field lines are **imaginary** and never cross.
- Magnets attract magnetic materials, not all metals (copper and aluminium are not attracted).
- Soft iron is used for electromagnet cores, not permanent magnets; steel is used for permanent magnets.
- The induced pole nearest the magnet is **opposite** to the magnet's pole.

---

### 4.5 Electromagnetic Effects

This section is arranged in cause-and-effect order: a current creates a magnetic field (4.5.3); a current in a magnetic field experiences a force (4.5.4); that force turns a motor (4.5.5). Then reverse the arrow: a changing field induces an e.m.f. (4.5.1), which is the principle of the generator (4.5.2) and the transformer (4.5.6).

#### 4.5.3 Magnetic Effect of a Current

> 🧠 **One-line idea:** a current always has a magnetic field; around a straight wire the field is a set of concentric circles, and a solenoid behaves like a bar magnet; use the **right-hand grip rule** for direction.
> 🏠 **Everyday examples:** electromagnetic cranes, relays, loudspeakers, electromagnetic door locks.
> 🔗 **Knowledge links:** 4.1 magnetism → 4.5.3 current creates magnetism → 4.5.4 force on a current → 4.5.5 motor.

- **Straight wire**: the field lines are **concentric circles**; direction given by the **right-hand grip rule** (thumb = current, fingers = field).
- **Solenoid**: the field outside is like that of a bar magnet; inside it is strong and fairly uniform; polarity found with the right-hand grip rule (fingers = current, thumb = N pole).
- Experiments: iron filings and plotting compasses to show the pattern and direction.
- **Uses**: **relays** and **loudspeakers**.
  - Relay: an electromagnet attracts an armature to make or break another circuit.
    - **What a relay is for:** a relay is an **electromagnetic switch** — a small current in one circuit switches a large current in a **different** circuit, and the two circuits are **not joined by any wire**. Use it when the part that *decides* cannot carry the load: a 5 V sensor or a dashboard button cannot carry the ~100 A of a car starter motor, and a thermostat should not sit at 230 V.
    - **How it is used — two separate circuits:**
      - **Step 1 · control circuit:** a small current is switched on through the **coil**.
      - **Step 2 · magnetise:** the **soft-iron core** becomes an **electromagnet**.
      - **Step 3 · attract:** it pulls the **armature** — a hinged iron bar that carries the contacts.
      - **Step 4 · switch the load:** as the armature moves, the **contacts close** (or open) → the **load circuit** is switched on (or off).
      - **Step 5 · release:** switch off the small current → the core loses its magnetism → a **spring** pulls the armature back → the contacts open again.
    - **Why not an ordinary switch:** **isolation** (the switch/sensor side stays at a safe low voltage), **current gain** (a few mA in the coil controls many A in the load), **automatic control** (a sensor, thermostat or timer does the switching), and **one signal can switch several contacts** at once.
    - **Examples of application** (4.5.3 asks for these): car starter motor and headlights; a room thermostat switching the boiler and pump; washing-machine, oven and immersion-heater elements; industrial motor control panels; burglar- and car-alarm sirens; electric door locks.
    - Contacts that are open when the coil is off are **normally open**, so if the control circuit fails the load stays off. *(understanding only)*
  - Loudspeaker: the current-carrying coil experiences a force in the permanent magnet's field, making the cone vibrate.
  - **Why it makes sound:** the current is **alternating**, so it reverses every half cycle → the force on the coil reverses → the coil and the cone fixed to it are pushed in and out → the air vibrates → a sound wave of the same frequency as the a.c. is produced.
- For a **straight wire**, the field is stronger closer to the wire and is increased by a larger current.
- For a **solenoid**, the field is increased by a larger current, more turns and a soft-iron core.
- Reversing the current reverses the field direction.

**Common traps**
- The field around a straight wire is circular, not a set of lines from N to S.
- Inside a solenoid the field direction is opposite to the field outside at the sides (the field lines form closed loops).
- A loudspeaker uses the **force on a current-carrying conductor** (motor effect).

#### 4.5.4 Force on a Current-Carrying Conductor

> 🧠 **One-line idea:** a current-carrying conductor in a magnetic field experiences a force (the motor effect); the direction is given by **Fleming’s left-hand rule**.
> 🏠 **Everyday examples:** electric motors, the cone of a loudspeaker.
> 🔗 **Knowledge links:** 4.5.3 creates the field → 4.5.4 gives the force → 4.5.5 uses it in a motor; a loudspeaker uses both steps.

- A current-carrying conductor in a magnetic field experiences a **force** (motor effect).
- Experiment: a wire between magnet poles moves when current flows; reversing either the current or the field reverses the force.
- The force is maximum when the conductor is **perpendicular** to the field and zero when it is **parallel** to the field.
- **Fleming's left-hand rule**: first finger = field, second finger = current, thumb = force.
- For a beam of **charged particles**, use the left-hand rule with the direction of **conventional current**. For a negative charge, conventional current is opposite to its velocity; apply the rule once with that direction. (Equivalently, find the force on a positive charge moving the same way, then reverse it.)

> **Quick check:** A wire carries conventional current to the right in a field pointing into the page. By Fleming's left-hand rule, the force is **upwards**. Reverse the current → force downwards; reverse the field → force downwards; reverse both → force upwards.

**Common traps**
- Left-hand rule → motor/force; right-hand rule → generator/induced current.
- Reversing one of current/field reverses the force; reversing both leaves the force direction unchanged.

#### 4.5.5 The d.c. Motor

> 🧠 **One-line idea:** a current-carrying coil in a magnetic field experiences a turning effect; a **split-ring commutator** reverses the current every half-turn so the coil keeps rotating in the same direction.
> 🏠 **Everyday examples:** toy motors, electric fans, electric car windows.
> 🔗 **Knowledge links:** 4.5.3 current creates a field + 4.5.4 force on a current; the three ways to increase the turning effect match the ways to strengthen an electromagnet.

- A current-carrying coil in a magnetic field may experience a **turning effect**.
- The two sides of the coil carry current in opposite directions, so the forces on them are in opposite directions; this pair of forces makes the coil turn.
- The turning effect is increased by: **more turns on the coil, a larger current, a stronger magnetic field**.
- Construction: coil + magnets + **split-ring commutator** + brushes.
- The commutator reverses the current in the coil every half-turn, so the coil continues to rotate in the same direction.
- The **brushes** press against the commutator and make sliding contact, so the rotating coil is connected to the external circuit.

![Equal and opposite forces on the two sides of the coil form a couple, so the coil turns (split-ring commutator not shown)](images/topic4_motor_couple.png)

**Common traps**
- The commutator reverses the **current in the coil**, not the magnetic field.
- Without a commutator, the coil would oscillate about its equilibrium position.

#### 4.5.1 Electromagnetic Induction

> 🧠 **One-line idea:** an e.m.f. is induced only when a conductor **cuts magnetic field lines** or when the **magnetic flux through a coil changes**; the induced current **opposes the change** (Lenz’s law).
> 🏠 **Everyday examples:** hand generators, bicycle dynamos, wireless charging (extension).
> 🔗 **Knowledge links:** 4.1 magnetic fields (a changing field is what induces the e.m.f.); induction is the basis of the 4.5.2 generator and the 4.5.6 transformer.

- An e.m.f. is induced in a conductor when it **moves across a magnetic field** (cuts field lines) or when the **magnetic field linking it changes**.
- **Magnetic flux**: the total number of magnetic field lines passing through a given area; the flux through a coil changes when the field strength, the area or the angle of the coil changes.
- Experiment: moving a magnet into or out of a coil causes a galvanometer to deflect; alternatively, move a wire between the poles of a magnet.
- **Factors affecting the magnitude of the induced e.m.f.**: speed of movement, strength of the magnetic field, number of turns on the coil, area of the coil.
- **Lenz's law**: the direction of the induced e.m.f./current **opposes the change** that causes it.
- **Fleming's right-hand rule** (generator): thumb = motion, first finger = field, second finger = induced current.

**Common traps**
- No induced e.m.f. if the field is not changing and the conductor is not cutting field lines.
- The direction of the induced current is found from "opposing the change", not arbitrarily.
- Right-hand rule is for **generators/induced current**; do not confuse it with the left-hand rule for motors.

#### 4.5.2 The a.c. Generator

> 🧠 **One-line idea:** a coil rotating in a magnetic field has an induced e.m.f. that changes size and direction periodically; in the rotating-coil type, **slip rings** give an alternating output.
> 🏠 **Everyday examples:** bicycle dynamo, hand generator, power-station generator.
> 🔗 **Knowledge links:** 4.5.1 electromagnetic induction; the e.m.f.–time graph is a wave, linking to Topic 3 (waves).

- **Rotating-coil generator**: a coil rotates between the poles of a magnet; **slip rings** and **brushes** connect the rotating coil to the external circuit.
- **Rotating-magnet generator**: a magnet rotates near a stationary coil; the changing field induces an e.m.f. **without slip rings**.
- The coil rotates at constant speed → the induced e.m.f. changes in magnitude and direction periodically → **alternating current**.
- **e.m.f.–time graph** is approximately sinusoidal (the ideal case: coil rotating at constant speed in a uniform field):
  - when the **plane of the coil is parallel** to the field, the sides cut field lines at the greatest rate → e.m.f. is **maximum**;
  - when the **plane of the coil is perpendicular** to the field, the flux is maximum but its rate of change is zero → e.m.f. is **zero**.
- **Frequency and period**: if the coil rotates `f` times per second, the output frequency is `f` Hz and the period is `T = 1/f`.
- **Increasing the speed of rotation** increases both the **peak e.m.f.** and the **frequency** (the graph is compressed horizontally).
- **Increasing the number of turns** or **using a stronger magnet** increases the **peak e.m.f.** but does not change the frequency.
- **Energy transfer**: kinetic energy → electrical energy.
- The output alternates because each side of the coil moves through the field in opposite directions every half-turn.

**Common traps**
- **a.c. generators** use **slip rings**; d.c. motors use a **split-ring commutator**.
- When the e.m.f. is zero, the flux is maximum, not zero.

#### 4.5.6 The Transformer

> 🧠 **One-line idea:** a transformer works only with **alternating current**; `Vp/Vs = Np/Ns`; step-up increases voltage and decreases current, so high-voltage transmission reduces `I²R` cable loss.
> 🏠 **Everyday examples:** phone chargers, grid step-up/step-down transformers, substations.
> 🔗 **Knowledge links:** 4.5.1 induction + 4.2.4 resistance heating + 4.2.5 power; the core is soft iron, linking back to 4.1 magnetic materials.

- Construction: **soft-iron core** + primary coil + secondary coil.
- Principle: an alternating current in the primary produces a changing magnetic flux in the core, which induces an e.m.f. in the secondary.
- Terms: **step-up** (`N_s > N_p`) and **step-down** (`N_s < N_p`).
- `V_p / V_s = N_p / N_s`.
- Ideal transformer (100% efficiency): `I_p V_p = I_s V_s`.
- Power loss: `P = I²R`, so a higher transmission voltage (smaller current) gives smaller cable losses.
- **Two different powers — do not mix them up.** Only two things need names: the **cable** that carries the current, and the **device** that uses the energy. (This is the trap that makes `P = I²R` look contradictory.)
  - `P_transmitted = V_line × I` is the power **reaching the device**; `V_line` is the voltage between the supply lines (e.g. 25 000 V) and is **not** the p.d. across the cable.
  - `P_loss = I² × R_cable` is the power **wasted as heat in the cable**; this `R` is the cable's own resistance (e.g. 0.05 Ω), **not** the device's.
  - `P = VI = I²R` is only valid for **one component at a time**: the cable's own p.d. is `V_cable = I × R_cable` (4 A × 0.05 Ω = 0.2 V), so `P_loss = V_cable × I = I²R_cable = 0.8 W`. Putting the line voltage together with the cable resistance is what produces the absurd answer.
  - Numbers check (100 kW sent at 25 kV through a 0.05 Ω cable): `I = P/V = 4 A`; `P_loss = 4² × 0.05 = 0.8 W`; the cable's own p.d. is only `0.2 V`, and `0.2 × 4 = 0.8 W` — same result. Using `V_line² / R_cable` would give 1.25 × 10⁹ W, which is impossible.
- Used in **high-voltage transmission** of electricity.
- **Advantage of high-voltage transmission**: for the same power, a higher voltage means a smaller current, so less energy is wasted as heat in the cables.

**Common traps**
- A transformer **does not work with d.c.** (no changing flux).
- Step-up increases voltage but decreases current (ideal power is constant).
- The core is **soft iron**, not steel; soft iron is easily magnetised and demagnetised.
- A transformer does not change the frequency.

---

## Part 2.5: Intuitive Understanding (analogies not examined; conclusions are examinable)

- **Current = water flow**: I is "how much charge flows per second"; voltage is like "water pressure"; resistance is like "pipe width and length".
- **Conventional current vs electrons**: conventional current is the "positive-charge direction"; in a metal the electrons move the opposite way. Both describe the same current.
- **e.m.f. vs p.d.**: e.m.f. is "the pump giving energy per coulomb"; p.d. is "the turbine taking energy per coulomb". Both are measured in volts.
- **Series vs parallel**: series is "one road" – the current is the same everywhere; parallel is "many roads" – the p.d. is the same and the total resistance is smaller.
- **Resistance**: a longer wire is harder to push current through; a thicker wire is easier. A hot filament has a higher resistance.
- **I–V graphs**: a fixed resistor is a straight line; a filament lamp is a curve (hotter → harder to push current); a diode is a "one-way street".
- **Power and energy**: `P = IV` is "energy used per second"; `E = IVt` is "total energy used"; kWh is the unit used on electricity bills.
- **Safety**: a fuse is a "safety valve" that melts first when the current is too large; the earth wire is an "escape route" for fault current; switches and fuses go on the live wire.
- **Electromagnetic induction**: moving a magnet in or out of a coil makes the galvanometer deflect; you need cutting of field lines or a changing flux.
- **Left/right-hand rules**: left hand = motor (force); right hand = generator (induced current).
- **Transformers**: each turn has the same voltage, so the turns ratio equals the voltage ratio; step-up increases voltage and decreases current; high-voltage transmission reduces `I²R` losses.

![Left-hand and right-hand rules](images/topic4_hand_rules.png)

> Figure: Fleming's left-hand rule is used for the force on a motor; the right-hand rule is used for the induced current in a generator.
> **Image labels (Chinese → English):** 左手 = left hand; 右手 = right hand; 电动机 = motor; 发电机 = generator; 受力 = force; 感应电流 = induced current; 运动 = motion; 磁场 = magnetic field; 电流 = current.
> **Note:** the arrows are schematic. B, I and F (or v) are mutually perpendicular; the diagonal arrow represents the direction perpendicular to the page.

---

## Part 2.6: IGCSE Worked Examples + Mark Schemes (try first, then check)

> 🧪 These are **original questions written in IGCSE 0625 style**, designed to show how knowledge becomes mark-scheme points. They are not official past-paper questions.
>
> **How to use:** cover the answer, write your own response, then mark it against the scheme and read the IGCSE trap.
>
> **Order:** examples follow **syllabus numbering**, not study order. Use the index below to find the example for the section you just studied.
>
> **Marking rules used here:**
> - 1 valid point = 1 mark.
> - Calculations: formula/method **M1**, substitution/calculation **M1**, final answer with unit **A1**.
> - A correct final answer may still earn the accuracy mark even without a formula, but show your working.
> - Wrong units, reversed directions, and confusing e.m.f. with p.d. are common mark losers.
> - `ecf` = error carried forward: a later correct method can still earn marks after an earlier arithmetic slip.

**Example index:**

| Topic | Example |
|---|---|
| 4.1 Magnetic materials | Example 1 |
| 4.2.1 Electric charge | Examples 2, 3 |
| 4.2.2 Current | Example 4 |
| 4.2.3 e.m.f. and p.d. | Example 5 |
| 4.2.4 Resistance and I–V graphs | Example 6 |
| 4.2.5 Power and energy | Example 7 |
| 4.3.1 Circuit diagrams and circuit components | — (no example in this edition) |
| 4.3.2 Series and parallel | Example 8 |
| 4.3.3 Potential divider and sensors | Example 9 |
| 4.4 Electrical safety | Example 10 |
| 4.5.1 Electromagnetic induction | Example 11 |
| 4.5.2 a.c. generator | Example 12 |
| 4.5.3 Magnetic field of a current | Example 13 |
| 4.5.4 Force on a current-carrying conductor | Example 14 |
| 4.5.5 The d.c. motor | Example 15 |
| 4.5.6 Transformer and high-voltage transmission | Example 16 |

### Example 1 | 4.1 Magnetic materials [3 marks]

**Question:** A student has soft iron and steel. Explain why soft iron is used for the core of an electromagnet, but steel is used to make a permanent magnet.

**Model answer:**
Soft iron is **easily magnetised**, so it becomes a strong electromagnet when current flows. It is also **easily demagnetised**, so it loses its magnetism when the current is switched off. Steel is **hard to demagnetise**, so it **retains its magnetism** and makes a permanent magnet.

**Mark scheme:**

| Mark | Mark-scheme point |
|---|---|
| B1 | soft iron is easily magnetised / becomes magnetised when current flows |
| B1 | soft iron is easily demagnetised / loses magnetism when current stops |
| B1 | steel retains its magnetism / is hard to demagnetise / is suitable for a permanent magnet |

**IGCSE trap:** Do not write “soft iron is a permanent magnet”. Soft iron is a **temporary magnet**; steel is the permanent-magnet material.

---

### Example 2 | 4.2.1 Charging by friction [4 marks]

**Question:** A plastic rod is rubbed with a dry cloth. The rod becomes negatively charged. Explain what happens, using the idea of electrons.

**Model answer:**
When the rod and cloth are rubbed, **electrons are transferred** from the cloth to the rod. The rod **gains electrons**, so it becomes **negatively charged**. The cloth **loses electrons**, so it becomes **positively charged**. The two charges are **equal and opposite** because charge is conserved.

**Mark scheme:**

| Mark | Mark-scheme point |
|---|---|
| B1 | friction transfers electrons from one object to the other |
| B1 | rod gains electrons → negatively charged |
| B1 | cloth loses electrons → positively charged |
| B1 | charges are equal and opposite / total charge is conserved / protons do not move |

**IGCSE trap:** Friction transfers **electrons**, not protons; charge is **separated**, not created.

---

### Example 3 | 4.2.1 Electric field lines [2 marks]

**Question:** Two parallel metal plates are connected to a d.c. supply. Describe the electric field between the plates, including its direction.

**Model answer:**
The field is **uniform**: the field lines are **straight, parallel and equally spaced**. The field direction is from the **positive plate to the negative plate**.

**Mark scheme:**

| Mark | Mark-scheme point |
|---|---|
| B1 | uniform field / straight parallel equally spaced field lines |
| B1 | direction from positive plate to negative plate |

**IGCSE trap:** Electric field direction is the direction of the force on a **positive charge**, so it points from the positive plate to the negative plate.

---

### Example 4 | 4.2.2 Current and charge [4 marks]

**Question:** A current of 0.50 A flows through a wire for 2.0 minutes.
(a) Calculate the charge that passes a point in the wire.
(b) State the direction of conventional current in the external circuit.

**Model answer:**
(a) `Q = I t = 0.50 × (2.0 × 60) = 0.50 × 120 = 60 C`
(b) From the **positive terminal** of the supply, through the external circuit, to the **negative terminal**.

**Mark scheme:**

| Mark | Mark-scheme point |
|---|---|
| M1 | uses `Q = I t` |
| M1 | converts 2.0 min to 120 s |
| A1 | `Q = 60 C` (unit required) |
| B1 | conventional current: positive terminal → external circuit → negative terminal |

**IGCSE trap:** Electrons drift from negative to positive in a metal, but **conventional current** is from positive to negative. The two directions are opposite.

---

### Example 5 | 4.2.3 e.m.f. and p.d. [4 marks]

**Question:**
(a) Define electromotive force (e.m.f.).
(b) Define potential difference (p.d.).
(c) A 12 V battery transfers 3.0 C of charge around a circuit. Calculate the energy supplied by the battery.

**Model answer:**
(a) The **work done by the source per unit charge** in moving charge around a **complete circuit**.
(b) The **work done per unit charge** as charge passes through a **component**.
(c) `W = Q V = 3.0 × 12 = 36 J`

**Mark scheme:**

| Mark | Mark-scheme point |
|---|---|
| B1 | e.m.f. = work done (by source) per unit charge around a complete circuit |
| B1 | p.d. = work done per unit charge through a component |
| M1 | uses `W = Q V` (or `V = W/Q`) |
| A1 | `36 J` (unit required) |

**IGCSE trap:** Both have unit V, but e.m.f. refers to the **source/complete circuit** and p.d. refers to a **component**.

---

### Example 6 | 4.2.4 Resistance and I–V graph [9 marks]

**Question:** A student obtains these readings for a fixed resistor.

| V / V | 1.0 | 2.0 | 3.0 | 4.0 |
|---|---|---|---|---|
| I / A | 0.20 | 0.40 | 0.60 | 0.80 |

(a) Calculate the resistance of the resistor. [2]
(b) Describe the shape of the I–V graph for this resistor. [2]
(c) The resistor is replaced by a filament lamp. Explain why the I–V graph for the lamp is curved. [2]
(d) A uniform wire of resistance 8.0 Ω is folded in half, and the two halves are connected in parallel. Calculate the resistance of the folded wire. [3]

**Model answer:**
(a) `R = V/I = 1.0/0.20 = 5.0 Ω` (using any pair gives 5.0 Ω).
(b) A **straight line through the origin**; the resistance is constant, so the resistor is **ohmic**.
(c) As the current increases, the filament’s **temperature increases**, so its **resistance increases**. Therefore `V/I` is not constant and the graph curves.
(d) Folding halves the length, so each half has `R = 8.0/2 = 4.0 Ω` (`R ∝ L`). The two halves in parallel: `1/R = 1/4.0 + 1/4.0 = 1/2`, so `R = 2.0 Ω`. (Equivalent route: folding doubles the cross-sectional area, so `R ∝ 1/A` gives the same answer.)

**Mark scheme:**

| Mark | Mark-scheme point |
|---|---|
| M1 | uses `R = V/I` with a pair of readings |
| A1 | `5.0 Ω` (unit required) |
| B1 | straight line through the origin |
| B1 | constant resistance / ohmic conductor |
| B1 | current increases → filament temperature increases |
| B1 | resistance increases → graph is not straight / V/I not constant |
| M1 | uses `R ∝ L` to get `4.0 Ω` for each half |
| M1 | combines the two halves in parallel, or uses `R ∝ 1/A` |
| A1 | `2.0 Ω` (unit required) |

**IGCSE trap:** Ohm’s law applies only to a metallic conductor at **constant temperature**. A hot filament is **non-ohmic**.

---

### Example 7 | 4.2.5 Power, energy and cost [8 marks]

**Question:** An electric kettle has a power rating of 2.0 kW at 230 V. It is used for 3.0 minutes.
(a) Calculate the current in the kettle. [2]
(b) A fuse is chosen from 3 A, 5 A and 13 A. Which fuse is most suitable? Give a reason. [2]
(c) Calculate the energy used in joules. [2]
(d) Calculate the energy used in kWh and the cost at ¥0.50 per kWh. [2]

**Model answer:**
(a) `I = P/V = 2000/230 = 8.7 A`
(b) **13 A**, because it is the smallest standard fuse rating **greater than** the normal current of 8.7 A.
(c) `E = P t = 2000 × (3.0 × 60) = 3.6 × 10^5 J`
(d) `E = 3.6 × 10^5 / 3.6 × 10^6 = 0.10 kWh`; cost `= 0.10 × 0.50 = ¥0.05`.

**Mark scheme:**

| Mark | Mark-scheme point |
|---|---|
| M1 | uses `I = P/V` |
| A1 | `8.7 A` (accept 8.70 A) |
| B1 | 13 A (the smallest standard rating above 8.7 A) |
| B1 | the 3 A and 5 A fuses **would melt** in normal use, so they are unsuitable |
| M1 | uses `E = P t` and converts minutes to seconds |
| A1 | `3.6 × 10^5 J` |
| B1 | `0.10 kWh` |
| A1 | `¥0.05` (currency required) |

**IGCSE trap:** For kWh, use power in **kW** and time in **hours**. For joules, use power in **W** and time in **seconds**. Never mix them.

---

### Example 8 | 4.3.2 Series and parallel circuits [9 marks]

**Question:** A 6.0 V battery is connected to a 4.0 Ω resistor `R₁` and a 6.0 Ω resistor `R₂`.
(a) The resistors are connected in series. Calculate the total resistance, the current, and the p.d. across each resistor.
(b) The resistors are connected in parallel. Calculate the total resistance, the total current, and the current in each branch.

**Model answer:**
(a) Series:
`R_total = 4.0 + 6.0 = 10 Ω`; `I = V/R = 6.0/10 = 0.60 A`;
`V₁ = I R₁ = 0.60 × 4.0 = 2.4 V`; `V₂ = 0.60 × 6.0 = 3.6 V`.
(b) Parallel:
`1/R_total = 1/4.0 + 1/6.0 = 5/12`, so `R_total = 2.4 Ω`;
`I_total = 6.0/2.4 = 2.5 A`;
branch currents: `I₁ = 6.0/4.0 = 1.5 A`, `I₂ = 6.0/6.0 = 1.0 A`.

**Mark scheme:**

| Mark | Mark-scheme point |
|---|---|
| B1 | series `R_total = 10 Ω` |
| M1 | series `I = V/R_total` |
| A1 | series current `0.60 A` |
| A1 | `V₁ = 2.4 V` and `V₂ = 3.6 V` (both needed) |
| M1 | parallel `1/R = 1/R₁ + 1/R₂` |
| A1 | parallel `R_total = 2.4 Ω` |
| M1 | parallel `I_total = V/R_total` |
| A1 | `I_total = 2.5 A` |
| B1 | branch currents `1.5 A` and `1.0 A` (accept working via the 6.0 V p.d. across each branch) |

**IGCSE trap:** Series: **same current, p.d.s add**. Parallel: **same p.d., currents add**. Parallel resistance must be **smaller than either branch**.

---

### Example 9 | 4.3.3 Potential divider and sensors [5 marks]

**Question:** A 12 V supply is connected across a fixed 200 Ω resistor `R₁` in series with a 100 Ω resistor `R₂`. The output voltage `V_out` is taken across `R₂`.
(a) Calculate `V_out`. [3]
(b) `R₂` is replaced by an NTC thermistor. The temperature increases. State and explain what happens to `V_out`. [2]

**Model answer:**
(a) `V_out = 12 × 100/(200 + 100) = 12 × 100/300 = 4.0 V`.
(b) The thermistor’s resistance **decreases** when temperature increases, so it takes a **smaller share** of the supply p.d.; therefore `V_out` **decreases**.

**Mark scheme:**

| Mark | Mark-scheme point |
|---|---|
| M1 | uses potential-divider ratio `V₂ = V_supply × R₂/(R₁ + R₂)` |
| M1 | substitutes `12 × 100/(200 + 100)` |
| A1 | `4.0 V` |
| B1 | NTC resistance decreases as temperature increases |
| B1 | smaller resistance → smaller share of p.d. → `V_out` decreases |

**IGCSE trap:** The voltage ratio follows the **resistance ratio**, not simply “the resistor nearest the supply gets more voltage”. Connecting a load also changes the output.

---

### Example 10 | 4.4 Electrical safety [5 marks]

**Question:** A metal-cased electric kettle is connected to the mains. Explain how the fuse and the earth wire protect the user if the live wire touches the metal case.

**Model answer:**
The **fuse is in the live wire**. A fault causes a **large current**, so the fuse **melts and breaks the circuit**, disconnecting the live wire. The **earth wire is connected to the metal case** and provides a **low-resistance path to earth**, so a large current flows and the fuse melts. The case is kept at earth potential, so the user does not receive a shock.

**Mark scheme:**

| Mark | Mark-scheme point |
|---|---|
| B1 | fuse connected in the live wire |
| B1 | fault causes a large current |
| B1 | fuse melts / breaks circuit / disconnects live wire |
| B1 | earth wire connected to metal case and provides low-resistance path to earth |
| B1 | large fault current blows fuse / case stays at earth potential / user protected from shock |

**IGCSE trap:** The switch and fuse must be in the **live wire**. The earth wire carries current only during a fault, not normally.

---

### Example 11 | 4.5.1 Electromagnetic induction [5 marks]

**Question:** A magnet is pushed into a coil connected to a galvanometer. The galvanometer deflects. Explain why a current is induced, and state two ways to increase the deflection.

**Model answer:**
As the magnet moves, the **magnetic field through the coil changes** (the coil cuts field lines). This induces an **e.m.f.** in the coil. Because the circuit is closed, an **induced current** flows. To increase the deflection: move the magnet **faster**; use a **stronger magnet**; use **more turns** in the coil.

**Mark scheme:**

| Mark | Mark-scheme point |
|---|---|
| B1 | magnetic field through the coil changes / coil cuts magnetic field lines |
| B1 | an e.m.f. is induced |
| B1 | closed circuit → induced current flows |
| B1 | faster movement / stronger magnet |
| B1 | more turns on the coil / larger area of coil |

**IGCSE trap:** If the magnet is **stationary inside** the coil, the flux is not changing and there is **no induced current**. There must be cutting or a change in flux.

---

### Example 12 | 4.5.2 a.c. generator [4 marks]

**Question:** A coil rotates between the poles of a magnet.
(a) State the position of the coil when the induced e.m.f. is maximum, and explain why. [2]
(b) The slip rings are replaced by a split-ring commutator. State what kind of output is produced. [2]

**Model answer:**
(a) The e.m.f. is maximum when the **plane of the coil is parallel to the magnetic field**, because the sides of the coil are **cutting the field lines at the greatest rate** (the rate of change of magnetic flux is greatest).
(b) A **direct current (d.c.)** is produced: the commutator reverses the connections every half-turn, so the current in the external circuit stays in **one direction** (though it is not steady).

**Mark scheme:**

| Mark | Mark-scheme point |
|---|---|
| B1 | maximum when coil plane is parallel to the field |
| B1 | because the sides cut field lines at the greatest rate / flux changes fastest |
| B1 | split-ring commutator produces d.c. |
| B1 | current in external circuit stays in one direction / reverses every half-turn internally |

**IGCSE trap:** **Slip rings → a.c.**; **split-ring commutator → d.c.**. When the coil plane is perpendicular to the field, the flux is maximum but the instantaneous rate of change is zero, so the e.m.f. is zero.

---

### Example 13 | 4.5.3 Magnetic field of a current [4 marks]

**Question:** Describe the magnetic field produced by (a) a long straight current-carrying wire and (b) a solenoid. State the rule used to find the direction.

**Model answer:**
(a) Around a straight wire, the field lines are **concentric circles** centred on the wire. The direction is given by the **right-hand grip rule**: thumb = current, fingers = field.
(b) Inside a solenoid the field is **strong and fairly uniform**, along the axis; outside it is like the field of a **bar magnet**. The **N pole** is found with the right-hand grip rule: fingers = current, thumb = N pole.

**Mark scheme:**

| Mark | Mark-scheme point |
|---|---|
| B1 | straight wire: concentric circles around the wire |
| B1 | right-hand grip rule / thumb current, fingers field |
| B1 | solenoid inside: strong, uniform, along axis; outside: like a bar magnet |
| B1 | polarity/field direction by right-hand grip rule (fingers current, thumb N) |

**IGCSE trap:** The field around a straight wire is a set of **circles**, not lines from N to S. Inside a solenoid the field direction is opposite to the field outside at the sides because the field lines form closed loops.

---

### Example 14 | 4.5.4 Force on a current-carrying conductor [4 marks]

**Question:** A straight wire is placed between the poles of a magnet. The magnetic field is uniform and points **into the page**. The conventional current in the wire is **to the right**.
(a) State the direction of the force on the wire. [1]
(b) The current is reversed. State the new direction of the force. [1]
(c) The magnetic field is reversed instead, while the current stays to the right. State the new direction of the force. [1]
(d) The wire is turned so that it is parallel to the magnetic field. State the magnitude of the force now. [1]

**Model answer:**
(a) **Upwards** (towards the top of the page).
(b) **Downwards**.
(c) **Downwards**.
(d) **Zero**.

**Mark scheme:**

| Mark | Mark-scheme point |
|---|---|
| B1 | force upwards |
| B1 | force downwards after reversing the current |
| B1 | force downwards after reversing the field |
| B1 | zero when the wire is parallel to the field |

**IGCSE trap:** Reversing **both** the current and the field restores the original direction. The force is **zero** when the wire is parallel to the field, not maximum.

---

### Example 15 | 4.5.5 The d.c. motor [4 marks]

**Question:** A simple d.c. motor has a coil in a magnetic field.
(a) State two ways to increase the turning effect on the coil. [2]
(b) Explain the function of the split-ring commutator. [2]

**Model answer:**
(a) Use **more turns** on the coil; increase the **current**; use a **stronger magnetic field**. (Any two.)
(b) The commutator **reverses the current in the coil every half-turn**. This reverses the direction of the force on each side of the coil, so the coil continues to rotate in the **same direction** instead of oscillating.

**Mark scheme:**

| Mark | Mark-scheme point |
|---|---|
| B1 | more turns / larger current / stronger magnetic field (any one) |
| B1 | a second correct factor from the same list |
| B1 | commutator reverses current in the coil every half-turn |
| B1 | force reverses → coil keeps rotating in same direction |

**IGCSE trap:** The commutator reverses the **current in the coil**, not the magnetic field. Without it, the coil would oscillate about its equilibrium position.

---

### Example 16 | 4.5.6 Transformer and high-voltage transmission [8 marks]

**Question:** A transformer has 1000 turns on the primary coil and 50 turns on the secondary coil. The primary is connected to a 240 V a.c. supply. (UK mains may be quoted as 230 V or 240 V in Cambridge questions; use the value given.)
(a) Calculate the secondary voltage. [2]
(b) The current in the secondary coil is 2.0 A. Calculate the current in the primary coil, assuming an ideal transformer. [2]
(c) Explain why the transformer does not work with a d.c. supply. [2]
(d) Explain why electricity is transmitted at high voltage. [2]

**Model answer:**
(a) `V_s = V_p × N_s/N_p = 240 × 50/1000 = 12 V`.
(b) Ideal: `I_p V_p = I_s V_s`, so `I_p = (2.0 × 12)/240 = 0.10 A`.
(c) With d.c. the current is constant, so the **magnetic flux in the core is constant**. There is **no changing flux**, so no e.m.f. is induced in the secondary.
(d) For the same transmitted power, a higher voltage means a **smaller current** (`P = IV`). Cable heating loss is `P = I²R`, so a smaller current gives **less energy wasted as heat**.

**Mark scheme:**

| Mark | Mark-scheme point |
|---|---|
| M1 | uses `V_p/V_s = N_p/N_s` |
| A1 | `12 V` |
| M1 | uses `I_p V_p = I_s V_s` (or power equality) |
| A1 | `0.10 A` |
| B1 | d.c. gives constant current / constant magnetic flux |
| B1 | no changing flux → no induced e.m.f. in secondary |
| B1 | higher voltage → smaller current for same power |
| B1 | smaller current → less `I²R` heating loss in cables |

**IGCSE trap:** A transformer changes an **alternating voltage**, not the frequency. Step-up increases voltage and decreases current; ideal power is constant. The core is **soft iron**, not steel.

---

## Part 2.7 Knowledge Connections: One Connected Map of Topic 4

> 🎯 IGCSE questions rarely test one isolated fact. These links are exactly where Paper 2 multiple-choice questions and Paper 4 explanations join ideas together.

### 2.7.1 Cause-and-effect chains inside Topic 4

| From | Through | To | Connection |
|---|---|---|---|
| 4.1 magnets / fields | current creates a field | 4.5.3 electromagnet | electromagnet = 4.1 field + 4.2.2 current |
| 4.2.1 charge | directed movement of charge | 4.2.2 current | current is the rate of flow of charge |
| 4.2.2 current | `I = Q/t` | 4.2.5 energy | charge × voltage = energy; energy / time = power |
| 4.2.2 current + 4.2.3 voltage | `R = V/I` | 4.2.4 resistance | voltage and current together define resistance |
| 4.2.4 resistance | series/parallel combination | 4.3.2 circuits | resistance rules determine current and p.d. sharing |
| 4.2.4 resistance | temperature/light changes resistance | 4.3.3 potential divider | thermistor/LDR converts an environmental change into a voltage change |
| 4.2.5 power | `P = IV` | 4.4 fuse | calculate current from power and voltage, then choose a fuse |
| 4.2.5 power | `P = I²R` | 4.5.6 high-voltage transmission | smaller current → less cable heating |
| 4.5.3 current creates a field | force on a current | 4.5.4 + 4.5.5 motor | motor = current + field + commutator |
| 4.5.1 changing field induces e.m.f. | rotating coil | 4.5.2 generator | generator = induction + slip rings |
| 4.5.1 changing field induces e.m.f. | changing flux through a core | 4.5.6 transformer | transformer = mutual induction + turns ratio |

### 2.7.2 Links across topics

| This topic | Connects to | How |
|---|---|---|
| 4.2.5 power / energy | **Topic 2 Thermal physics** | current through resistance → electrical energy to internal energy → temperature rise (Joule heating) |
| 4.2.4 resistance and temperature | **Topic 2 Thermal physics** | metal resistance increases with temperature; an NTC thermistor is the opposite |
| 4.5 electromagnetic effects (A.2 fields) | **Topic 3 3.3 Electromagnetic spectrum** | changing electric and magnetic fields regenerate each other and form electromagnetic waves; light is an electromagnetic wave |
| 4.3 circuits (meter use) | **Topic 1 Physical quantities and measurement** | choose meter ranges, read meters and process data |
| 4.4 electrical safety (fuse choice) | **Topic 1 Energy, work and power** | find current from `P = IV`, then choose a fuse |

### 2.7.3 One kettle tells the whole chapter

1. The source separates charge and provides an **e.m.f.**
2. When the circuit is closed, a **current** flows through the heating element: `I = P/V`.
3. The element has **resistance** `R`, so electrical energy becomes internal energy: `P = IV = I²R`.
4. Over time `t`, the energy transferred is `E = Pt`; electricity cost is based on **kWh**.
5. If the current is too large, a **fuse** in the live wire melts; the metal case is connected to **earth** to prevent a shock if a fault occurs.
6. Power stations use a **step-up transformer** for transmission because `P = I²R`: a smaller current means less cable heating.

### 2.7.4 Most commonly confused IGCSE pairs

| Confusion | Correct distinction |
|---|---|
| **e.m.f. vs p.d.** | both are energy per unit charge; e.m.f. is supplied by the source, p.d. is transferred in a component |
| **motor effect vs generator effect** | current-carrying conductor in a field **feels a force** = motor; conductor **cuts field lines/changing flux** = generator |
| **left-hand vs right-hand rule** | left hand = motor/force; right hand = generator/induced current |
| **slip rings vs commutator** | slip rings = a.c. generator; split-ring commutator = d.c. motor |
| **series vs parallel** | series: same I, p.d.s add; parallel: same V, currents add |
| **fuse vs earth wire** | fuse protects against **excess current**; earth wire protects against **electric shock from a fault** |
| **thermistor vs LDR** | temperature ↑ → NTC resistance ↓; light intensity ↑ → LDR resistance ↓ |
| **step-up vs step-down** | step-up: `N_s > N_p`, V ↑, I ↓; step-down is the reverse |

---

## Part 3: Equations and Constants

| Quantity | Equation | Unit |
|---|---|---|
| Electric current | `I = Q / t` | A, C, s |
| e.m.f. | `E = W / Q` | V, J, C |
| p.d. | `V = W / Q` | V, J, C |
| Resistance definition (always valid) | `R = V / I` | Ω, V, A |
| Ohm's law (metallic conductor at constant temperature) | `I ∝ V` (so `V = I R` with `R` constant) | A, V, Ω |
| Electrical power | `P = I V` | W, A, V |
| Electrical energy | `E = I V t` | J, A, V, s |
| Energy from power | `E = P t` | J, W, s |
| Power in a resistor (Derived from `P = IV` and `V = IR`) | `P = I² R` | W, A, Ω |
| Power in a resistor (p.d. form) (Derived from `P = IV` and `I = V/R`) | `P = V² / R` | W, V, Ω |
| Kilowatt-hour | `1 kWh = 3.6 × 10⁶ J` | kWh, J |
| Resistors in series | `R = R₁ + R₂ + …` | Ω |
| Two resistors in parallel | `1/R = 1/R₁ + 1/R₂` | Ω |
| Potential divider | `R₁ / R₂ = V₁ / V₂` | — |
| Transformer voltage ratio | `V_p / V_s = N_p / N_s` | V, turns |
| Ideal transformer | `I_p V_p = I_s V_s` | A, V |
| Cable power loss | `P_loss = I² R_cable` (R_cable = the **cable's** resistance, not the device's) | W, A, Ω |

> ⚠️ **Symbol alert:** `E` = e.m.f. (`E = W/Q`), electrical energy (`E = IVt`) or electric field strength (`E = F/Q`, not examined).

### 3.1 Choosing the right equation

| The question gives you… | Think of… | Watch out |
|---|---|---|
| current I and time t | `Q = I t` | convert time to seconds |
| voltage V and charge Q | `W = Q V` | this is energy in joules |
| voltage V and current I | `R = V/I` | use the p.d. across that component |
| V, I and t | `E = I V t` | or find `P = IV` first and multiply by t |
| power P and time t | `E = P t` | use kW and h for kWh; W and s for J |
| current I and resistance R | `P = I²R` | common in cable-heating questions |
| voltage V and resistance R | `P = V²/R` | V must be the p.d. across that resistor |
| a series circuit | same I; V adds; R adds | finding total resistance first is often easiest |
| a parallel circuit | same V; I adds; `1/R` adds | total R is less than any branch |
| a potential divider | `V₁/V₂ = R₁/R₂` | voltage ratio = resistance ratio |
| a transformer | `Vp/Vs = Np/Ns` | a.c. only |
| an ideal transformer | `IpVp = IsVs` | input power = output power |

### 3.2 Unit conversions

| Conversion | Relationship |
|---|---|
| time | `1 min = 60 s`; `1 h = 3600 s` |
| power | `1 kW = 1000 W` |
| energy | `1 kWh = 3.6 × 10⁶ J` |
| current | `1 mA = 1 × 10⁻³ A` |
| charge | `1 μC = 1 × 10⁻⁶ C` |
| voltage | `1 mV = 1 × 10⁻³ V` |

> ⚠️ The most common IGCSE calculation errors are not wrong formulas: they are **forgetting to convert minutes to seconds**, **forgetting to convert kW to W**, and **leaving off the unit**.

---

## Part 4: Common Traps

- Only **electrons** are transferred during friction; protons stay in the nucleus.
- Conventional current runs from **+ to −**; electrons drift from **− to +**.
- Electrons drift at only about **0.1 mm/s** — the energy is carried by the electromagnetic field, not by electrons racing along the wire.
- Ammeter in **series**; voltmeter in **parallel**.
- e.m.f. and p.d. are both work per unit charge, but e.m.f. is the energy **given** to the charge by the source and p.d. is the energy **transferred from** the charge in a component.
- Filament lamps and diodes are **non-ohmic**: their I–V graphs are not straight lines through the origin.
- In series the **current** is the same at every point; the **p.d. is shared** in proportion to resistance.
- The combined resistance of two resistors in parallel is **less than either resistor** — more paths, smaller total resistance.
- Thermistor (**NTC**): temperature ↑ → resistance ↓.
- LDR: light intensity ↑ → resistance ↓.
- The **fuse and the switch** must be on the **live** wire, never the neutral.
- The **earth** wire is a safety wire: it carries current only when there is a fault.
- A transformer works only with **alternating** current, because it needs a changing magnetic flux.
- An ideal **step-up** transformer raises the voltage and **reduces** the current (`Vp Ip = Vs Is`).
- **a.c. generators** use **slip rings**; a d.c. motor uses a **split-ring commutator**.
- The **left-hand** rule gives the force on a current-carrying conductor; the **right-hand** rule gives the direction of an induced current.
- An e.m.f. is induced only when the conductor **cuts field lines** or the **flux through the circuit changes** — a steady field induces nothing.

---

## Part 5: Paper 4 Answer Templates

> 🎯 Paper 4 is marked by **points, not paragraphs**. These templates show the key words that a mark scheme expects.
>
> **Explanation structure:** `because … → so … → therefore …`
>
> **Calculation structure:** `formula → substitution → answer → unit`

### 5.1 Definition and explanation templates

| Question type | Model wording | Must-have key words |
|---|---|---|
| **Define e.m.f.** | The e.m.f. is the **work done by the source per unit charge** in moving charge around a **complete circuit**. | work done / per unit charge / complete circuit |
| **Define p.d.** | The p.d. is the **work done per unit charge** as charge passes through a **component**. | work done / per unit charge / component |
| **Define electric current** | The electric current is the **charge passing a point per unit time** (`I = Q/t`). | charge / per unit time |
| **Define electric field** | An electric field is a **region in which an electric charge experiences a force**. | region / charge / force |
| **Define magnetic field** | A magnetic field is a **region in which a magnetic pole experiences a force**. | region / magnetic pole / force |
| **Charging by friction** | When two insulators are rubbed, **electrons are transferred** from one to the other. The object that **loses electrons** becomes **positive**; the one that **gains electrons** becomes **negative**. | electrons transferred / lose → positive / gain → negative |
| **Electric field direction** | The direction of the electric field is the direction of the **force on a positive charge** placed at that point. | force / positive charge |
| **Soft iron vs steel** | **Soft iron** is easily magnetised and demagnetised, so it is used for **electromagnet cores**. **Steel** retains its magnetism, so it is used for **permanent magnets**. | easily magnetised/demagnetised / retains magnetism |
| **Ohm’s law** | For a metallic conductor at **constant temperature**, the **current is proportional to the p.d.** | constant temperature / proportional |
| **Filament lamp curve** | As current increases, the filament’s **temperature increases**, so its **resistance increases**; therefore the I–V graph is **not a straight line**. | temperature / resistance / not straight |
| **Series circuit** | In series, the **current is the same at every point** and the **p.d.s add** to give the supply p.d. | same current / p.d. sum |
| **Parallel circuit** | In parallel, the **p.d. across each branch is the same** and the **branch currents add** to give the total current. | same p.d. / currents add |
| **Parallel resistance** | The combined resistance is **less than either resistor** because there are **more paths** for the current. | less than either / more paths |
| **Potential divider** | The p.d. across each resistor is **proportional to its resistance**, so `R₁/R₂ = V₁/V₂`. | proportional to resistance |
| **Fuse and switch** | The fuse and switch are connected to the **live wire**, so the appliance is **isolated from the high potential** when switched off or when the fuse melts. | live wire / isolated |
| **Earth wire** | The earth wire is connected to the **metal case** and provides a **low-resistance path to earth**, so a fault current is large and the fuse melts / the case stays at earth potential. | metal case / low-resistance path / earth |
| **Electromagnetic induction** | An e.m.f. is induced when a conductor **cuts magnetic field lines** or when the **magnetic flux through it changes**. | cuts field lines / flux changes |
| **Lenz’s law** | The induced current **opposes the change** that causes it. | opposes the change |
| **Motor effect** | A **current-carrying conductor in a magnetic field** experiences a **force**. | current-carrying / magnetic field / force |
| **Commutator** | The split-ring commutator **reverses the current in the coil every half-turn**, so the coil continues to rotate in the same direction. | reverses current / every half-turn / same direction |
| **Transformer** | An **alternating current** in the primary produces a **changing magnetic flux** in the soft-iron core, which **induces an e.m.f.** in the secondary. | alternating / changing flux / induced e.m.f. |
| **High-voltage transmission** | For the same power, a higher voltage means a **smaller current**, so the heating loss `P = I²R` in the cables is **smaller**. | same power / smaller current / I²R |
| **Variable potential divider (action)** | The **sliding contact** divides the resistance track into two parts; moving it changes the ratio `R₁/R₂`, so the output p.d. changes continuously. | sliding contact / divides the track / ratio changes / V_out changes |

### 5.2 Required practical template: resistance of a resistor

**Question:** Describe an experiment to determine the resistance of a resistor.

**Model answer:**

1. Connect the **ammeter in series** with the resistor.
2. Connect the **voltmeter in parallel** across the resistor.
3. Use a **variable resistor** to change the current.
4. Record several pairs of **V and I**.
5. Calculate `R = V/I` for each pair and take an average, **or** plot a graph of V against I; the **gradient** is R.
6. Keep the current small / switch off between readings to **avoid heating**, because resistance changes with temperature.

**Mark-scheme key points:**

| Mark | Point |
|---|---|
| B1 | ammeter in series |
| B1 | voltmeter in parallel across resistor |
| B1 | variable resistor to obtain several readings |
| B1 | calculate `R = V/I` or use gradient of V–I graph |
| B1 | keep current small / avoid heating |

### 5.3 Calculation layout

**Example:** Calculate the energy used by a 2.0 kW heater in 3.0 minutes.

```text
E = P t
  = 2000 W × (3.0 × 60) s
  = 3.6 × 10^5 J
```

**Marks awarded:**

- formula `E = Pt` → **M1**
- unit conversion 3.0 min = 180 s → **M1**
- answer with unit `3.6 × 10^5 J` → **A1**

> ⚠️ A bare answer may lose the method marks; a missing unit may lose the accuracy mark.

### 5.4 Do not write this in IGCSE

| ❌ Avoid | ✅ Write instead |
|---|---|
| “the electricity is used up” | “electrical energy is transferred to other forms” |
| “voltage flows through the wire” | “current flows through the wire; p.d. is across the component” |
| “e.m.f. is a force” | “e.m.f. is work done per unit charge” |
| “friction creates charge” | “electrons are transferred; charge is conserved” |
| “a transformer changes d.c. voltage” | “a transformer works only with alternating current” |
| “step-up increases current too” | “step-up increases voltage and decreases current” |

### 5.5 Paper 4 self-check

- [ ] Did I answer the **command word** (state / describe / explain / calculate)?
- [ ] Does my explanation give a **physical reason**, not just a result?
- [ ] Does my calculation show **formula, substitution, answer and unit**?
- [ ] Did I convert units (min → s, kW → W, cm → m)?
- [ ] For direction questions, did I write “from … to …”?
- [ ] Did I confuse **e.m.f./p.d.**, **motor/generator**, or **left hand/right hand**?
- [ ] Can my answer be matched directly to mark-scheme points?

---

## Part 6: Keyword Glossary

| Keyword | Definition |
|---|---|
| **Magnetic pole** | region of a magnet where the magnetic force is strongest (N or S) |
| **Induced magnetism** | magnetisation of a magnetic material placed near a magnet |
| **Temporary magnet** | soft iron; easily magnetised and demagnetised |
| **Permanent magnet** | steel; retains its magnetism |
| **Magnetic field** | region in which a magnetic pole experiences a force |
| **Magnetic field line** | imaginary line showing the direction and strength of a magnetic field |
| **Electric charge** | positive or negative charge; measured in coulombs (C) |
| **Electric field** | region in which an electric charge experiences a force |
| **Electric current** | rate of flow of charge, `I = Q/t` |
| **Conventional current** | direction from positive to negative |
| **e.m.f.** | work done by a source per unit charge around a complete circuit |
| **p.d.** | work done per unit charge through a component |
| **Resistance** | `R = V/I`; unit ohm (Ω) |
| **Ohmic conductor** | conductor whose I–V graph is a straight line through the origin |
| **Series circuit** | single path; current is the same everywhere |
| **Parallel circuit** | branches; p.d. is the same across each branch |
| **Potential divider** | arrangement of resistors to obtain a fraction of the supply p.d. |
| **Thermistor** | NTC (negative temperature coefficient) resistor: resistance decreases as temperature increases |
| **LDR** | light-dependent resistor: resistance decreases as light intensity increases |
| **Diode** | component that allows current in one direction only |
| **LED** | diode that emits light when conducting |
| **Relay** | switch operated by an electromagnet |
| **Live / neutral / earth** | the three wires of a mains circuit; earth is for safety |
| **Fuse** | safety device that melts when the current is too large |
| **Double insulation** | insulating casing; no earth connection needed |
| **Electromagnetic induction** | induced e.m.f. when a conductor cuts field lines or flux changes |
| **Lenz's law** | induced current opposes the change causing it |
| **a.c. generator** | generator using slip rings to produce alternating current |
| **d.c. motor** | motor using a split-ring commutator to keep rotating |
| **Transformer** | changes an alternating voltage; `V_p/V_s = N_p/N_s` |
| **Electromagnet** | coil with a soft-iron core; magnetic when current flows, demagnetised when the current stops |
| **Trip switch** | switch that opens the circuit when the current is too large; can be reset |
| **Brushes** | sliding contacts that connect the rotating coil/commutator to the external circuit |
| **Slip rings** | continuous rings that connect a rotating coil to the external circuit, producing a.c. |
| **Motor effect** | the force on a current-carrying conductor in a magnetic field |
| **Generator effect** | the induction of an e.m.f. when a conductor cuts field lines or flux changes |

---

## Part 7: Final Self-check

1. Can you explain pole forces, induced magnetism, and the difference between soft iron and steel?
2. Do you know the direction of field lines, what their spacing means, and how to plot them?
3. Can you explain charging by friction (electron transfer) and the electron model of conductors/insulators?
4. Can you describe electric field direction and the three field patterns?
5. Do you know conventional current vs electron flow and the correct meter connections?
6. Can you define e.m.f. and p.d. and use `E = W/Q` and `V = W/Q`?
7. Can you use `R = V/I`, describe the resistance experiment, and sketch I–V graphs for a resistor, filament lamp and diode?
8. Do you know the series/parallel rules and how to calculate a parallel resistance?
9. Can you describe the action of a variable potential divider and use the potential divider equation `R₁/R₂ = V₁/V₂`?
10. Can you explain live/neutral/earth, switch/fuse positions, double insulation and earthing?
11. Can you explain electromagnetic induction, Lenz's law and when to use each hand rule?
12. Do you know the a.c. generator vs d.c. motor structures, transformer equations and high-voltage transmission?
13. Can you calculate electrical power, energy in kWh and cost?
14. Can you describe the field around a straight wire and a solenoid, and use the right-hand grip rule?
15. Can you use Fleming's left-hand rule to find the force on a current-carrying conductor?
16. Can you describe how the magnetic effect of a current is used in a relay and a loudspeaker?
17. Can you describe the action of the brushes and the split-ring commutator in a d.c. motor?
18. Can you determine the direction of the force on a beam of charged particles in a magnetic field?

---

## Appendix A: Underlying Principles (4.2.1–4.2.5, not examined)

> ⚠️ **Scope: this appendix only covers 4.2.1–4.2.5.** There is no deep-dive section for 4.3 circuits, 4.4 safety or 4.5 electromagnetic effects; the 4.5 links are collected in **A.2 ⑧**. Everything here is for understanding — in the exam, write the syllabus statements from Part 2.
>
> 🚀 **Skip this whole appendix on your first pass.**

### A.1 Charge, electric fields and static electricity (4.2.1)

**① The nature and quantisation of charge**

- Charge is an **intrinsic property** of matter, like mass. The force between charges is the **electromagnetic force**, one of the fundamental interactions.
- Charge is **quantised**: every charge is a whole-number multiple of the **elementary charge** `e = 1.60 × 10⁻¹⁹ C`, i.e. `Q = ±ne` (n = 1, 2, 3 …). You cannot have half an electron's charge on an object.
- Charge is **conserved**: it can be transferred, but the total charge of an isolated system never changes. Rubbing **separates** charge; it does not create it.
- 1 C is a very large charge: about `6.25 × 10¹⁸` electrons. Static charges in the lab are usually µC or smaller, yet their voltages can be thousands of volts.

**② Atomic structure and charging by friction**

- An atom has a small, dense **nucleus** (protons, charge +e; neutrons, neutral) surrounded by **electrons** (charge −e); a neutral atom has equal numbers of protons and electrons.
- A proton is about **1836 times** heavier than an electron and is bound in the nucleus by the strong force. Rubbing cannot remove protons, so **only electrons move**.
- Different materials hold their outer electrons with different strengths (**electron affinity**). In the **triboelectric series**, glass tends to lose electrons (become +) and polythene/plastic tends to gain them (become −).
- Friction does **work**: pressing and rubbing brings surfaces into close contact and supplies energy for electrons to transfer; humidity can conduct the charge away, so dry conditions work best.
- ⚠️ 0625 only requires "electrons are transferred"; the triboelectric series and numerical values are not examined.

**③ Conductors, insulators and free electrons**

- In a metal, the outermost electrons are **delocalised** and can move through the whole lattice — these **free electrons** carry charge.
- In an insulator, electrons are **bound** to atoms/molecules; charge stays where it is placed. This is why friction charging uses insulators.
- Ionic solutions (salt water, acids) conduct with **ions**; gases conduct only when ionised (spark/discharge).
- Extension: the **band model** — metals have overlapping conduction/valence bands; insulators have a wide band gap (several eV); semiconductors have a small gap (~1 eV), so heat/light can excite electrons into the conduction band (this explains the thermistor and LDR in 4.3).
- ⚠️ The band model is beyond 0625; only the free-electron model is required.

**④ Induction, polarisation and the electroscope**

- A charged rod near a neutral **conductor** pushes/pulls free electrons: the near side gets the opposite charge, the far side the same charge — **electrostatic induction**.
- Near a neutral **insulator**, each atom's electron cloud is slightly distorted — **polarisation**; the near side is attracted.
- This is why a charged balloon attracts neutral paper: **attraction alone does not prove opposite charge**.
- **Electroscope**: metal disc/rod + thin gold leaf. If rod and leaf carry the **same sign**, they repel and the leaf diverges; more charge → larger angle.
- Charging by **contact** gives the electroscope the **same** sign as the rod. Charging by **induction** (bring rod near → earth the disc → remove earth → remove rod) gives the **opposite** sign.

**⑤ Electric fields and field lines**

- The electric field transmits the force: a charge affects the space around it, and another charge in that space feels a force without touching.
- **Field strength** `E = F/Q` (N/C): force per unit positive charge; it is a **vector**, along the force on a **positive** charge.
- **Field-line rules**:
  - tangent = field direction; spacing = strength (closer = stronger);
  - they start on **positive** charge and end on **negative** charge (or infinity);
  - they **never cross** (the field has only one direction at a point);
  - they meet a conductor surface at **right angles**, and the field inside a conductor in electrostatic equilibrium is **zero** (this is why a metal box shields its interior — a **Faraday cage**).
- **Point charge / charged sphere**: radial field; outside a uniformly charged conducting sphere the field is as if all charge were at the centre.
- **Parallel plates**: **uniform field** from the + plate to the − plate; `E = V/d` (extension; no calculation required in 0625).
- **Coulomb's law** (extension): `F = kQ₁Q₂/r²`, `k ≈ 9.0 × 10⁹ N·m²/C²`; double one charge → double force; double the distance → force /4. Not required in 0625.

**⑥ Uses and dangers of static charge**

- **Lightning conductor**: a pointed earthed metal rod provides a safe path for charge to flow to the ground.
- **Earthing tankers/aircraft**: charge from friction is conducted to the ground before it can spark and ignite fuel.
- **Electrostatic precipitator / paint spraying / photocopier**: charged particles are attracted to an oppositely charged surface.
- **Dangers**: sparks can ignite flammable vapours and damage electronic components; a charged object can give a shock.
- **Reducing static**: earthing, higher humidity, antistatic materials.

### A.2 Electricity and magnetism: one interaction

- "Electric field" and "magnetic field" are not two unrelated things: they are two parts of one **electromagnetic field**. Whether a field looks "electric" or "magnetic" depends on **relative motion**.

| Situation | Why only one field shows |
|---|---|
| **Current-carrying wire** | Charges moving → E + B expected. The wire is neutral, so **outside** the E fields cancel and the same-direction B fields add → net B only. **Inside** the wire an E field along it still drives the current (`E = V/L`). |
| **Permanent magnet** | Electron **spin** (plus some orbital motion) gives each atom a magnetic moment; **domains** align through exchange interaction → macroscopic B. Neutral atoms → no net E outside. |
| **Electromagnetic wave** | Only **accelerating/oscillating** charges radiate E + B. Once produced, E and B sustain each other and travel through vacuum at `c` — **no medium needed**. |
| **Changing E → B** | A changing E acts like a current (**displacement current**), so it produces B even where no charge is moving. |
| **Changing B → E** | A changing B **induces** an E field around it (Faraday). A new E appears; the existing E does not merely "change". |
| **Moving magnet** | Moving the magnet makes B at each point change with time (changing flux) → induced E in the conductor → current only if the circuit is closed. Only **relative motion** matters. |

| Rule | Statement |
|---|---|
| **Stationary charge → E** | A charge at rest produces an electric field only. |
| **Moving charge → E + B** | A charge in motion (a current) produces both. |
| **Faraday: changing B → induced E** | A changing B induces an E field around it. |
| **In an EM wave: E ⊥ B ⊥ direction of travel** | This is a property of electromagnetic waves, not a rule for every field. |

**① Why moving charge creates a magnetic field**

- A current **is** moving charge. Oersted (1820) found that a compass needle deflects near a current-carrying wire — current creates a magnetic field (4.5.3).
- A single moving charge is the smallest "current element", so it too carries a magnetic field; a steady current is simply an enormous number of them drifting the same way.
- In a **neutral wire**, the stationary positive ions and the drifting electrons produce **equal and opposite electric fields**, so the net **transverse** E is zero; a small **longitudinal** E field (`E = V/L`) remains to drive the current. The moving electrons produce B, and their B fields add → **net B only**.
- Exam link: this is exactly why a current-carrying coil is an electromagnet (4.5.3).

**② Why a permanent magnet shows only a magnetic field**

- Atoms are electrically **neutral**, so the E fields of protons and electrons cancel. But electrons have **orbital motion** and **spin**, which act as tiny current loops and produce B.
- In a ferromagnetic material (iron, steel, nickel, cobalt) the microscopic "current loops" line up in **domains**; when domains align, their B fields add to give a strong macroscopic field.
- So a magnet is **ordered microscopic currents**, not a separate kind of "magnetic charge". No magnetic monopole has ever been found.
- Exam link: this is Ampère's idea — "magnetism is electricity in motion" (4.1, 4.5.3).

**③ EM waves: E and B hand off to each other**

- A **changing** E creates B, and a **changing** B creates E; the two regenerate each other and travel through vacuum — no medium is needed.
- Like a flicked rope: the **disturbance** travels, not the rope itself; here the "rope" is the electromagnetic field.
- The wave travels at the speed of light `c ≈ 3.0 × 10⁸ m/s`; light, radio waves, microwaves, infrared, UV, X-rays and gamma rays are all EM waves (3.3).
- E and B are **perpendicular** to each other and to the direction of travel (transverse wave).
- Nuance: strictly, it is **accelerating/oscillating** charges that radiate EM waves; a charge moving at constant velocity carries its field along without radiating.

**④ A changing electric field creates a magnetic field**

- Maxwell's addition: a changing E acts like an effective current (the "displacement current"), so it produces B even where no charges are moving.
- This is the symmetry that makes self-sustaining EM waves possible: E changes → B appears → B changes → E appears → …
- Exam link: 0625 does not require this; it is the deeper reason behind 4.5.3 and 3.3.

**⑤ A changing magnetic field creates an electric field**

- Faraday: a changing B induces an **e.m.f.**, i.e. an induced E field that can drive a current in a conductor (4.5.1).
- **Faraday's law** (qualitative): if B changes in a region, an induced E field appears around it; the induced effect always **opposes** the change (Lenz's law, 4.5.1).
- This is the principle of the generator, transformer, induction cooker and wireless charging (extension).

**⑥ Why a moving magnet induces a current**

- The magnetic field is "attached" to the magnet; moving the magnet moves its field. A conductor sitting in that moving field experiences a **changing** B → induced E → current (if the circuit is closed).
- What matters is **relative motion**: "magnet moving towards coil" and "coil moving towards magnet" give the same induced current.
- This is electromagnetic induction (4.5.1), the basis of the a.c. generator (4.5.2) and the transformer (4.5.6). The d.c. motor is based on the **motor effect** (4.5.4–4.5.5), not on induction.

**⑦ Deeper view: E and B are slices of one electromagnetic field**

- Special relativity shows that E and B **transform into each other** when the observer changes frame: a pure E field in one frame appears as E + B in another.
- A charge at rest in your frame has only E; if it moves relative to you, you also measure B. "Electric" and "magnetic" are not absolute labels.
- 0625 does not require relativity; the point is conceptual: electricity and magnetism are one interaction — the **electromagnetic interaction**.

**⑧ Links to 4.5**

- 4.2.1 electric field ← **stationary** charge; 4.2.2 current ← **moving** charge.
- 4.5.1 electromagnetic induction ← changing B → E; 4.5.3 magnetic effect of a current ← moving charge → B.
- 4.5.4 force on a conductor ← B acting on moving charges; 4.5.5 d.c. motor ← B force on current.
- 4.5.6 transformer ← changing B → E (mutual induction).
- Memory line: **static charge gives E; moving charge gives E+B; changing E gives B; changing B gives E; E ⊥ B and they hand off → EM wave.**

### A.3 Current at the microscopic level (4.2.2)

**① Definition and unit**

- `I = ΔQ/Δt`: the charge crossing a section of wire per second. 1 A = 1 C/s.
- The **ampere is an SI base unit**; the coulomb is derived from it (1 C = 1 A·s).
- Current is **not used up**: in a series circuit the same current passes every point, because charge is conserved and cannot pile up.

**② Charge carriers**

- Metals: **free electrons** (about 10²⁹ per m³).
- Electrolytes: **positive and negative ions**.
- Semiconductors: **electrons and holes**.
- Gases/plasmas: **ions and electrons** (only when ionised).
- ⚠️ 0625 only requires conduction in metals; the others are for understanding.

**③ Drift velocity**

- Electrons move randomly at about **10⁶ m/s**, but in random directions → no net current.
- When a p.d. is applied, the field gives all electrons a small **drift** along the wire; collisions with the lattice limit this drift to about **mm/s or less**.
- Derivation (extension): in time `Δt`, the electrons in a volume `A v Δt` pass a section, so `Q = n A v Δt e` and `I = n A v e`, where n = free-electron density, A = area, v = drift speed, e = electron charge.
- Typical numbers (not required): copper `n ≈ 8.5 × 10²⁸ m⁻³`, 1 mm² wire at 1 A → `v ≈ 0.07 mm/s`.
- **Why the lamp lights instantly**: the **electric field** (and the energy it carries) is set up at nearly the speed of light, so electrons everywhere start drifting almost together; the slow electrons do not have to travel from the switch to the lamp.
- **In a.c.** the drift reverses each half-cycle: at 50 Hz the electron displacement amplitude is only about a **micrometre**, and the net displacement over a cycle is almost zero.

**④ The ammeter**

- Must be **in series**, because the current to be measured must pass through it.
- Its resistance should be **low** so it does not change the current; a real ammeter is a galvanometer with a small **shunt** resistor in parallel (extension).
- Connected **in parallel**, it provides a low-resistance path across the supply → very large current → blown fuse or damaged meter.
- Choose a range larger than the expected current; read analogue meters to half a division.

**⑤ Direct and alternating current**

- d.c.: direction constant (cells, batteries, d.c. generators); a.c.: direction reverses periodically (mains supply).
- Mains in the UK is about **230 V, 50 Hz**; the current reverses 100 times per second (twice per cycle).
- `T = 1/f`: at 50 Hz the period is 0.02 s.
- Extension: the quoted a.c. voltage is an **r.m.s.** value; the peak voltage is about 1.41 times larger (`V_peak = √2 V_rms`). Not required.

### A.4 Voltage, e.m.f. and internal resistance (4.2.3)

**① Voltage as energy per unit charge**

- 1 V = 1 J/C: a p.d. of 1 V means **1 J of energy is transferred per coulomb** of charge.
- e.m.f. `= W_source/Q`: energy **given to** the charge by the source (chemical → electrical).
- p.d. `V = W_component/Q`: energy **taken from** the charge by a component (electrical → other forms).
- Both have the same unit; the difference is **where** the energy transfer happens (source vs component).

**② How a source produces e.m.f.**

- **Chemical cell**: two different electrodes in an electrolyte; chemical reactions do work separating charge, so the terminals acquire a potential difference; ions migrate inside the cell to complete the circuit.
- **Generator**: electromagnetic induction (4.5) converts mechanical work into electrical energy.
- **Solar cell**: light energy → electrical energy; **thermocouple**: a temperature difference produces an e.m.f.
- Common idea: a **non-electrical** process does work per unit charge to **separate positive and negative charge**.

**③ Why "e.m.f." is not a force**

- The name is historical. e.m.f. is **energy per unit charge** (unit V), not a force (unit N).
- Correct exam wording: "work done per unit charge", not "force on charge".

**④ Internal resistance, terminal p.d. and short circuit**

- A real cell has its own **internal resistance r**; current through it causes a p.d. drop `I r` inside the cell.
- **Terminal p.d.**: `V = e.m.f. − I r` — the p.d. available to the external circuit is **less** than the e.m.f. when current flows (extension; 0625 does not require the equation).
- Open circuit (I = 0): `V = e.m.f.`; this is why e.m.f. is measured with a **high-resistance voltmeter** and no other load.
- Larger current → larger `I r` → lower terminal p.d. Short circuit (R = 0): `I = e.m.f./r` may be very large, `V = 0`.
- Energy view: `e.m.f. × I = I²R + I²r` — the source's power is shared between the external circuit and the internal resistance.

**⑤ Energy conservation in a complete circuit**

- Around a complete circuit, the energy **gained per coulomb** from the source equals the energy **lost per coulomb** in all components (including the internal resistance).
- Therefore: sum of e.m.f.s = sum of p.d.s. This is the idea behind Kirchhoff's voltage law (extension).
- This also explains why p.d.s across series components add up to the supply p.d.

**⑥ Why a voltmeter is connected in parallel**

- It measures the **p.d. across** a component, so it must be connected across that component.
- An **ideal** voltmeter has **infinite resistance**; a real one has very high resistance, so it draws almost no current and does not disturb the circuit.
- A real voltmeter is a galvanometer in series with a high **multiplier** resistor (extension).
- If connected **in series**, its high resistance nearly stops the current and it reads almost the whole supply p.d. — the circuit does not work.

**⑦ Cells in series and parallel (extension)**

- Series (same direction): e.m.f.s **add**; internal resistances add; the same current passes through each cell.
- Parallel: the e.m.f. stays the **same**; the current is shared, so the battery lasts longer.
- A reversed cell **subtracts** from the total e.m.f.

### A.5 Resistance and I–V graphs (4.2.4)

**① Resistance is a definition**

- Resistance is **defined** as the ratio of p.d. to current; it is **not** a force.
- Unit: 1 Ω = 1 V/A.
- For an **ohmic** conductor at constant temperature, R is constant, so `V ∝ I`.
- R depends on the **material, length, cross-sectional area and temperature**; for a given component at constant temperature it does not depend on V or I.
- Not all conductors obey Ohm's law: filament lamps and diodes are **non-ohmic**.

**② Microscopic origin: collisions**

- In a metal, free electrons are accelerated by the field but constantly **collide** with lattice ions, impurities and lattice vibrations (phonons).
- Each collision randomises the electron's direction, so the **drift** speed stays small and the directed kinetic energy is converted into **internal energy** (the conductor heats up).
- The steady drift is a balance: field acceleration vs collision "drag" — like an object falling at terminal velocity.
- Without collisions (e.g. in a **superconductor**), electrons would accelerate without resistance; resistance comes from the collisions.
- Extension: `R = ρ L / A`, where ρ is the **resistivity** of the material (unit Ω·m). A longer wire has more collisions; a thicker wire has more parallel paths, so R is smaller.
- Extension: Drude model gives `ρ = m / (n e² τ)` (m electron mass, n carrier density, τ mean time between collisions). Not required.

**③ Temperature dependence**

- **Metals**: temperature ↑ → lattice vibrates more strongly → more collisions → resistivity and resistance **increase**.
- **NTC thermistor** (semiconductor): temperature ↑ → many more charge carriers are released → resistance **decreases** (see 4.3).
- **Superconductors**: below a critical temperature, resistance suddenly becomes **zero**; used in MRI magnets and maglev trains (extension, beyond 0625).

**④ I–V graphs: resistor, filament lamp and diode**

- **Ohmic resistor**: straight line through the origin; `R = V/I` is constant (the gradient of a V–I graph, or 1/gradient of an I–V graph).
- **Filament lamp**: as the current rises the filament gets hotter, R rises, so the I–V curve **bends** and is not a straight line — the lamp is **non-ohmic**.
- A hot tungsten filament can have a resistance about **10 times** its cold value. That is why a lamp may fail at the instant it is switched on (a large current surge while cold) (extension).
- **Diode**: conducts in **forward** bias only after the p.d. exceeds a threshold (about 0.6–0.7 V for silicon; not required); in **reverse** bias the current is negligible; the I–V graph is far from a straight line.
- Extension (p–n junction): the junction has a **depletion region** with a built-in barrier. Forward bias lowers the barrier and lets current flow; reverse bias widens it and blocks current. 0625 only requires the I–V shape, not the mechanism.
- For non-ohmic components, `R = V/I` at a point is the **static resistance**; the gradient of the V–I graph is **not** the resistance (extension).

**⑤ Resistance experiment: the details**

- Connect the **ammeter in series** with the resistor and the **voltmeter in parallel** across it; the variable resistor changes the current so several pairs of readings can be taken.
- Plot a graph of V against I: for an ohmic resistor it is a straight line through the origin, and its gradient is R. Alternatively calculate `R = V/I` for each pair and average.
- **Why several readings**: to reduce random error, check whether the component is ohmic, and detect heating effects.
- **Avoid heating**: keep the current small and switch off between readings; a hot resistor has a different resistance, especially a filament lamp.
- Other errors: contact resistance at connections, meter resistance (the voltmeter draws a little current; the ammeter adds a little resistance), and reading errors (parallax).
- The voltmeter must be **high resistance** and the ammeter **low resistance** so the meters disturb the circuit as little as possible.

**⑥ Series and parallel preview**

- **Series**: the same current passes both resistors and the p.d.s add → `R_total = R₁ + R₂ + …`.
- **Parallel**: the same p.d. is across both and the currents add → `1/R_total = 1/R₁ + 1/R₂ + …`; more paths make the total resistance **smaller** than either branch.
- These rules follow from charge conservation and energy conservation, and are treated fully in 4.3.

### A.6 Power, energy and transmission (4.2.5)

**① Where `P = IV` comes from**

- Power is the **rate of energy transfer**: `P = W / t`.
- Since `V = W / Q` and `I = Q / t`: `P = W/t = (W/Q)(Q/t) = V I`.
- Units: `1 W = 1 J/s = 1 V·A`.
- `P = IV` is the definition of electrical power and is always valid; the other forms below need `V = IR`.

**② Other forms of electrical power**

- Using `V = I R`: `P = I² R`.
- Using `I = V / R`: `P = V² / R`.
- All three are equivalent for a resistor; choose the one whose quantities you know. For a fixed supply p.d. (e.g. mains), `P = V²/R` is convenient; for a fixed current (e.g. a series circuit), `P = I²R` is convenient.

**③ Joule heating**

- Every component with resistance converts some electrical energy into **internal energy** (heat): `E = I² R t`.
- In a **heater** or lamp filament this is the intended transfer; in cables and transmission lines it is **wasted** energy.
- This is why cables warm up, why a fuse melts, and why high-voltage transmission is used (4.5.6).

**④ The kilowatt-hour and cost**

- `E = P t`; if P is in **kW** and t in **hours**, E is in **kWh**.
- `1 kWh = 1 kW × 1 h = 1000 W × 3600 s = 3.6 × 10⁶ J`.
- A kWh meter measures the **energy used**, not the power; cost = number of kWh × price per kWh.
- Example: a 2 kW heater used for 3 h uses 6 kWh; at ¥0.50 per kWh the cost is ¥3.00.

**⑤ Power vs energy, ratings and fuses**

- **Power** is a rate (W); **energy** is a total (J or kWh). They are not interchangeable.
- A device's **power rating** is power at the stated supply p.d.; actual power depends on the supply (`P = V²/R` for a resistor).
- Fuse rating: `I = P / V`; choose the next standard fuse rating **above** the normal current (see 4.4).
- Efficiency: `efficiency = useful energy output / total energy input × 100%`.

**⑥ High-voltage transmission preview**

- For the same transmitted power, a higher voltage means a **smaller current** (`P = IV`).
- Lower current means much less heating loss in the cables, because `P_loss = I² R`.
- This is why transformers step the voltage up for transmission and down again for domestic use.

**⑦ Measuring energy**

- A **joulemeter** measures energy in joules directly; a **kWh meter** measures energy in kWh.
- Energy transferred can also be calculated from power and time: `E = P t` (or `E = I V t`).

### A.7 What is covered, and what comes next

| Section | Covered in this appendix? |
|---|---|
| 4.2.1 charge / electric fields | ✅ A.1 |
| 4.2.2 current | ✅ A.3 |
| 4.2.3 e.m.f. / p.d. | ✅ A.4 |
| 4.2.4 resistance / I–V graphs | ✅ A.5 |
| 4.2.5 power / energy | ✅ A.6 |
| 4.3 circuits, 4.4 safety, 4.5 electromagnetic effects | ❌ not written — use Part 2 for the exam content, and A.2 ⑧ for the links into 4.5 |

> The forward references to 4.5 inside A.2 are **cross-links to Part 2**, not promises of another appendix section.
