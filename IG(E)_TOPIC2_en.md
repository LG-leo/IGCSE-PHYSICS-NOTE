# IGCSE Physics 0625 – Topic 2: Thermal Physics
- 这份笔记由 LG-leo 整理和维护。如果你觉得这份笔记对你有帮助，欢迎在 GitHub 上关注我或给我一个 ⭐，这能帮助我持续产出更多免费的学习资源。
- 我的其他课程笔记：https://github.com/LG-leo?tab=repositories
- This note is maintained by LG-leo. If you find it helpful, feel free to follow me or leave a ⭐ on GitHub. It helps me keep producing more free study resources. Check out my other notes: https://github.com/LG-leo?tab=repositories
- 🇨🇳 国内镜像（GitCode）：https://gitcode.com/oiiioiiiooiiioio/IGCSE_physics_note

## Important Notes

This document follows the **CAIE 0625 Syllabus for 2026, 2027 and 2028** (version 2, published December 2025) point by point, and adds exam keywords and common traps based on Paper 2 and Paper 4 questions.

Points to note compared with older resources:

- **No specific latent heat calculation**: `E = mL` is not required, nor are the values of `L_f` and `L_v`; melting and boiling are examined **qualitatively** only.
- **No thermal capacity** (`C = mc`); only specific heat capacity `c = E/(mΔθ)` remains.
- **Gas laws: only `pV = constant`** ; `p/T` and `V/T` are not required.
- Older resources often label "consequences of thermal energy transfer" as 2.4; in the current syllabus it is **2.3.4**, part of 2.3.

Sources:

