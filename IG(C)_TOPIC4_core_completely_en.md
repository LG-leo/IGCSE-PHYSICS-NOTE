# IGCSE Physics 0625 – Topic 4: Electricity and Magnetism — Core Only Edition

> **Core-only edition.** Same source as the `(E)` edition: only the Core-tier statements of the 0625 syllabus are kept (Core and Extended are two tiers of one syllabus, not a “full → abridged” pair); Supplement, Extension and not-examined content has been removed.
> 📘 **Learning-order edition:** Part 2 uses the same Core content as `IG(C)_TOPIC4_core_en.md`; only the order differs. The differences from the syllabus-order edition are:
>
> ① Part 2 reordered into learning order (section numbers stay as syllabus numbers); ② one preamble added to Part 2; ③ one opener added to 4.5; ④ *Study order* / *Hard prerequisites* columns added to Part 1; ⑤ the Part 1 memory hook moved below the table, now phrased in syllabus order; ⑥ a **Core-only** quick formula chooser added to Part 3 (this file had none before; the Chinese original listed Supplement equations too); ⑦ the duplicated Chinese line at the top of this file deleted.
>
> Both editions were produced by the same commit (`e7f1bbf`) and are kept in sync. That same commit also **corrected the syllabus-order edition** (`end effects`, `brushes`, example numbering, the `¥0.50` kettle cost), so it was not “unchanged”.
> Section-level *Common traps* are omitted; the chapter's Core trap list is in Part 4.

- 这份笔记由 LG-leo 整理和维护。如果你觉得这份笔记对你有帮助，欢迎在 GitHub 上关注我或给我一个 ⭐，这能帮助我持续产出更多免费的学习资源。
- 我的其他课程笔记：https://github.com/LG-leo?tab=repositories
- This note is maintained by LG-leo. If you find it helpful, feel free to follow me or leave a ⭐ on GitHub. It helps me keep producing more free study resources. Check out my other notes: https://github.com/LG-leo?tab=repositories
- 🇨🇳 国内镜像（GitCode）：https://gitcode.com/oiiioiiiooiiioio/IGCSE_physics_note

> ⚠️ **A note on AI chat tools for this chapter.** **Do not use GPT to study this chapter.** In testing (Dec 2026) GPT was the only assistant that gave *confident but wrong* explanations here: it silently fixes a quantity you never fixed (for example, treating the power wasted in the cable as a constant and then “deducing” that the cable resistance must increase), and it covers the missing premise with hedging. Claude, DeepSeek, Qwen, GLM and MiniMax did **not** do this in the same tests. If you ask GPT anyway, make it state **which quantity is fixed and which quantity changes** before it answers, and check every formula against this note or the syllabus — **a formula that cannot be derived from a syllabus statement or from two known equations does not exist.**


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
| 4.5.3 | Magnetic effect of a current | 电流的磁效应 | ⑤ | 4.1, 4.2.2 |
| 4.5.4 | Force on a current-carrying conductor | 磁场对通电导体的力 | ⑥ | 4.5.3 |
| 4.5.5 | The d.c. motor | 直流电动机 | ⑦ | 4.5.4 |
| 4.5.6 | The transformer | 变压器 | ⑩ | 4.5.1, 4.2.5, 4.1 |

> **How to read this table:** rows stay in **syllabus order**, so any syllabus point can be looked up directly. The *Study order* column gives the reading sequence used in Part 2. A `—` in that column marks a heading, not a teaching unit. Rows that share a number are studied as one stage; inside 4.2, keep the 4.2.1 → 4.2.5 order. Study order ⑨ is 4.5.2 (Supplement only, omitted here), which is why the numbering jumps from ⑧ to ⑩.

> 🗺️ **Study path:** ①4.2 → ②4.3 → ③4.4 → ④4.1 → ⑤4.5.3 → ⑥4.5.4 → ⑦4.5.5 → ⑧4.5.1 → ⑩4.5.6 (⑨ = 4.5.2, Supplement only, omitted here).

> Note: this edition contains only Core content; Supplement material is not included.

> 🧠 **Memory hook (syllabus order):** magnetism (4.1) → electrical quantities (4.2) → circuits (4.3) → safety (4.4) → electromagnetic effects (4.5). Use it the night before the exam; for day-to-day study follow the *Study order* column above.

---

## Part 2: Knowledge Points

> **This part is arranged in study order, not syllabus order.** Section numbers are still the syllabus numbers, so `4.5.3` appears before `4.5.1`. To look up a syllabus point, use the table in Part 1.

