# IGCSE Physics 0625 – Topic 1: Motion, Forces and Energy — Core Only Edition

> **Core-only edition.** Same source as the `(E)` edition: only the Core-tier statements of the 0625 syllabus are kept; Supplement, Extension and not-examined content has been removed.
> Section-level *Common traps* are omitted; the chapter's Core trap list is in Part 4.
> 本文件只保留考纲 **Core** 层级内容，与 `(E)` 版同源。

- 这份笔记由 LG-leo 整理和维护。如果你觉得这份笔记对你有帮助，欢迎在 GitHub 上关注我或给我一个 ⭐，这能帮助我持续产出更多免费的学习资源。
- 我的其他课程笔记：https://github.com/LG-leo?tab=repositories
- This note is maintained by LG-leo. If you find it helpful, feel free to follow me or leave a ⭐ on GitHub. It helps me keep producing more free study resources. Check out my other notes: https://github.com/LG-leo?tab=repositories
- 🇨🇳 国内镜像（GitCode）：https://gitcode.com/oiiioiiiooiiioio/IGCSE_physics_note

---

## Before You Start

This topic assumes you already know the four things below. If not, spend ten minutes on them first — otherwise the formulae will look familiar but the answers will still be wrong.

1. **Units**: 1 m = 100 cm = 1000 mm, 1 kg = 1000 g. Convert to the base unit *before* you calculate, and always write the unit with the answer.
2. **Rearranging a formula**: `v = s / t` also gives `s = v t` and `t = s / v`. Every Core formula in this topic is a three-term relationship like this.
3. **Reading a graph**: the gradient means "vertical quantity per horizontal quantity"; the area under the line means "vertical x horizontal". A distance–time graph is not a picture of the journey.
4. **Mass vs weight**: mass (kg) is the amount of matter; weight (N) is the pull of gravity on that mass. Different ideas, different units.

> 🧠 **In one sentence:** describe motion with `v = s / t` and graphs → explain what changes motion (forces, moments, pressure) → account for the work, energy and power involved.

## Part 1: Syllabus Structure

| No. | Content | Chinese |
|-----|---------|---------|
| 1.1 | Physical quantities and measurement techniques | 物理量与测量技术 |
| 1.2 | Motion | 运动 |
| 1.3 | Mass and weight | 质量与重量 |
| 1.4 | Density | 密度 |
| 1.5 | Forces | 力的作用 |
| 1.5.1 | Effects of forces | 力的效果 |
| 1.5.2 | Turning effect of forces | 力矩 |
| 1.5.3 | Centre of gravity | 重心 |
| 1.7 | Energy, work and power | 能量、做功与功率 |
| 1.7.1 | Energy | 能量 |
| 1.7.2 | Work | 功 |
| 1.7.3 | Energy resources | 能源资源 |
| 1.7.4 | Power | 功率 |
| 1.8 | Pressure | 压力 |

> Note: this edition contains only Core content; Supplement material is not included.

---

## Part 2: Knowledge Points

### 1.1 Physical Quantities and Measurement Techniques

- Use **rulers** and **measuring cylinders** to find a length or volume.
  - Read a measuring cylinder with the eye level with the **bottom of the meniscus**.
- Use **clocks and digital timers** to measure a variety of time intervals.
- Determine an average value for a small distance or short interval by **measuring multiples**, including the **period of a pendulum**:
  - measure the total time t for n complete oscillations; `T = t/n`.
  - Repeating a reading and taking the mean spreads out **random error**: readings fall on both sides of the true value, so the average is closer to it.

### 1.2 Motion

- **Speed**: distance travelled per unit time, `v = s / t`.
- **Velocity**: speed in a given direction.
- **Average speed**: `average speed = total distance travelled / total time taken`.
- Sketch, plot and interpret **distance–time** and **speed–time** graphs:
  - distance–time: horizontal line → at rest; straight line → constant speed; curve → accelerating/decelerating;
  - speed–time: horizontal line → constant speed; straight line → speed changing steadily; curve → speed changing at a changing rate.