- [CAIE 0625 Syllabus 2026–2028 (official PDF)](https://www.cambridgeinternational.org/Images/697209-2026-2028-syllabus.pdf)
- [xtremepape.rs](https://papers.xtremepape.rs/) – past paper index
- [Save My Exams](https://www.savemyexams.com/igcse/physics/cie/23/) – topic-wise questions and answers
- [IITian Academy](https://www.iitianacademy.com/igcse-physics/) – topic-wise questions
- [IGCSEPhysics.com.my](https://igcsephysics.com.my/topics/thermal-physics) – syllabus-aligned notes
- [CAIE 0625/42 May/June 2023 mark scheme](https://files.pastopic.com/cambridge/0625/0625_s23_ms_42.pdf) and [Principal Examiner Report](https://files.pastopic.com/cambridge/0625/0625_s23_er.pdf) – checked for the official wording on absolute zero

---

## Part 1: Syllabus Structure

| No. | Content | Chinese |
|-----|---------|---------|
| 2.1 | Kinetic particle model of matter | 物质的粒子模型 |
| 2.1.1 | States of matter | 三态 |
| 2.1.2 | Particle model | 粒子模型 |
| 2.1.3 | Gases and the absolute scale of temperature | 气体与绝对温标 |
| 2.2 | Thermal properties and temperature | 热性质与温度 |
| 2.2.1 | Thermal expansion of solids, liquids and gases | 热膨胀 |
| 2.2.2 | Specific heat capacity | 比热容 |
| 2.2.3 | Melting, boiling and evaporation | 熔化、沸腾与蒸发 |
| 2.3 | Transfer of thermal energy | 热传递 |
| 2.3.1 | Conduction | 传导 |
| 2.3.2 | Convection | 对流 |
| 2.3.3 | Radiation | 辐射 |
| 2.3.4 | Consequences of thermal energy transfer | 热传递的后果 |

> Memory hook: **particles in three states (2.1) → expand, absorb energy, change state (2.2) → conduction, convection, radiation and their consequences (2.3)**.

---

## Part 2: Knowledge Points

### 2.1 Kinetic Particle Model of Matter

#### 2.1.1 States of Matter

| State | Arrangement | Separation | Motion | Intermolecular forces | Shape / volume |
|-------|-------------|------------|--------|-----------------------|----------------|
| Solid | regular | very small | **vibrate** about fixed positions | very strong | fixed shape, fixed volume |
| Liquid | irregular | small | can slide; random motion within a limited range | weaker | fixed volume, no fixed shape |
| Gas | random | very large | high-speed random motion, fills container | very weak (almost none) | no fixed shape or volume |

- **Names of changes of state**: melting, freezing/solidification, boiling, evaporation, condensation.
- The syllabus explicitly **does not require** direct solid ↔ gas changes (sublimation / deposition).
- The three states can be represented using **simple particle diagrams**.

**Common traps**
- Particles in a solid are **still vibrating** – they are not stationary.
- Gases are easy to compress because the particles are **far apart**, not because particles shrink.
- Liquids have a fixed volume but no fixed shape; gases have neither.

**Past-paper question (0625/33 May/June 2014 Q4(b)(ii))**
- Question: In terms of its molecules, explain why the gas state is the easiest to compress. [2]
- Mark scheme:
  1. more room for molecules / molecules fit into gaps / there are **gaps between molecules**;
  2. **no repulsive forces** between molecules / repulsive forces between molecules **smaller**, or pressure on walls smaller / only a small force or pressure required.
- The answer "larger distance between molecules + repulsive force small" matches these two B1 points exactly.

#### 2.1.2 Particle Model

- **Temperature** is a measure of the **average kinetic energy** of the particles; the higher the temperature, the faster they move.
- **Absolute zero**: −273 °C (0 K), the lowest possible temperature; particles have the **least kinetic energy**.
  - **Exam wording (official)**: `particles have the least kinetic energy` (2023/42 mark scheme, B1); the same question also awards a separate B1 for `lowest possible temperature`.
  - The 2023 examiner report notes that correct candidates often wrote `particles not moving / do not move`, and this **did not cost marks**; the safest wording is still the mark-scheme phrase.
  - **Strict physics (beyond the 0625 syllabus – do not write this in answers)**: at 0 K particles are not "completely stopped"; there is **zero-point energy / zero-point vibration** (the quantum minimum energy, which cannot be removed). So "least kinetic energy" is correct, but do not write "particles have no energy at all" (zero-point energy and potential energy remain).
- **Gas pressure** explained with particles: gas particles move randomly and **collide with the container walls**; each collision exerts a small force. Many collisions produce a total force, and pressure = force / area.
  - Temperature increases at constant volume → particles move faster → collisions are **more frequent and more forceful** → pressure increases.
  - Volume decreases at constant temperature → collisions are **more frequent** (speed unchanged) → pressure increases.
- **Brownian motion**: microscopic particles suspended in a liquid or gas (e.g. smoke particles, pollen grains) move randomly.
  - Cause: **random, uneven collisions** with the surrounding molecules/atoms.
  - Significance: Brownian motion is **evidence for the kinetic particle model**.
  - Note: what is seen moving is the **microscopic particle**, not a molecule; the particle is much larger than a molecule.
- The **forces and distances between particles** (atoms, molecules, ions, electrons) and their motion determine the properties of solids, liquids and gases.
- Gas pressure can be described as particles colliding with a surface, creating a **force per unit area**.
- Use the terms precisely: **atoms / molecules** are types of particle; **microscopic particles** are the suspended particles (e.g. smoke).

**Common traps**
- Temperature measures **average** kinetic energy, not total internal energy (a cup and a droplet of water at the same temperature have the same average KE, but the cup has more internal energy because it has more particles).
  - **Internal energy** = the **total** kinetic energy **plus** the potential energy of **all** the particles in an object; it depends on the temperature **and** on how many particles there are (and on the state).
- Brownian motion is **not** molecular motion itself – it is **indirect evidence** for it.
- At 0 K particles have **least** kinetic energy; `not moving` is usually accepted, but do not write "no energy at all" (zero-point energy and potential energy remain).

#### 2.1.3 Gases and the Absolute Temperature Scale

- Temperature conversion: `T(K) = θ(°C) + 273`; a temperature **interval** is the same in K and °C (a rise of 10 °C = a rise of 10 K).
- Qualitative descriptions (fixed mass of gas):
  - **Constant volume**: temperature increases → pressure increases (particles move faster; collisions more frequent and more forceful).
  - **Constant temperature**: volume decreases → pressure increases (collisions more frequent; particle speed unchanged).
- **Boyle's law**: for a fixed mass of gas at constant temperature, `pV = constant`, i.e. `p₁V₁ = p₂V₂`.
- Graph: `p–V` is a curve; `p–1/V` is a straight line through the origin.

**Common traps**
- Remember +273 when converting temperature; but `pV = constant` assumes the temperature is unchanged, so no temperature value is substituted.
- During isothermal compression, the **average speed of the particles is unchanged**; what changes is the **collision frequency**.
- When using `p₁V₁ = p₂V₂`, the pressure units must match each other and the volume units must match each other (e.g. kPa and litres).

---

### 2.2 Thermal Properties and Temperature

#### 2.2.1 Thermal Expansion

- Describe qualitatively the thermal expansion of solids, liquids and gases **at constant pressure**; describe everyday applications and consequences.
- Mechanism: heating → particles gain energy and move more (vibrate with greater amplitude, or move faster) → average separation increases → volume increases. **How large the expansion is depends on how the particles are arranged:**
  - **Gas**: particles are **far apart** and move **freely** (they fly about until they collide); heating makes them move faster, so the spacing increases a lot → **largest expansion**.
  - **Liquid**: particles are **close together but not fixed** and can slide past each other; heating mainly **increases the amplitude of vibration** and the spacing increases **only slightly** → **medium expansion**.
  - **Solid**: particles are held in **fixed positions** by strong forces, so heating can only make them **vibrate with greater amplitude**; spacing and volume increase **least** → **smallest expansion**.
- Order: **gases expand most, liquids next, solids least** (requires a particle explanation).
- Applications: **bimetallic strip** (two metals expand by different amounts → bends) used in thermostats; thermometers.
- Consequences: **expansion gaps** in bridges, gaps in railway tracks, sagging power lines in summer.

**Common traps**
- Expansion is **not** particles getting bigger – it is the **average separation** increasing.
- Gases expand most because their particles are farthest apart with the weakest forces.
- Thermal expansion is a **volume** change; only a qualitative treatment is required.

#### 2.2.2 Specific Heat Capacity

- A rise in the temperature of an object **increases its internal energy**.
- A temperature rise means an increase in the **average kinetic energy** of the particles (internal energy also includes potential energy).
- **Specific heat capacity (c)**: the energy required to raise the temperature of **1 kg** of a substance by **1 °C**.
  - Equation: `c = E / (mΔθ)`, equivalent to `E = m c Δθ`.
  - Unit: `J/(kg·°C)` (or `J/(kg·K)`).
  - Water: `c = 4200 J/(kg·°C)` – very high, so it heats up and cools down slowly; a good coolant and heat store.
- **Experiments to measure specific heat capacity**
  - Solid: a metal block with holes for an electrical heater and a thermometer; measure mass with a balance; heat for a measured time and record p.d. and current (`E = IVt`) or use a joulemeter; insulate the block; measure the temperature rise; `c = E/(mΔθ)`.
  - Liquid: an electrical heater immersed in the liquid, stirred to keep the temperature uniform, insulated container; same procedure.
  - Key points: **reduce heat loss** (lagging, lid), **uniform temperature** (stirring), mass in **kg**, Δθ = **temperature change**.

**Common traps**
- Δθ is the **change** in temperature (final − initial), not a single temperature.
- Convert mass to **kg** (500 g = 0.50 kg), otherwise the answer is out by a factor of 1000.
- The unit `J/kg` or `J/°C` is wrong; it must be `J/(kg·°C)`.
- With heat loss, the measured **c is too high** (less energy than calculated actually raised the temperature).
- If the question asks for the final temperature, add the initial temperature after finding Δθ.

#### 2.2.3 Melting, Boiling and Evaporation

- **Melting/boiling**: energy is supplied continuously but the **temperature does not change**; the energy is used to overcome the forces between particles and change their arrangement and separation (increasing potential energy), not their average kinetic energy.
- Melting point of water **0 °C**, boiling point **100 °C** (at standard atmospheric pressure).
- **Condensation**: gas particles lose energy, move less freely and come closer together → liquid.
- **Solidification**: liquid particles lose energy → arrange into fixed positions and **continue to vibrate**.
- **Evaporation**: the **more energetic particles at the surface** escape to become gas; it occurs at **any temperature**.
- Evaporation causes **cooling**: the most energetic particles leave first, so the average kinetic energy of the remaining particles decreases → the liquid cools.
- **Boiling vs evaporation**:

| Boiling | Evaporation |
|---------|-------------|
| occurs **throughout** the liquid and at the surface | occurs only at the **surface** |
| occurs at the **boiling point** | occurs at **any temperature** |
| rapid, bubbles form | slow, no bubbles |

- Factors increasing the rate of evaporation: **higher temperature, larger surface area, greater air movement over the surface**.
- Explaining cooling of an object in contact with an evaporating liquid: evaporation removes energy from the liquid (and from the object), so the liquid and object cool; evaporation also lowers the liquid's own temperature.
  - Chain of reasoning: the **most energetic particles escape** → the **average kinetic energy of the remaining liquid falls** → the liquid's temperature falls **below that of the object** → energy is transferred **from the object into the liquid** → the **object cools**.
  - The energy needed for further evaporation comes **from the object and the liquid itself**, not from the surroundings alone, so the object keeps losing energy.

**Heating curve (temperature–time graph)**
- Sloping sections: temperature changes – think of `E = mcΔθ` (no latent heat calculation required).
- **Horizontal sections (plateaus)**: change of state at constant temperature; energy changes the potential energy of the particles.
  - The boiling plateau is usually longer than the melting plateau (more energy needed for vaporisation) – qualitative understanding only.

> ⚠️ The current 0625 syllabus does **not** require `E = mL` calculations or values of `L_f` / `L_v`; only the qualitative explanation of constant temperature is examined.

**Common traps**
- Energy is still being transferred during a change of state; only the temperature is constant.
- Do not say particles in a solid stop moving.
- "Water at 100 °C always boils" is wrong – it must be **standard atmospheric pressure**.
- Evaporation does not require the boiling point; evaporation and boiling are different processes.
- Explaining evaporative cooling must refer to the **decrease in average kinetic energy**, not just "heat is lost".

---

### 2.3 Transfer of Thermal Energy

#### 2.3.1 Conduction

- Describe experiments comparing good and bad thermal conductors/insulators: e.g. wax melting along metal and plastic rods, or comparing cooling rates of hot water wrapped in different materials.
  - **Apparatus**: rods of **equal length and equal diameter** (one metal, one plastic), each coated with a thin layer of wax with **small pins / wax blobs at equal intervals**, with one end of each rod at the **same distance from the same heat source**.
  - **Control variables**: same length and thickness of rod, same heat source at the same distance, same thickness of wax, same room temperature.
  - **Criterion and conclusion**: the wax on the **metal rod melts first** (pins fall off sooner, wax melts further along) → **metal is a good conductor**; on the plastic rod the wax melts slowly and only near the heated end → **plastic is a poor conductor (thermal insulator)**.
- In **all solids**, thermal energy is transferred by **lattice vibrations**: particles at the hot end vibrate more vigorously and pass the vibrations to neighbouring particles.
- **Metals** also have **free (delocalised) electrons**, which move freely and carry kinetic energy rapidly from the hot end to the cold end → metals are good conductors.
- **Gases and most liquids** are poor conductors: particles are far apart and collisions transfer energy inefficiently (gases are the worst).
  - In terms of particles: the particles are **far apart**, so each particle **collides with its neighbours less often** (fewer collisions per unit time) → energy is handed on **slowly**; in gases the spacing is largest and collisions are rarest, so gases conduct **worst** of all.
- Among solids: good conductors (metals) > poor conductors (e.g. glass, plastic) > thermal insulators; insulators still conduct slowly.

**Common traps**
- Explaining metal conduction must mention **free electrons**; "particles collide" alone is not enough for full marks.
- An insulator does not stop conduction completely – it conducts slowly.
- Conduction transfers energy through **particle vibrations**, with **no net mass flow** (contrast with convection). Note: particles are not stationary – conduction in gases works through the random motion and collisions of molecules; there is simply no bulk flow.
  - Under extreme conditions (mantle creep, plasmas, superfluid helium, etc.) **bulk migration** can occur, but the transfer is then **convection/flow**, not conduction; all of this is beyond the 0625 syllabus.

**Extension (beyond the syllabus – for understanding only)**
- Very high pressure can **metallise** an insulator (e.g. metallic hydrogen at a few hundred GPa): the cause is overlap of electron wavefunctions and the appearance of free electrons, not bulk migration of atoms.
- High pressure can also induce **superconductivity** (hydrogen-rich compounds reach `T_c` above 200 K at ~150–200 GPa, e.g. H₃S, LaH₁₀); this is **electron pairing** producing zero resistance, not particle migration.
- In metals, heat and charge are carried by the same free electrons (Wiedemann–Franz: `κ/σ = LT`); but in the superconducting state the electronic thermal conductivity can fall, so "zero resistance = excellent thermal conductor" is not always true.
- When extreme bulk migration occurs (mantle convection, plasma flow, superfluid helium), the transfer mechanism is **convection/flow**, not conduction.

#### 2.3.2 Convection

- Convection is an important method of thermal energy transfer in **liquids and gases**; at normal temperature and pressure it **cannot occur in solids** (under extreme temperature/pressure, solids can creep slowly – see the extension note in 2.3.1).
- Mechanism:
  1. The fluid is heated → particles gain kinetic energy → the fluid expands → **density decreases**.
  2. The less dense hot fluid **rises**.
  3. The denser cooler fluid **sinks** to replace it and is then heated.
  4. A **convection current** is set up.
- Experiments: potassium permanganate crystal in heated water, convection tube, smoke box.
  - **Potassium permanganate in water**: a crystal is placed in a beaker of water at one side and that side is heated gently; **coloured water rises from the crystal, spreads across the surface and sinks down the cooler side** → a convection current is shown.
  - **Convection tube**: a closed loop of glass tubing filled with water, heated at **one corner** (a crystal of potassium permanganate marks the flow); the coloured water **circulates round the loop in one fixed direction**, rising at the heated corner.
  - **Smoke box**: a box with a glass front and a candle inside; smoke from smouldering paper shows that air rises **above the flame, moves across the top and comes down the far side** → the smoke traces the convection current.
- Applications: radiators heating a room, hot water circulation, sea/land breezes.

**Common traps**
- "Hot air rises" should be written as "the heated fluid **expands, its density decreases**, and it rises".
- Convection requires a **fluid** and (normally) gravity; it cannot occur in a vacuum.
- Convection transfers energy by **bulk movement** of the fluid, not by particle vibration.

#### 2.3.3 Radiation

- Thermal radiation is **infrared radiation**; **all objects** emit it.
- Radiation **does not require a medium** – it can travel through a vacuum (the Sun's energy reaches the Earth).
- Effect of surface colour and texture:
  - **Black, dull** surfaces: good absorbers and good emitters.
  - **White/light, shiny** surfaces: poor absorbers and poor emitters, good reflectors.
- An object at **constant temperature** transfers energy away at the **same rate** as it receives energy.
- If the rate of receiving energy is **less** than the rate of transferring it away → temperature falls; if **greater** → temperature rises.
- The Earth's temperature depends on the balance between **incoming solar radiation** and **radiation emitted from the Earth's surface**, affected by clouds, greenhouse gases, surface reflectivity (colour/albedo) and surface area.
- The rate of emission also depends on the **surface temperature** (higher → faster) and the **surface area** (larger → faster).
- **Experiment (good vs bad emitters)**: two identical containers, one **dull black**, one **silver/shiny**, filled with equal volumes of hot water at the same starting temperature in identical surroundings; the dull black one cools faster → dull black surfaces are better emitters.
- **Experiment (good vs bad absorbers)**: two identical cold containers, one **dull black**, one **silver/shiny**, placed at equal distances from the same heater; the water in the dull black one warms faster → dull black surfaces are better absorbers.

**Common traps**
- "Black absorbs heat" should be specific: it absorbs **infrared radiation**; white/silver **reflects** it.
- All objects emit radiation, including "cold" ones; the difference is the direction of net exchange.
- The vacuum in a vacuum flask does **not** stop radiation – it stops conduction and convection.
- The rougher and blacker the surface, the better it both emits and absorbs (good emitters are good absorbers).

#### 2.3.4 Consequences of Thermal Energy Transfer

- Explain everyday applications and consequences, e.g.:
  - **Kitchen pans**: the base is metal (good conductor, transfers energy quickly to the food); the handle is plastic/wood (insulator, prevents burning).
  - **Heating a room with a radiator**: air is heated, rises, and cooler air sinks, forming a **convection current**.
- **Vacuum flask** as a combined application:
  - **Vacuum** between the double walls: prevents conduction and convection.
  - **Silvered surfaces**: reflect infrared radiation, reducing radiation.
  - **Stopper/lid**: reduces convection and evaporation.
- Analyse complex situations where **more than one type of transfer** is significant:
  - **Burning wood or coal**: flames heat surroundings by **radiation**; hot gases rise by **convection**; heat travels along metal by **conduction**.
  - **Radiator in a car**: heat is conducted through the metal to the coolant; the coolant circulates by **convection**; the radiator transfers energy to the air by **radiation** and convection.

**Common traps**
- "It is insulated" is not enough – state which structure blocks which method of transfer.
- Thermal energy always flows from **hot to cold**; do not say "cold flows in".
- Often **all three methods** occur together; when a question says "more than one type", describe each one.

---

## Part 2.5: Intuitive Understanding (for memory, not examined)

- **Temperature vs internal energy**: temperature is the **average** kinetic energy per particle; internal energy is the **total** energy of all particles. A cup and a droplet of water at the same temperature have the same temperature but different internal energies.
- **Three states**: solids "vibrate on the spot, packed together"; liquids "are close but can slide"; gases "are far apart and fly around".
- **Brownian motion**: like "invisible people pushing a ping-pong ball"; what you see moving is the microscopic particle, not a molecule.
- **Gas pressure**: particles keep hitting the container walls. Heating → faster and harder hits; compressing → more frequent hits.
- **Absolute zero**: particles have **least** kinetic energy, not "no motion at all".
- **Specific heat capacity**: water is a "large fuel tank" – it heats up and cools down slowly; sand is a "small tank" – it heats up quickly.
- **Change of state**: the temperature stays constant because energy is used to break/form the forces between particles, not to speed them up.
- **Evaporative cooling**: the fastest molecules escape first; the average speed of those left behind falls → the liquid cools (sweating).
- **Conduction**: metals have "free-electron couriers"; insulators can only pass energy slowly through particle vibrations.
- **Convection**: hot fluid becomes less dense and rises; cooler fluid sinks, setting up a circulation.
- **Radiation**: all objects emit infrared; black, dull surfaces are good absorbers and emitters, shiny silvered surfaces are good reflectors.
- **Vacuum flask**: the vacuum blocks conduction and convection, the silvered surfaces reduce radiation, and the stopper reduces convection and evaporation.

![Change of state and evaporative cooling](images/topic2_state_evap.png)

> Figure: during a change of state, energy is used to overcome the forces between particles (temperature stays constant); during evaporation, the most energetic molecules escape and the average kinetic energy of the rest falls.

![Conduction and the vacuum flask](images/topic2_conduction_flask.png)

> Figure: metals use free electrons to carry energy from the hot end to the cold end; a vacuum flask uses a vacuum, silvered surfaces and a stopper to block conduction/convection, radiation and convection/evaporation respectively.

## Part 3: Equations and Constants

| Quantity | Equation | Unit |
|---|---|---|
| Celsius–kelvin conversion (1 K interval = 1 °C interval) | `T(K) = θ(°C) + 273` | K, °C |
| Specific heat capacity (no change of state) | `c = E/(mΔθ)` (i.e. `E = mcΔθ`) | J/(kg·°C) |
| Boyle's law (fixed mass, constant temperature) | `pV = constant` (`p₁V₁ = p₂V₂`) | Pa·m³ etc. |

Constants: specific heat capacity of water `4200 J/(kg·°C)`; melting point of water `0 °C`, boiling point `100 °C` (standard atmospheric pressure).

> Note: there is **no** `E = mL`, no `C = mc`, no `p/T` and no `V/T` in this syllabus. Questions using them come from other boards or older resources.

---

## Part 4: Common Traps

| Wrong statement | Correct understanding |
|-----------------|------------------------|
| High temperature = high internal energy | Temperature measures **average** KE; internal energy also depends on the number of particles and potential energy |
| At 0 K particles stop | Kinetic energy is **least**, not zero |
| Brownian motion is molecular motion | It is the random motion of **microscopic particles**, providing **evidence** for molecular motion |
| Compressing a gas makes particles faster | At constant temperature, only the **collision frequency** increases; speed is unchanged |
| Thermal expansion means particles get bigger | The **average separation** increases |
| Gases expand least | Gases expand **most**; solids least |
| Unit of specific heat capacity is J/kg | It is `J/(kg·°C)` |
| Temperature rises during a change of state | Temperature is **constant**; energy changes potential energy |
| Evaporation only happens at the boiling point | It happens at **any temperature**, only at the **surface** |
| Evaporative cooling = heat escapes | The **average kinetic energy** of the remaining particles decreases |
| Metal feels cold because it is colder | Same temperature; metal **conducts** heat away from the hand quickly |
| The vacuum in a flask blocks radiation | The vacuum blocks **conduction and convection**; silvered surfaces reduce radiation |
| Convection can occur in solids | Only in **fluids**, driven by density differences |
| Black surfaces only absorb | Black dull surfaces are good **absorbers and emitters** |

---

## Part 5: Paper 4 Answer Templates

- **Brownian motion**: Smoke particles are hit unevenly by air molecules moving randomly, so they move in a random path. This is evidence for the kinetic particle model of matter.
- **Gas pressure**: Gas particles move randomly and collide with the container walls, exerting a force. Pressure is force per unit area; heating makes the particles move faster, so collisions become more frequent and more forceful.
- **Thermal expansion**: Heating increases the kinetic energy of the particles, so they vibrate with greater amplitude and the average separation increases, causing expansion.
- **Specific heat capacity experiment**: Use an insulated container, measure the mass with a balance, heat with an electrical heater of known power for a measured time, and measure the temperature rise with a thermometer. `E = Pt = IVt`, then `c = E/(mΔθ)`. Lagging reduces heat loss to the surroundings.
- **Change of state**: Energy supplied is used to overcome the forces between particles (increasing their potential energy), not to increase their average kinetic energy, so the temperature stays constant.
- **Evaporative cooling**: The most energetic particles escape from the surface, so the average kinetic energy of the remaining particles decreases and the temperature of the liquid falls.
- **Thermal conduction in metals**: Metals contain free electrons that move freely and transfer kinetic energy rapidly from the hot end to the cold end, in addition to lattice vibrations.
- **Convection**: The fluid near the heat source expands, so its density decreases and it rises. Cooler, denser fluid sinks to replace it, setting up a convection current.
- **Radiation**: All objects emit infrared radiation. Black, dull surfaces are good absorbers and emitters; shiny, silvered surfaces are poor absorbers and emitters but good reflectors.
- **Vacuum flask**: The vacuum between the walls prevents conduction and convection; the silvered surfaces reflect infrared radiation; the stopper reduces convection and evaporation.
- **Thermal balance**: At constant temperature, the object transfers energy away at the same rate as it receives energy.

---

## Part 6: Keyword Glossary

| Keyword | Definition |
|---------|------------|
| **Kinetic particle model** | all matter is made of tiny particles in continuous motion; their motion is related to temperature |
| **Brownian motion** | random motion of microscopic particles caused by random collisions with surrounding molecules; evidence for the particle model |
| **Absolute zero** | −273 °C (0 K); the lowest possible temperature, where particles have the least kinetic energy |
| **Internal energy** | total kinetic + potential energy of all particles in an object |
| **Thermal expansion** | increase in volume when heated, due to increased average separation of particles |
| **Specific heat capacity** | energy required to raise the temperature of 1 kg of a substance by 1 °C; `c = E/(mΔθ)` |
| **Melting / boiling point** | at standard atmospheric pressure, 0 °C and 100 °C for water |
| **Condensation / solidification** | gas → liquid / liquid → solid; particles lose energy and their arrangement changes |
| **Evaporation** | escape of more energetic particles from the surface of a liquid at any temperature |
| **Conduction** | transfer of thermal energy by particle vibrations; in metals also by free electrons |
| **Convection** | transfer of thermal energy in fluids by bulk movement due to density differences |
| **Radiation** | transfer of thermal energy by infrared radiation; does not need a medium |
| **Infrared radiation** | the form of thermal radiation; emitted by all objects |
| **Emitter / absorber** | black, dull surfaces are good emitters and absorbers |
| **Insulator** | material that conducts thermal energy very slowly, e.g. plastic, wood, air |
| **Convection current** | circulation set up by hot fluid rising and cold fluid sinking |
| **Bimetallic strip** | two different metals bonded together; bends when heated because they expand differently |
| **Vacuum flask** | container that reduces conduction, convection and radiation using a vacuum, silvered surfaces and a stopper |
| **Thermal equilibrium** | object absorbs and emits energy at equal rates, so its temperature is constant |

---

## Part 7: Final Self-check

1. Can you draw particle diagrams for solids, liquids and gases and state the differences?
2. Can you explain gas pressure and its changes using particle collisions?
3. Can you give the full explanation of Brownian motion (what moves, why, what it proves)?
4. What is absolute zero in °C and K? What happens to the particles?
5. Can you use `T(K) = θ + 273` and explain the interval relationship?
6. Do you know the conditions, units and graph for `pV = constant`?
7. Can you explain thermal expansion with particles and give three applications?
8. Can you rearrange `c = E/(mΔθ)`, state its unit and explain how to reduce errors in the experiment?
9. Why is temperature constant during melting/boiling? Why does evaporation cause cooling?
10. What are the mechanisms, conditions and factors for conduction, convection and radiation?
11. Can you explain what each part of a vacuum flask blocks?
12. Can you analyse multiple transfer methods in a kitchen pan, a radiator, burning fuel and a car radiator?