### 4.2 Electrical Quantities

- 4.2 answers five questions about charge: **how much** (Q), **how fast it flows** (I), **how much energy each unit charge carries or gives up** (e.m.f. and p.d.), **how hard the flow is** (R), and **how fast energy is transferred** (P).

#### 4.2.1 Electric Charge

- Two types of charge: **positive** and **negative**.
- **Like charges repel, unlike charges attract**.
- A **neutral** object contains **equal amounts** of positive and negative charge — it is not "charge-free".
- **Charging by friction**: rub insulators together, e.g. a plastic rod or balloon attracts small pieces of paper; an **electroscope** can detect the charge.
- **The mechanism**: only **negative charge (electrons)** is transferred; protons do not move.
  - Losing electrons → positive charge; gaining electrons → negative charge.
  - The two objects receive **equal and opposite** charges.
- **Electroscope (detection only)**: touching the cap with a charged object **transfers** charge to the electroscope; bringing a charged object near also makes the leaf diverge. A **bigger angle means more charge**. How the charge redistributes inside the electroscope (cap opposite / leaf same) is *beyond the Core syllabus* and is **not required**.
- **Conductors vs insulators experiment**: test whether charge can move through different materials.
- **Electron model**:
  - Conductors (copper, aluminium, graphite) have **free electrons** that can move;
  - Insulators (plastic, glass, dry wood) have electrons that are not free to move.

  - **Electric field strength `E` is a *vector*** *(Supplement 4.2.1 items 8–10)*: a field is a region where a charge experiences a force, and the field direction is the direction of the force on a **positive** charge. The formula `E = F/Q` is **not in the 0625 syllabus** (A-Level only) — do not use it in your answers.

#### 4.2.2 Electric Current

- Electric current is the **rate of flow of charge**.
- **Ammeter**: connected **in series**; analogue and digital ammeters have different ranges.
- **Electrical conduction in metals**: the metal's **free electrons** move fast but **at random**, so by themselves they carry **no net current**. A p.d. across the wire pushes them along it in **one direction**; this slow overall **drift** on top of the random motion is the current.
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

#### 4.2.3 Electromotive Force and Potential Difference

- **e.m.f.**: the electrical work done by a source in moving **unit charge** around a **complete circuit**; measured in **volts (V)**.
- **p.d.**: the work done by **unit charge** as it passes through a **component**; measured in **volts (V)**.
- **Voltmeter**: connected **in parallel** across the component or supply; analogue and digital voltmeters have different ranges.

#### 4.2.4 Resistance

- `R = V / I`, unit **ohm (Ω)**.
- **Experiment to determine resistance**:
  - ammeter in series with the resistor; voltmeter in parallel across it;
  - use a variable resistor to obtain several pairs of V and I;
  - calculate `R = V / I` for each pair.
- **Qualitative relationship for a metallic wire**:
  - the longer the wire, the greater the resistance;
  - the greater the cross-sectional area, the smaller the resistance.

#### 4.2.5 Electrical Energy and Electrical Power

- Circuits transfer energy from a source (cell or mains supply) to components and then to the surroundings.
- Power: `P = I V`, unit **watt (W)**.
- Energy: `E = I V t`, unit **joule (J)**.
- **Kilowatt-hour (kWh)**: a practical unit of energy; `1 kWh = 3.6 × 10⁶ J`.
- **Definition**: the energy transferred by a 1 kW appliance operating for 1 hour (`1 kWh = 1000 W × 3600 s = 3.6 × 10⁶ J`).
- Cost: `cost = energy used in kWh × price per kWh`.

### 4.3 Electric Circuits

#### 4.3.1 Circuit Diagrams and Circuit Components

**Core: recognise the symbols and know how the components behave**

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
| thermistor (NTC only) | resistance **decreases** as temperature increases; **NTC** = **negative temperature coefficient** — heating releases more charge carriers, so the resistance falls |
| LDR (light-dependent resistor) | resistance **decreases** as light intensity increases |
| lamp | electrical energy → light/heat |
| motor | electrical energy → kinetic energy |
| bell | electrical energy → sound |
| ammeter | measures current; connected **in series** |
| voltmeter | measures p.d.; connected **in parallel** |
| magnetising coil | produces a magnetic field when current flows |
| transformer | changes an alternating voltage |
| fuse | melts when current is too large |
| relay coil | electromagnetic switch |