- Calculate speed from the **gradient** of a straight section of a distance–time graph.
- Calculate distance from the **area under** a speed–time graph (for constant speed or constant acceleration).
  - Why area = distance: `distance = speed × time`, and on the graph speed × time is exactly height × base — the rectangle under a horizontal line.
- The acceleration of free fall `g` near the Earth's surface is approximately constant, about **9.8 m/s²**.

### 1.3 Mass and Weight

- **Mass**: the quantity of matter in an object at rest relative to the observer; unit kg.
- **Weight**: the gravitational force acting on an object with mass; unit N, directed vertically downwards.
- **Gravitational field strength**: `g = W / m`, unit **N/kg**; it is equivalent to the **acceleration of free fall** (m/s²).
  - Unit bridge: `1 N/kg = 1 (kg m/s²) / kg = 1 m/s²`, so N/kg and m/s² are two names for the same quantity.
  - Meaning: `g` is the weight on each 1 kg of mass — at 9.8 N/kg every kilogram is pulled down with 9.8 N.
- Balances can be used to compare masses/weights.

### 1.4 Density

- **Density**: mass per unit volume, `ρ = m / V`; units kg/m³ or g/cm³.
- Determine density:
  - **liquid**: mass with a balance, volume with a measuring cylinder;
  - **regular solid**: mass with a balance, dimensions with a ruler;
  - **irregular solid that sinks**: mass with a balance, volume by **displacement**.
  - Displacement, step by step: read the water level V₁, lower the object in until it is **fully submerged**, read V₂, then `V = V₂ − V₁`.
  - It must be fully under the surface: any part above the water is not measured, so V₂ − V₁ comes out too small and ρ too large.
- Use density data to determine whether an object **floats**:
  - `ρ_object < ρ_fluid` → floats;
  - `ρ_object = ρ_fluid` → suspended;
  - `ρ_object > ρ_fluid` → sinks.
  - **Suspended**: the object stays where it is put, completely under the surface — it neither rises nor sinks.
  - **Floating** is different: the object rests at the surface with part of it above the liquid.

### 1.5 Forces

#### 1.5.1 Effects of Forces

- Forces may produce changes in the **size and shape** of an object.
- Sketch, plot and interpret **load–extension graphs** for an elastic solid; describe the experimental procedure.
  - Procedure: hang the spring with no load and record its **original length**; add masses one at a time, and after each one record the length, then `extension = new length − original length`.
  - Plot load (y-axis) against extension (x-axis): a **straight line through the origin** means load is directly proportional to extension (double the load → double the extension).
  - After the line bends, extension grows faster than the load — it is still increasing, but the two are **no longer proportional**.
  - **elastic** = returns to its original shape when the load is removed; **load** = the force hung on it, in N; **extension** = the increase in length.
- Determine the **resultant** of two or more forces acting along the same straight line.
  - Same direction → add the sizes; opposite directions → subtract the smaller from the larger, and the resultant points along the larger force.
- **Newton's first law**: an object remains at rest or continues at constant speed in a straight line unless acted on by a resultant force.
- A resultant force may change an object's **speed** or **direction of motion**.
- **Solid friction**: the force between surfaces that may impede motion and produce heating.
- **Drag**: friction on an object moving through a liquid or a gas (e.g. air resistance).

#### 1.5.2 Turning Effect of Forces

- The **moment** of a force is a measure of its turning effect; `moment = force × perpendicular distance from the pivot`.
- **Principle of moments**: with one force on each side of the pivot, the sum of clockwise moments equals the sum of anticlockwise moments (e.g. a balanced beam).
- **Equilibrium**: no resultant force and no resultant moment.
- **Everyday examples**: a spanner on a nut, a door handle, a see-saw.

#### 1.5.3 Centre of Gravity

- **Centre of gravity**: the point through which the weight of an object acts.
- Experiment: use a **plumb line** to find the centre of gravity of an irregular plane lamina.
  - Steps: hang the lamina freely from one point so that it can swing; when it settles, hang a plumb line from the same point and draw that vertical line on the lamina.
  - Repeat from a second suspension point: the point where the drawn lines **cross** is the centre of gravity.
  - A **plumb line** is a fine thread with a small weight on the end; it always hangs vertically, so it marks the vertical through the point it hangs from.
- **Stability**: a lower centre of gravity and a wider base make an object more stable.

> Note: **1.6 Momentum** is Supplement only and is omitted from this Core edition.

### 1.7 Energy, Work and Power

#### 1.7.1 Energy

- Energy may be stored as: **kinetic, gravitational potential, chemical, elastic strain, nuclear, electrostatic and internal (thermal)**.
- Describe energy transfers between stores during events/processes, including transfer by:
  - **forces/mechanical work**;
  - **electrical current/electrical work**;
  - **heating**;
  - **electromagnetic, sound and other waves**.
- **Conservation of energy**: energy cannot be created or destroyed, only transferred/converted; interpret simple flow diagrams.

#### 1.7.2 Work

- Mechanical or electrical work done = energy transferred.
- `W = F d = ΔE`, where d is the distance moved in the direction of the force.

#### 1.7.3 Energy Resources

- Describe how useful energy or electrical power is obtained from:
  - **fossil fuels** (chemical energy);
  - **biofuels** (chemical energy);
  - **water**: waves, tides, hydroelectric dams;
  - **geothermal** resources;
  - **nuclear fuel**;
  - **light from the Sun → solar cells**;
  - **infrared/other electromagnetic waves from the Sun → solar panels** to heat water;
  - **wind** (ultimately driven by the Sun);
  - refer to the boiler, turbine and generator where used.
  - Chain where steam is used: fuel burns → **boiler** turns water into high-pressure steam → steam turns the **turbine** → the turbine spins the **generator** → electrical power.
  - **Fossil fuels / biofuels**: burnt in a boiler → steam → turbine → generator (coal, oil, gas, wood, biogas).
  - **Water**: waves, tides and water released from a dam turn the turbine **directly**, with no boiler; **geothermal**: steam or hot water from hot rock drives the turbine.
  - **Nuclear fuel**: fission heats the steam circuit → turbine → generator; **solar cells**: light → electricity directly; **solar panels**: infrared heats water; **wind**: moving air turns the blades → generator.
- Compare advantages/disadvantages in terms of **renewability, availability, reliability, scale and environmental impact**.
  - **Renewability / availability**: wind, solar, hydro, tidal, wave and geothermal are continually replaced; fossil and nuclear fuel are used up, and are available only where they are found or imported.
  - **Reliability**: fossil, nuclear and hydro can generate whenever demand rises; wind and solar depend on weather and time of day, so they are intermittent and need back-up supply.
  - **Scale**: one large fossil, nuclear or hydro station supplies a city (MW–GW); a roof of solar panels or one turbine is small, so many units are needed to match it.
  - **Environment**: burning fuels adds CO₂ and pollutants; nuclear leaves radioactive waste; wind, hydro and solar use land and can be noisy or spoil the view, though they add little CO₂ in use.
- Understand **efficiency** qualitatively.
  - **Efficiency** = how much of the input energy is transferred usefully, compared with the total input energy; the rest is dissipated, mostly by heating, so it is always below 100%.

#### 1.7.4 Power

- **Power**: work done per unit time, or energy transferred per unit time.
- `P = W / t = E / t`, unit W (J/s).

### 1.8 Pressure

- **Pressure**: force per unit area, `P = F / A`, unit Pa (N/m²).
- Describe how pressure varies with force and area in everyday examples (e.g. knife edge, pin).
  - Same force on a smaller area → larger pressure; a larger force on the same area → larger pressure. A sharp knife edge and a drawing pin concentrate the force on a tiny area.
- Describe qualitatively how pressure beneath the surface of a liquid changes with **depth** and **density**.
  - Why: the deeper the point, the taller the column of liquid above it, so the greater the weight pressing on each unit of area.

---

## Part 2.6: Worked examples (Core)

> 🧪 **Example 1 — average speed**: a trolley travels 150 m in 12 s. Average speed = total distance ÷ total time = 150 ÷ 12 = **12.5 m/s**.