> 📌 The official list of symbols is **0625 syllabus p.49 “Electrical symbols”** — compare drawings with that page. Publishers differ in stroke details (e.g. how the fuse line and the transformer coils are drawn); if a paper shows a symbol, recognise it from that page rather than from one textbook.

- **Draw and interpret circuit diagrams** containing the components listed above.

#### 4.3.2 Series and Parallel Circuits

- In a series circuit the **current is the same at every point**.
- Construct and use series and parallel circuits.
- Sources in series: the combined e.m.f. is the sum of the individual e.m.f.s **when they are connected in the same direction**; a reversed cell subtracts from the total.
- Resistors in series: `R = R₁ + R₂ + …`
- In a parallel circuit, the **current from the source is larger than the current in each branch**.
- The combined resistance of two resistors in parallel is **less than the resistance of either resistor**.
- **Advantages of connecting lamps in parallel**: each lamp receives the full supply p.d.; if one lamp fails, the others continue to work; lamps can be switched independently.

#### 4.3.3 Action and Use of Circuit Components

- For a constant current, the p.d. across a conductor increases as its resistance increases (`V = IR`).

### 4.4 Electrical Safety

- **Hazards**:
  - damaged insulation;
  - overheating cables;
  - damp conditions;
  - excess current from overloading plugs, extension leads, single and multiple sockets on a mains supply.
  - Why they are dangerous: damaged insulation exposes the live conductor; overheating melts the insulation and may start a fire; damp conditions lower the resistance of the body, so at the same voltage a larger current flows through it and the shock is more dangerous.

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
- If the switch were placed in the neutral wire, the lamp would still be connected to the live wire when switched off, so a person changing the bulb could be electrocuted.
- **Fuse**: melts when the current is too large; its rating should be **slightly greater** than the normal operating current.
- **Mechanism**: a current larger than the rating heats the fuse wire until it melts, breaking the circuit before the cables overheat.
- The fuse, like the switch, must be fitted in the **live** wire; in the neutral wire the appliance would still be connected to the live wire after the fuse had blown.
- **Trip switch**: switches off the circuit when there is excess current or a fault; it can be reset.
- **Mechanism**: the excess current operates an electromagnet (or heats a bimetallic strip), which releases a spring-loaded latch, so the contacts open in a fraction of a second.
- **Casing safety**:
  - **Fault path:** the insulation fails → the live wire touches the metal casing → the casing is at a high potential → a person touching it drives a current through the body to earth (electric shock).
  - **So a metal casing must be earthed:** earthing holds the casing at earth potential and lets a large current flow through the earth wire to blow the fuse or trip the switch, so the supply is cut off.
  - **Or the appliance is double-insulated:** an insulating casing means a single fault cannot make the casing live, so no earth wire is needed.
- A fuse without an earth wire still protects the circuit and cabling of a double-insulated appliance.

### 4.1 Simple Phenomena of Magnetism

- Magnetic poles: **north (N)** and **south (S)**; **like poles repel, unlike poles attract**.
- Magnets attract **magnetic materials** (iron, steel, nickel, cobalt); they do not attract non-magnetic materials such as copper, aluminium, plastic, glass and wood.
- **Induced magnetism**: a magnetic material placed near a magnet becomes magnetised; the end nearest the magnet acquires the **opposite polarity**.
- **Temporary vs permanent magnets**:
  - **Soft iron**: easily magnetised and easily demagnetised → used for **electromagnet cores**.
  - **Steel**: harder to magnetise but retains magnetism → used for **permanent magnets**.
- **Magnetic field**: a region in which a magnetic pole experiences a force.
- **Direction of a magnetic field** at a point: the direction of the force on the **N pole** placed at that point.
- **Field lines around a bar magnet**: outside the magnet they go from **N to S**; inside they go from S to N; field lines **never cross**.
- **Plotting**: iron filings show the pattern; a **plotting compass** shows the direction.
- **Uses**:
  - Permanent magnets: compasses, permanent magnets in loudspeakers, door catches, fridge magnets.
  - Electromagnets: cranes, relays, motors, generators, loudspeaker coils.

### 4.5 Electromagnetic Effects

This section is arranged in cause-and-effect order: a current creates a magnetic field (4.5.3); a current in a magnetic field experiences a force (4.5.4); that force turns a motor (4.5.5). Then reverse the arrow: a changing field induces an e.m.f. (4.5.1), which is the principle of the transformer (4.5.6).

> Note: **4.5.2 The a.c. Generator** is Supplement only and is omitted from this Core edition.