> 🧪 **Example 2 — density**: a metal block has mass 240 g and volume 30 cm³. ρ = m ÷ V = 240 ÷ 30 = **8.0 g/cm³** (= 8000 kg/m³).

> 🧪 **Example 3 — weight**: a bag of mass 5.0 kg on the Earth. W = m × g = 5.0 × 9.8 = **49 N**.

> 🧪 **Example 4 — moment**: a 20 N force acts 0.30 m from a pivot. Moment = F × d = 20 × 0.30 = **6.0 N m**.

> 🧪 **Example 5 — pressure**: a person weighing 600 N stands on both feet, total contact area 0.030 m². p = F ÷ A = 600 ÷ 0.030 = **2.0 × 10⁴ Pa**.

> 🧪 **Example 6 — work and power**: a 200 N force pushes a box 3.0 m in 5.0 s. Work done = F × d = 200 × 3.0 = **600 J**; power = W ÷ t = 600 ÷ 5.0 = **120 W**.

## Part 3: Equations and Constants

| Quantity | Equation | Unit |
|---|---|---|
| Speed | `v = s / t` | m/s |
| Average speed | `average speed = total distance / total time` | m/s |
| Free-fall acceleration | `g ≈ 9.8 m/s²` | m/s² |
| Weight | `W = m g`; `g = W/m` | N, N/kg |
| Density | `ρ = m / V` | kg/m³ |
| Moment | `moment = F × d⊥` | N·m |
| Work | `W = F d = ΔE` | J |
| Power | `P = W / t = E / t` | W |
| Pressure | `P = F / A` | Pa |

---

## Part 4: Common Traps

| Wrong statement | Correct understanding |
|---|---|
| A micrometer screw gauge is required in 1.1 | 0625 2026–2028 does **not** require micrometer or vernier |
| Area under speed–time graph = displacement | Area = **distance** (speed–time graph has no direction) |
| Horizontal line on a distance–time graph = constant speed | Horizontal line = **at rest** |
| Mass is smaller on the Moon | Mass is unchanged; **weight** is smaller |
| 1 g/cm³ = 100 kg/m³ | 1 g/cm³ = **1000 kg/m³** |
| Moment = force × distance from pivot to force | Force × **perpendicular** distance to the line of action |
| Efficiency can reach 100% | Always less than 100% |
| Deeper water has higher pressure because there is more water | Only because **depth h** is greater (not total volume) |
| Atmospheric pressure is in 1.8 | The current 1.8 does **not** include atmospheric pressure/barometers/manometers |

---

## Part 5: Keyword Glossary

| Keyword | Definition |
|---|---|
| **Speed** | distance travelled per unit time |
| **Velocity** | speed in a given direction |
| **Average speed** | total distance ÷ total time |
| **Mass** | quantity of matter, kg |
| **Weight** | gravitational force, N |
| **Gravitational field strength** | `g = W/m`, N/kg; equals free-fall acceleration |
| **Density** | `ρ = m/V` |
| **Resultant force** | single force that has the same effect as the original forces |
| **Friction / drag** | force opposing relative motion |
| **Moment** | `F × perpendicular distance`, N·m |
| **Centre of gravity** | point through which weight acts |
| **Work done** | `W = Fd = ΔE` |
| **Power** | `P = W/t = E/t` |
| **Pressure** | `P = F/A` |

---

## Part 6: Final Self-check

1. How do you use a ruler, measuring cylinder and timer? How is a pendulum period measured?
2. Can you define speed, velocity and average speed, and use `v = s / t`?
3. What does the gradient of a distance–time graph give? What does the area under a speed–time graph give?
4. What is the difference between mass and weight? How is `g = W/m` related to 9.8 m/s²?
5. How is density measured for a liquid, a regular solid and an irregular solid? What are the floating/sinking conditions?
6. What are the effects of forces, resultant force and Newton's first law?
7. What are moments, the principle of moments, equilibrium, centre of gravity and stability?
8. What are energy stores and transfers, work, power and the qualitative idea of efficiency?
9. How do the boiler, turbine and generator turn a fuel into electrical power? Compare energy resources on renewability, reliability, scale and environment. What does efficiency mean qualitatively?