#### 4.5.3 Magnetic Effect of a Current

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

#### 4.5.4 Force on a Current-Carrying Conductor

- A current-carrying conductor in a magnetic field experiences a **force** (motor effect).
- Experiment: a wire between magnet poles moves when current flows; reversing either the current or the field reverses the force.

#### 4.5.5 The d.c. Motor

- A current-carrying coil in a magnetic field may experience a **turning effect**.
- The current in the two sides of the coil flows in **opposite directions**, so the forces on those two sides act in **opposite directions**; the pair of forces forms a **couple** that turns the coil.
- The turning effect is increased by: **more turns on the coil, a larger current, a stronger magnetic field**.

![Equal and opposite forces on the two sides of the coil form a couple, so the coil turns (split-ring commutator not shown)](images/topic4_motor_couple.png)

#### 4.5.1 Electromagnetic Induction

- An e.m.f. is induced in a conductor when it **moves across a magnetic field** (cuts field lines) or when the **magnetic field linking it changes**.
- Experiment: moving a magnet into or out of a coil causes a galvanometer to deflect.
- **Factors affecting the magnitude of the induced e.m.f.**: speed of movement, strength of the magnetic field, number of turns on the coil.

#### 4.5.6 The Transformer

- Construction: **soft-iron core** + primary coil + secondary coil.
- Terms: **step-up** (`N_s > N_p`) and **step-down** (`N_s < N_p`).
- `V_p / V_s = N_p / N_s`.
- Used in **high-voltage transmission** of electricity.
- **Advantage of high-voltage transmission**: for the same power, a higher voltage means a smaller current, so less energy is wasted as heat in the cables.
- **Two different powers — do not mix them up.** Only two things need names: the **cable** that carries the current, and the **device** that uses the energy.
  - `V_line × I` is the power **reaching the device**; the line voltage is **not** the p.d. across the cable.
  - The power **wasted as heat in the cable** depends on the **current** and on the **cable's own resistance**, so a smaller current (higher transmission voltage, same power) wastes far less energy.
  - The cable's resistance is **not** the device's resistance; the two must never be put into one equation.

---

## Part 3: Equations and Constants

| Quantity | Equation | Unit |
|---|---|---|
| Resistance definition (rearranged as `V = IR`, valid for a metallic conductor at constant temperature) | `R = V / I` | Ω, V, A |
| Electrical power | `P = I V` | W, A, V |
| Electrical energy | `E = I V t` | J, A, V, s |
| Energy from power | `E = P t` | J, W, s |
| Power in a resistor — **Supplement, not in the Core paper** | `P = I² R` | W, A, Ω |
| Power in a resistor, p.d. form — **Supplement, not in the Core paper** | `P = V² / R` | W, V, Ω |
| Kilowatt-hour | `1 kWh = 3.6 × 10⁶ J` | kWh, J |
| Resistors in series | `R = R₁ + R₂ + …` | Ω |
| Transformer voltage ratio | `V_p / V_s = N_p / N_s` | V, turns |

> ⚠️ **Symbol alert:** `E` can mean e.m.f. or electrical energy; write the quantity name next to the symbol.

### 3.1 Choosing the right equation

| The question gives you… | Think of… | Watch out |
|---|---|---|
| voltage V and current I | `R = V/I` | use the p.d. across that component |
| V, I and t | `E = I V t` | or find `P = IV` first and multiply by t |
| power P and time t | `E = P t` | use kW and h for kWh; W and s for J |
| current I and resistance R | `P = I²R` — **Supplement** | cable-heating questions only, not Core |
| voltage V and resistance R | `P = V²/R` — **Supplement** | not needed in the Core paper |
| a series circuit | same I; V adds; R adds | finding total resistance first is often easiest |
| a transformer | `Vp/Vs = Np/Ns` | a.c. only |
> ⚠️ **Kept on purpose:** “p.d. adds in series” and “p.d. is the same across parallel branches” are formally **Supplement 4.3.2 8(b)(c)**, but they are needed to reason about circuits (e.g. why parallel lamps each get the full supply p.d., which is the expected answer to Core 4.3.2 7). Know them; just do not quote them as a Core statement.

> 🇬🇧 **Quick formula chooser (Core only):** given `V` and `I` → `R = V/I`; given `V`, `I` and `t` → `E = IVt`; given `P` and `t` → `E = Pt`; series → same `I`, add `V` and `R`; parallel → same `V`, add `I`; transformer → `Vp/Vs = Np/Ns`.
>
> ⚠️ `Q = It`, `W = QV`, `P = I²R`, `P = V²/R` and the parallel formula `1/R = 1/R₁ + 1/R₂` are **Supplement** only — not part of this Core edition.

> ⚠️ **`P = V²/R` — which `V`?** `V` must be the p.d. **across that particular resistor**, not the supply p.d. — unless the two happen to be equal.
> - **Series:** the supply p.d. is **shared**, so using it overstates `P`. Example: 12 V across two 6 Ω resistors in series → total 12 Ω → `I = 1 A`; each resistor has only 6 V across it, so `P = 6²/6 = 6 W`. Using 12 V would give `12²/6 = 24 W` — **four times too big**.
> - **Parallel:** each branch *does* have the **full supply p.d.** across it, so there `V` = supply p.d. is correct for that branch.
> - **Safer route:** if you know the current through the resistor, use `P = I²R` — in a series branch that current is the same everywhere, so there is no ambiguity.
> *(In the syllabus, `P = I²R` appears only in **4.5.6 Supplement 8**, and `P = V²/R` does not appear at all. 4.2.5 has an empty Supplement column, so neither is examined in the Core paper.)*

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
- Ammeter in **series**; voltmeter in **parallel**.
- e.m.f. and p.d. are both work per unit charge, but e.m.f. is the energy **given** to the charge by the source and p.d. is the energy **transferred from** the charge in a component.
- In series the **current** is the same at every point; the **p.d. is shared** in proportion to resistance.
- The combined resistance of two resistors in parallel is **less than either resistor** — more paths, smaller total resistance.
- Thermistor (**NTC**): temperature ↑ → resistance ↓.
- LDR: light intensity ↑ → resistance ↓.
- The **fuse and the switch** must be on the **live** wire, never the neutral.
- The **earth** wire is a safety wire: it carries current only when there is a fault.
- A transformer works only with **alternating** current, because it needs a changing magnetic flux.
- An e.m.f. is induced only when the conductor **cuts field lines** or the **flux through the circuit changes** — a steady field induces nothing.

---

## Part 5: Keyword Glossary

| Keyword | Definition |
|---|---|
| **Magnetic pole** | region of a magnet where the magnetic force is strongest (N or S) |
| **Induced magnetism** | magnetisation of a magnetic material placed near a magnet |
| **Temporary magnet** | soft iron; easily magnetised and demagnetised |
| **Permanent magnet** | steel; retains its magnetism |
| **Magnetic field** | region in which a magnetic pole experiences a force |
| **Magnetic field line** | imaginary line showing the direction and strength of a magnetic field |
| **Electric charge** | positive or negative charge |
| **Electric current** | rate of flow of charge |
| **e.m.f.** | work done by a source per unit charge around a complete circuit |
| **p.d.** | work done per unit charge through a component |
| **Resistance** | `R = V/I`; unit ohm (Ω) |
| **Series circuit** | single path; current is the same everywhere |
| **Parallel circuit** | branches; p.d. is the same across each branch |
| **Thermistor** | **NTC** = **negative temperature coefficient**: resistance decreases as temperature increases, because heating releases more charge carriers |
| **LDR** | light-dependent resistor: resistance decreases as light intensity increases |
| **Relay** | switch operated by an electromagnet |
| **Live / neutral / earth** | the three wires of a mains circuit; earth is for safety |
| **Fuse** | safety device that melts when the current is too large |
| **Double insulation** | insulating casing; no earth connection needed |
| **Electromagnetic induction** | induced e.m.f. when a conductor cuts field lines or flux changes |
| **Transformer** | changes an alternating voltage; `V_p/V_s = N_p/N_s` |

---

## Part 6: Final Self-check

1. Can you explain pole forces, induced magnetism, and the difference between soft iron and steel?
2. Do you know the direction of field lines and how to plot them?
3. Can you explain charging by friction (electron transfer) and the electron model of conductors/insulators?
4. Do you know the correct meter connections (ammeter in series, voltmeter in parallel)?
5. Can you define e.m.f. and p.d.?
6. Can you use `R = V/I` and describe the resistance experiment?
7. Do you know the series and parallel current and p.d. rules?
8. Can you explain live/neutral/earth, switch/fuse positions, double insulation and earthing?
9. Can you explain electromagnetic induction and when an e.m.f. is induced?
10. Do you know the turning effect on a current-carrying coil, the d.c. motor, and the transformer voltage ratio?
