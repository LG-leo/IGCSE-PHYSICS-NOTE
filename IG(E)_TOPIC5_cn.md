# IGCSE Physics 0625 – Topic 5: Nuclear Physics（核物理）
> 双语对照：每个考点先给 EN 原句，再给中文；**EN 文件为母版，未改动**。
- 这份笔记由 LG-leo 整理和维护。如果你觉得这份笔记对你有帮助，欢迎在 GitHub 上关注我或给我一个 ⭐，这能帮助我持续产出更多免费的学习资源。
- 我的其他课程笔记：https://github.com/LG-leo?tab=repositories
- This note is maintained by LG-leo. If you find it helpful, feel free to follow me or leave a ⭐ on GitHub. It helps me keep producing more free study resources. Check out my other notes: https://github.com/LG-leo?tab=repositories
- 🇨🇳 国内镜像（GitCode）：https://gitcode.com/oiiioiiiooiiioio/IGCSE_physics_note

## 重要说明（Important Notes）

This document follows the **CAIE 0625 Syllabus for 2026, 2027 and 2028** (version 2, published December 2025) point by point, and adds exam keywords and common traps based on Paper 2 and Paper 4 questions.

本文档依据 **CAIE 0625 Syllabus for 2026, 2027 and 2028**（version 2，2025 年 12 月发布）逐条整理，并参考 Paper 2 / Paper 4 常见考法补充答题关键词与易错点。

Points to note compared with older resources:

与一些旧资料相比，本考纲需要注意：

- **β⁺ (positron) is not included**: "β" means the β⁻ particle (electron).
- **不考 β⁺（正电子）**：β 指 β⁻ 粒子（电子）。
- **No antineutrino** is required: write β⁻ decay as `n → p + e⁻`.
- **不要求反中微子**：β⁻ 衰变只写到 `n → p + e⁻` 即可。
- **No numerical `E = mc²` calculations**: fission and fusion are examined qualitatively ("mass decreases → energy released").
- **不要求 `E = mc²` 数值计算**：裂变/聚变只做“质量减少 → 释放能量”的定性描述。
- **No `intensity ∝ 1/r²` requirement**: safety only requires "increase distance"; the inverse-square relationship is for understanding only.
- **不要求 `强度 ∝ 1/r²`**：安全防护只要求“增大距离”，反平方律仅作理解。
- Detection only requires **count rate**, not "activity" calculations.
- 放射性检测只要求**计数率**，不要求“活度（activity）”计算。

Sources:

参考来源：

- [CAIE 0625 Syllabus 2026–2028 (official PDF)](https://www.cambridgeinternational.org/Images/697209-2026-2028-syllabus.pdf)
- [CAIE 0625 Syllabus 2026–2028（官方 PDF）](https://www.cambridgeinternational.org/Images/697209-2026-2028-syllabus.pdf)
- [xtremepape.rs](https://papers.xtremepape.rs/) – past paper index
- [xtremepape.rs](https://papers.xtremepape.rs/) —— 历年真题索引
- [Save My Exams](https://www.savemyexams.com/igcse/physics/cie/23/) – topic-wise questions and answers
- [Save My Exams](https://www.savemyexams.com/igcse/physics/cie/23/) —— 按 topic 分类的试题与答案
- [IITian Academy](https://www.iitianacademy.com/igcse-physics/) – topic-wise questions
- [IITian Academy](https://www.iitianacademy.com/igcse-physics/) —— 按 topic 分类的试题与解析

---

## 开始之前（Before You Start）

本主题默认你已经掌握下面四件事。没学过就先花十分钟补上，否则后面的每个词都认识、却串不成一句话。

1. **原子结构**：原子 = 带正电的**原子核**（质子 + 中子）+ 绕核运动的**电子**；原子整体中性，因为质子数 = 电子数。
   - Atom = a positive nucleus (protons + neutrons) plus orbiting electrons; neutral because proton number = electron number.
2. **电荷与离子**：相对电荷 质子 +1、中子 0、电子 −1；原子**失去电子**变正离子，**得到电子**变负离子。
   - Relative charge: proton +1, neutron 0, electron −1; lose electrons → positive ion, gain electrons → negative ion.
3. **动能**：运动的粒子带**动能**；动能越大、电荷越大，撞上原子时越容易把电子打出去。
   - Moving particles carry kinetic energy; more kinetic energy and more charge → more likely to knock electrons out of atoms.
4. **电磁波**：γ 射线是**电磁波**，不带电、无质量、以光速传播，能量高。
   - Gamma rays are electromagnetic waves: no charge, no mass, travel at the speed of light.

> 🧠 **一句话串起来**：原子核不稳定 → 放出粒子或电磁波 → 粒子靠动能和电荷去**电离**别的原子 → 我们用"电离能力 / 穿透能力"区分 α、β、γ，用"半衰期"描述它们衰减多快。

## Part 1: 考纲结构（Syllabus Structure）

| No. | Content | Chinese |
|-----|---------|---------|
| 5.1 | The nuclear model of the atom | 原子的核模型 |
| 5.1.1 | The atom | 原子 |
| 5.1.2 | The nucleus | 原子核 |
| 5.2 | Radioactivity | 放射性 |
| 5.2.1 | Detection of radioactivity | 放射性的探测 |
| 5.2.2 | The three types of nuclear emission | 三种核辐射 |
| 5.2.3 | Radioactive decay | 放射性衰变 |
| 5.2.4 | Half-life | 半衰期 |
| 5.2.5 | Safety precautions | 安全防护 |

> Memory hook: **atomic structure (5.1) → radioactivity and decay (5.2) → half-life and applications (5.2.4) → safety (5.2.5)**.
> 记忆框架：**原子结构（5.1）→ 放射性与衰变（5.2）→ 半衰期与应用（5.2.4）→ 安全（5.2.5）**。

---

## Part 2: 考点整理（Knowledge Points）

### 5.1 原子的核模型（The Nuclear Model of the Atom）

#### 5.1.1 原子（The Atom）

- An atom consists of a **positively charged nucleus** surrounded by **negatively charged electrons** in orbit.
- 原子由**带正电的原子核（nucleus）** 和**绕核运动的带负电电子（electrons）** 组成。
- **Ion formation**:
- **离子形成**：
  - an atom that **loses electrons** becomes a **positive ion**;
  - 原子**失去电子** → 带正电（正离子）；
  - an atom that **gains electrons** becomes a **negative ion**.
  - 原子**得到电子** → 带负电（负离子）。

**Alpha-particle scattering experiment / α 粒子散射实验**
- A beam of alpha particles is directed at a **very thin sheet of metal** (e.g. gold foil); a detector/fluorescent screen records the scattered particles.
- 实验：用 α 粒子（带正电）轰击**很薄的金属箔**（如金箔），用荧光屏/探测器观察。
- Observations:
- 现象：
  - **most alpha particles pass straight through**;
  - **大多数 α 粒子直线穿过**；
  - **a few** are deflected through large angles;
  - **少数**发生较大角度偏转；
  - **very few** bounce back.
  - **极少数**被反弹回来。
- Conclusions (three pieces of evidence):
- 结论（三条证据）：
  1. the atom is **mostly empty space** (most pass straight through);
  1. 原子内部**大部分是空的**（大多数直穿）；
  2. the nucleus is **very small** but contains **most of the mass** (very few bounce back);
  2. 原子核**很小**，但集中了**几乎全部质量**（极少数反弹）；
  3. the nucleus is **positively charged** (alpha particles are repelled).
  3. 原子核**带正电**（α 粒子带正电，靠近时被排斥）。

**Common traps / 易错点**
- "Most pass straight through" shows the atom is mostly empty space, not that the nucleus is positive.
- “大多数直穿”证明“原子空旷”，不是证明“核带正电”。
- "Very few bounce back" shows the nucleus is small, massive and positive – do not just say "a nucleus exists".
- “极少数反弹”证明“核小而重”，不要只说“核存在”。

#### 5.1.2 原子核（The Nucleus）

- The nucleus contains **protons** and **neutrons**.
- 原子核由**质子（protons）** 和**中子（neutrons）** 组成。
- Relative charges: proton **+1**, neutron **0**, electron **−1**.
- 相对电荷：质子 **+1**，中子 **0**，电子 **−1**。
- **Proton number Z (atomic number)**: number of protons; determines the element.
- **质子数 Z（proton number / atomic number）**：核内质子数，决定元素种类。
- **Nucleon number A (mass number)**: protons + neutrons.
- **核子数 A（nucleon number / mass number）**：质子数 + 中子数。
  - number of neutrons `N = A − Z`.
  - 中子数 `N = A − Z`。
- **Nuclide notation**: `^A_Z X`.
- **核素符号（nuclide notation）**：`^A_Z X`。
  - Examples: `^12_6 C` (carbon-12), `^235_92 U` (uranium-235).
  - 例：`^12_6 C`（碳-12）、`^235_92 U`（铀-235）。
- **Isotopes**: atoms of the same element with the **same number of protons but different numbers of neutrons**; an element may have more than one isotope.
- **同位素（isotope）**：质子数相同、中子数不同的原子；同一元素可以有多种同位素。
- **Nuclear fission**: a heavy nucleus **splits** into two smaller nuclei, releasing energy (and neutrons).
- **核裂变（fission）**：重核**分裂**成两个较小的核，同时释放能量（和中子）。
- **Nuclear fusion**: light nuclei **join** to form a heavier nucleus, releasing energy.
- **核聚变（fusion）**：轻核**结合**成较重的核，同时释放能量。
- Both can be represented by **nuclide equations**, which must conserve **A** and **Z**.
- 反应可用**核素方程**表示，并满足 **A 守恒、Z 守恒**。
  - fission: `^(235)_(92) U + ^1_0 n → ^(141)_(56) Ba + ^(92)_(36) Kr + 3 ^1_0 n`
  - 裂变：`^(235)_(92) U + ^1_0 n → ^(141)_(56) Ba + ^(92)_(36) Kr + 3 ^1_0 n`
  - fusion: `^2_1 H + ^3_1 H → ^4_2 He + ^1_0 n`
  - 聚变：`^2_1 H + ^3_1 H → ^4_2 He + ^1_0 n`
- Qualitative mass–energy change: the total mass after the reaction is slightly **less**, and the lost mass is released as energy (no numerical calculation required).
- 定性理解：反应后**总质量略有减少**，减少的质量转化为能量（不要求数值）。
- Relationships:
- 关系：
  - relative charge on the nucleus = **+Z**;
  - 原子核的相对电荷 = **+Z**；
  - relative mass of the nucleus ≈ **A**.
  - 原子核的相对质量 ≈ **A**。

**Common traps / 易错点**
- Isotopes have the same **proton number** but different **neutron number**, not the same mass number.
- 同位素：**质子数相同、中子数不同**，不是“质量数相同”。
- Fission = heavy nucleus splitting; fusion = light nuclei joining.
- 裂变 = 重核分裂；聚变 = 轻核结合，不要写反。
- Balance both A and Z in nuclear equations.
- 写核反应方程时，两侧的 A 与 Z 都要配平。
- A is the number of nucleons, not the mass in kg.
- 质量数 A 不是“质量”，只是核子个数。

---

### 5.2 放射性（Radioactivity）

#### 5.2.1 放射性的探测（Detection of Radioactivity）

- **Background radiation**: ionising radiation that is always present in the environment.
- **背景辐射（background radiation）**：环境中天然存在的电离辐射。
- Main sources:
- 主要来源：
  1. **radon gas** (from rocks and soil);
  1. **氡气（radon）**：从岩石、土壤释放；
  2. **rocks and buildings**;
  2. **岩石和建筑物**；
  3. **food and drink**;
  3. **食物和饮料**；
  4. **cosmic rays**.
  4. **宇宙射线（cosmic rays）**。
- Ionising radiation can be measured using a **detector (e.g. GM tube) connected to a counter**.
- 电离辐射可用**探测器（如 GM 管）+ 计数器**测量。
  - **How a GM tube works**: the radiation **ionises the gas inside the tube**, producing a small pulse of current; the counter counts these pulses.
  - **GM 管怎么工作**：辐射**电离管内的气体**，产生一个很小的电流脉冲；计数器就在数这些脉冲。
- **Count rate**: counts per unit time, in **counts/s** or **counts/min**.
- **计数率（count rate）**：单位时间内的计数，单位 **counts/s** 或 **counts/min**。
- **Corrected count rate = measured count rate − background count rate**.
- **校正计数率 = 实测计数率 − 背景计数率**。

**Common traps / 易错点**
- **If** a reading includes background, **subtract it** to get the corrected count rate.
- 测样品时必须**扣除背景**，否则结果偏大。
- Count rate fluctuates randomly; a single reading is not enough.
- 计数率会随机涨落，不能凭一次读数下结论。
- Background radiation is natural, not an instrument fault.
- 背景辐射来自天然来源，不是“仪器故障”。

#### 5.2.2 三种核辐射（The Three Types of Nuclear Emission）

- Nuclear emission is **spontaneous** and **random** in direction.
- 放射性发射是**自发的、随机的**，方向也随机。
  - **spontaneous** = not triggered by external conditions such as temperature, pressure or chemical state — the nucleus decays on its own;
  - **自发（spontaneous）** = 不由外界条件（温度、压强、化学状态）触发，原子核自己就衰变；
  - **random** = for any one nucleus you cannot predict **which** nucleus decays, **when** it decays, or **in which direction** the emission travels.
  - **随机（random）** = 对单个核，无法预测**哪一个**核衰变、**在何时**衰变、辐射朝**哪个方向**射出。
- The three emissions:
- 三种辐射：

| Type | Nature | Charge | Ionising power | Penetrating power |
|---|---|---|---|---|
| **α** | helium nucleus `^4_2 He` (2 protons + 2 neutrons) | +2 | **strongest** | **weakest** (paper / a few cm of air) |
| **β⁻** | fast electron `^0_-1 e` | −1 | medium | medium (a few mm of aluminium) |
| **γ** | high-frequency electromagnetic radiation / photon | 0 | **weakest** | **strongest** (thick lead/concrete) |

| 类型 | 本质 | 电荷 | 电离能力 | 穿透能力 |
|---|---|---|---|---|
| **α** | 氦核 `^4_2 He`（2 质子 + 2 中子） | +2 | **最强** | **最弱**（一张纸/几 cm 空气） |
| **β⁻** | 高速电子 `^0_-1 e` | −1 | 中等 | 中等（几 mm 铝） |
| **γ** | 高频电磁波/光子 | 0 | **最弱** | **最强**（厚铅/混凝土） |

> Syllabus note: **β⁺ is not included**; "β" refers to the β⁻ particle.
> 考纲说明：**β⁺ 不考**；β 指 β⁻ 粒子。
- **Deflection in an electric field**:
- **电场中的偏转**：
  - α (positive) → towards the **negative plate**;
  - α（正电）→ 偏向**负极板**；
  - β (negative) → towards the **positive plate**;
  - β（负电）→ 偏向**正极板**；
  - γ (uncharged) → **not deflected**.
  - γ（不带电）→ **不偏转**。
- **Deflection in a magnetic field**:
- **磁场中的偏转**：
  - use Fleming's left-hand rule for a positive charge; α and β are deflected in **opposite** directions;
  - 用左手定则判断正电荷受力；α 与 β 偏转方向**相反**；
  - γ is uncharged → no deflection.
  - γ 不带电 → 不偏转。
- **Why ionising powers differ** (in terms of kinetic energy and charge):
- **为什么电离能力不同**（从动能与电荷解释）：
  - **α**: charge **+2** and large mass → strong attraction for atomic electrons; relatively **slow**, so it collides with one atom after another along its short track and gives up its kinetic energy in a **dense** trail of ions → **strongest** ionisation;
  - **α**：电荷 **+2**、质量大 → 对核外电子吸引强；速度较**慢**，在很短的射程内一路密集碰撞，把动能消耗成一串**密集的离子** → **电离最强**；
  - **β**: charge **−1**, small mass and fast → weaker attraction and far fewer collisions per cm → ions spread thinly over a **longer** range → **medium**;
  - **β**：电荷 **−1**、质量小、速度快 → 吸引弱、每 cm 碰撞次数少 → 离子稀疏地分布在更长的射程上 → **中等**；
  - **γ**: **uncharged** → not attracted to atomic electrons and no steady energy loss; it ionises by **knocking electrons out** of atoms in single collisions, and those ejected electrons ionise other atoms in turn → only a few ions per cm → **weakest** ionisation, but nothing stops it early → **strongest** penetration.
  - **γ**：**不带电** → 不被核外电子吸引，沿途也不会稳定地损失能量；它靠**单次碰撞把电子打出原子**来电离，被打出的电子再去电离别的原子 → 每 cm 只有很少离子 → **电离最弱**，但没有东西能及早挡住它 → **穿透最强**。

**Common traps / 易错点**
- **Ionising power and penetrating power are opposite**: α is most ionising but least penetrating; γ is the reverse.
- **电离能力与穿透能力相反**：α 电离最强但穿透最弱，γ 相反。
- γ is uncharged, so it is **not deflected** by electric or magnetic fields.
- γ 不带电，所以电场/磁场中**不偏转**。
- α is easily stopped by paper externally, but is dangerous if **inhaled or swallowed**.
- α 外照射容易被纸挡住，但**吸入/食入**危害大。
- β particles are electrons, but they come from the **nucleus**, not from the electron shells.
- β 是电子，但来自**原子核**，不是核外电子。

#### 5.2.3 放射性衰变（Radioactive Decay）

- **Radioactive decay**: an unstable nucleus spontaneously emits α particles, β particles and/or γ radiation, becoming more stable; the process is **spontaneous** and **random**.
- **放射性衰变**：不稳定原子核自发发射 α 粒子、β 粒子或 γ 辐射，变成更稳定的核；过程**自发、随机**。
  - *spontaneous* and *random* keep the meaning given in 5.2.2: no external trigger, and which nucleus, when, and in which direction are all unpredictable.
  - **自发、随机**的含义同 5.2.2：不受外界条件触发；哪一个核、何时、朝哪个方向，都无法预测。
- After **α or β decay**, the nucleus changes into that of a **different element**.
- 发生 **α 衰变或 β 衰变**后，原子核变成**另一种元素**。
- An isotope may be radioactive because it has **too many neutrons** and/or a **nucleus that is too heavy**.
- 同位素可能因**中子过多**或**原子核太重**而具有放射性。
- **Alpha decay**: emits `^4_2 He`.
- **α 衰变**：放出 `^4_2 He`
  - `^A_Z X → ^(A−4)_(Z−2) Y + ^4_2 He`
  - **A decreases by 4; Z decreases by 2.**
  - **A 减 4，Z 减 2**。
- **Beta-minus decay**: a neutron in the nucleus changes into a proton and an electron:
- **β⁻ 衰变**：核内一个中子转变为质子，放出电子：
  - `n → p + e⁻`
  - `^A_Z X → ^A_(Z+1) Y + ^0_-1 e`
  - **A is unchanged; Z increases by 1.**
  - **A 不变，Z 加 1**。
- **Gamma emission**: usually follows α/β decay as the nucleus drops from an excited state to a lower energy state:
- **γ 发射**：通常是 α/β 衰变后核从激发态回到低能态时放出光子：
  - **A and Z are unchanged.**
  - **A、Z 都不变**。
- Use nuclide notation to write decay equations; **A and Z must be conserved**.
- 用核素符号写衰变方程时，必须满足 **A、Z 守恒**。
- Effect on the nucleus: **α decay** reduces the number of nucleons; **β⁻ decay** changes a neutron into a proton and reduces the number of excess neutrons; **γ emission** lets the nucleus drop from an excited state to a lower energy state. All three make the nucleus **more stable**.
- 对原子核的影响：**α 衰变**减少核子数；**β⁻ 衰变**把中子变成质子，减少“多余中子”的数量；**γ 发射**使核从激发态回到低能态。三者都使原子核**更稳定**。

**Common traps / 易错点**
- The β electron comes from a **neutron changing into a proton** in the nucleus, not from an orbiting electron.
- β 电子来自**核内中子转变**，不是核外电子“掉出来”。
- Gamma emission alone does **not** change the element (A and Z unchanged).
- γ 单独发射**不改变**元素种类（A、Z 不变）。
- In alpha decay, Z decreases by 2, not 4 (A decreases by 4).
- α 衰变后 Z 减 2，不是减 4（减 4 的是 A）。
- Balance A first, then Z, when writing equations.
- 写方程时先配平 A，再配平 Z。

#### 5.2.4 半衰期（Half-life）

- **Half-life**: the time taken for **half the nuclei** of a particular isotope in any sample to decay.
- **半衰期（half-life）**：某同位素在**任意样品**中**一半原子核**发生衰变所需的时间。
- After n half-lives:
- 经过 n 个半衰期：
  - fraction remaining = **(1/2)^n**;
  - 剩余未衰变比例 = **(1/2)^n**；
  - the count rate falls by the same factor (**if** the data include background, subtract it first).
  - 计数率也按同样比例下降（**若**数据含背景，先扣）。
  - **Why the same factor?** In each half-life every nucleus that has not yet decayed has the same probability of decaying, so the count rate is halved each time. This is a statistical law: it only works for a very large number of nuclei.
  - **为什么是同一个比例？** 每个半衰期内，尚未衰变的核都有相同的衰变概率，所以计数率每次都减半。这是统计规律，只对大量核成立。
- **Core:** half-life can be found from **tables or decay curves**; Core calculations do **not** include background.
- **Core：** 可从**表格或衰变曲线**求半衰期；Core 计算**不含背景**。
- **Supplement:** calculate half-life from data or decay curves **from which background has not been subtracted** (subtract it first).
- **Supplement：** 从未扣除背景的数据/曲线求半衰期（先扣背景）。
> 🧪 **Worked example 1 — no background:** a source gives **800 counts/min**; **after 30 days** it gives **200 counts/min**. 800 → 400 → 200 is 2 half-lives → half-life = 30 ÷ 2 = **15 days**.
> 🧪 **算例 1（无背景）：** 某源读数 **800 counts/min**，**30 天后**读到 **200 counts/min**。800 → 400 → 200 是 2 个半衰期 → 半衰期 = 30 ÷ 2 = **15 天**。
>
> 🧪 **Worked example 2 — background not subtracted (Supplement):** with the source removed the counter reads **20 counts/min**; with the source it reads **220 counts/min**, and **after 12 days** it reads **70 counts/min**. Correct both readings first: 220 − 20 = **200**, 70 − 20 = **50**. 200 → 100 → 50 is 2 half-lives → half-life = 12 ÷ 2 = **6 days**.
> 🧪 **算例 2（未扣背景，Supplement）：** 拿走源后计数为 **20 counts/min**；放上源为 **220 counts/min**，**12 天后**为 **70 counts/min**。先扣背景：220 − 20 = **200**，70 − 20 = **50**。200 → 100 → 50 是 2 个半衰期 → 半衰期 = 12 ÷ 2 = **6 天**。

- The **type of radiation** and the **half-life** determine which isotope is used:
- 根据**辐射类型 + 半衰期**选择应用：
  - **household smoke alarms**: α source with a long half-life (e.g. americium-241);
  - **烟雾报警器**：α 源，半衰期较长（如镅-241）；
  - **irradiating food to kill bacteria**: γ;
  - **食品辐照杀菌**：γ；
  - **sterilising equipment**: γ;
  - **医疗器械灭菌**：γ；
  - **measuring and controlling thickness**: choose the radiation according to **penetration and absorption** (β is often used for thin materials);
  - **厚度测量/控制**：根据材料厚度与射线**穿透/吸收**选择（β 常用于薄材料）；
  - **diagnosis and treatment of cancer**: γ.
  - **癌症诊断与治疗**：γ。
- **Why each choice (syllabus verb: Explain)**: **smoke alarm** — it needs a **long half-life** (otherwise the source must be replaced or re-calibrated often) **and** a **short α range** (α is stopped by a few cm of air, so it ionises only inside the detector and cannot reach people outside); smoke absorbs the α and the ion current falls → alarm;
- **为什么这样选（考纲动词 Explain）**：**烟雾报警器**——需要**长半衰期**（否则源要频繁更换或重新标定），并且 **α 射程短**（几 cm 空气就被挡住，只在探测器内部电离，照不到外面的人）；烟吸收 α、电离电流下降 → 报警；
- **irradiating food / sterilising equipment** — **γ**, because it **penetrates packaging and thick material** and kills bacteria inside; **tracers / medical diagnosis** *(beyond the syllabus list)* — a **short** half-life keeps the dose small while still lasting long enough to measure.
- **食品辐照/器械灭菌**——用 **γ**，因为它能**穿透包装和较厚材料**，从外面就能杀死里面的细菌；**示踪/医学诊断**（超出考纲列表）——用**短半衰期**，在还测得准的前提下把剂量降到最低。

**Common traps / 易错点**
- Half-life is a **statistical** property of a large number of nuclei; it does not mean every nucleus decays exactly at time T.
- 半衰期是**统计规律**，只对大量核有意义；不能说“每个核都刚好在 T 时衰变”。
- After 2 half-lives, **1/4** remains, not 1/2.
- 2 个半衰期后剩 **1/4**，不是 1/2。
- Subtract the background **before** calculating with count rates.
- 有背景时，**先减背景再计算**。
- Half-life is a property of the nucleus and is **not affected** by temperature, pressure or chemical state.
- 半衰期由核本身决定，**不受温度、压强、化学状态影响**。
  - **Why?** Chemical and thermal energies are of the order of **eV** and nuclear energy levels of the order of **keV–MeV**, so heating, squeezing or reacting a sample is far too weak to change the nuclear energy levels that fix the half-life.
  - **为什么？** 化学能、热能只有 **eV** 量级，而核能级是 **keV–MeV** 量级；加热、加压、发生化学反应都不足以改变决定半衰期的核能级。

#### 5.2.5 安全防护（Safety Precautions）

- Effects of ionising radiation on living things:
- 电离辐射对生物的影响：
  - **cell death**;
  - **细胞死亡**；
  - **mutations**;
  - **基因突变**；
  - **cancer**.
  - **癌症**。
  - Fetuses and rapidly dividing cells are more sensitive.
  - 胎儿和快速分裂的细胞更敏感。
- Safe handling:
- 安全操作：
  - store and transport in **shielded containers** (e.g. lead);
  - 用**屏蔽容器**（铅罐）储存/运输；
  - use **remote handling tools** (long tongs, manipulators);
  - 使用**远程工具**（长柄钳、机械手）；
  - store and dispose of radioactive waste safely;
  - 规范**储存与处置**放射性废料；
  - wear a **dosimeter** to monitor the accumulated dose *(beyond the syllabus — reference only)*.
  - 佩戴**剂量计**监测累积剂量（超出考纲，仅供了解）。
- Three principles of radiation protection:
- 防护三原则：
  1. **reduce exposure time**;
  1. **缩短暴露时间（time）**；
  2. **increase distance** from the source;
  2. **增大距离（distance）**；
  3. **use shielding**:
  3. **屏蔽（shielding）**：
     - α: paper or gloves (most importantly, prevent inhalation/ingestion);
     - α：纸/手套（更关键是防止吸入、食入）；
     - β: a few mm of aluminium or perspex;
     - β：几 mm 铝或有机玻璃；
     - γ: thick lead or concrete.
     - γ：厚铅或混凝土。
- **Why each principle works**: **time** → dose = dose rate × time, so the ionisations in your cells pile up the longer you stay; **distance** → the radiation is spread over a sphere of area `∝ r²`, so the dose rate at the body falls roughly as `1/r²`; **shielding** → the material absorbs the radiation before it reaches the body, so the dose is cut down.
- **每条为什么有效**：**时间** → 剂量 = 剂量率 × 时长，待得越久，细胞里累积的电离就越多；**距离** → 同样的辐射摊在面积 `∝ r²` 的球面上，体表剂量率约按 `1/r²` 下降；**屏蔽** → 材料先把辐射吸收掉，辐射才到不了人体，剂量因此被削减。

**Common traps / 易错点**
- α is not very dangerous externally, but is most dangerous if **inhaled or swallowed**.
- α 外照射危害小，但**吸入/食入**最危险。
- γ is the most penetrating; thin paper is useless – use **thick lead/concrete**.
- γ 穿透最强，薄纸无效，必须用**厚铅/混凝土**。
- The greater the distance, the smaller the dose (for a point source, approximately `∝ 1/r²`, understanding only).
- 距离越远，剂量越小（点源近似 `∝ 1/r²`，仅作理解）。
- Match the shielding to the radiation: paper for α, aluminium for β, lead for γ.
- 屏蔽材料要与辐射类型匹配：α 用纸、β 用铝、γ 用铅。

---

## Part 2.5: 直观理解（帮助记忆，不考）（Part 2.5: Intuitive understanding (for memory, not examined)）

- **Alpha scattering = firing at a hidden target blindfolded**: most balls pass straight through → mostly empty space; a few bounce off → a small, hard target; very few come straight back → the target is massive and has the same (positive) charge, so it repels the alpha particle. Hence: atom mostly empty, nucleus small and heavy, nucleus positive.
- **α 散射 = 蒙眼打靶**：你朝一个看不见的东西扔小球。大多数球直接飞过 → 前面大部分是空的；少数被弹开 → 中间有个又小又硬的靶心；极少数原路弹回 → 靶心质量大、和你“同号相斥”。对应结论：原子大部分空、核小而重、核带正电。
- **Nuclide notation = an address**: in `^A_Z X`, the lower Z is the "building number" (element/proton number) and the upper A is the "room number" (total nucleons). Same building (same Z) with different rooms (different A) = isotopes.
- **核素符号 = 门牌号**：`^A_Z X` 中，下方 Z 是“楼号”（元素种类/质子数），上方 A 是“房间号”（核子总数）。同一栋楼（同 Z）不同房间（不同 A）就是同位素。
- **Fission vs fusion = taking apart vs joining Lego**: fission splits a very large nucleus into two medium ones; fusion joins two light nuclei into a heavier one. Both make the system more stable and turn the "missing mass" into energy.
- **裂变 vs 聚变 = 拆积木 vs 拼积木**：裂变把一块很大的积木拆成两块中等积木（重核分裂）；聚变把两块小积木拼成更大的一块（轻核结合）。两者都让系统更稳定，并把“少掉的质量”变成能量。
- **α/β/γ = bowling ball, bullet, light**: α is heavy, slow and highly charged, so it interacts strongly and loses energy quickly → strong ionisation, short range; β is light, fast and singly charged → medium; γ is uncharged, like light, and rarely interacts → most penetrating, weakest ionisation. The key idea: **the more strongly it interacts with matter, the shorter its range.**
- **α/β/γ = 保龄球、子弹、光**：α 又重又慢、带电多，一路碰撞，很快交出能量 → 电离强、穿透弱；β 轻而快、带电少，碰撞少一些 → 中等；γ 不带电、像光，很少与原子作用 → 穿透最强、电离最弱。**越容易与物质作用，穿透越短**，这是理解三者的钥匙。
- **Random decay = rolling dice**: each nucleus has a certain probability of decaying at any moment; you cannot predict which one or when. With very many nuclei, the statistical pattern is stable → half-life.
- **衰变的随机性 = 掷骰子**：每个核每一刻都有一定概率衰变，你无法预测哪一个、哪一刻；但核数量很大时，统计规律非常稳定 → 半衰期。
- **Half-life = halving**: 800 → 400 → 200 → 100; after n half-lives, `(1/2)^n` remains. It is not "the lifetime of every nucleus is T".
- **半衰期 = 对半砍**：800 → 400 → 200 → 100，每过一个半衰期剩一半；n 个半衰期后剩 `(1/2)^n`。它不是“每个核的寿命都是 T”。
- **Background radiation = background noise**: measure the "noise" without the source, then subtract it → corrected count rate.
- **背景辐射 = 背景噪音**：先测“没有样品时的噪音”，再在测样品时减去它 → 校正计数率。
- **Protection = less sun, more distance, an umbrella**: reduce time, increase distance, use shielding; paper for α, aluminium for β, lead for γ.
- **防护 = 少晒、离远、打伞**：缩短时间、增大距离、加屏蔽；α 用纸、β 用铝、γ 用铅。
- **Deflection = positive and negative charges go opposite ways**: α is positive, β is negative → in an electric field they go to opposite plates; γ is uncharged → undeflected.
- **电场/磁场偏转 = 正负电荷走相反方向**：α 带正电、β 带负电 → 电场中一个偏负极、一个偏正极；γ 不带电 → 直着走。
- **Mass defect = a little mass "disappears"**: after fission/fusion the total mass is slightly smaller, and the missing mass becomes energy (`E = mc²`); 0625 only requires the qualitative statement "mass decreases, energy is released" – no calculation.
- **质量亏损 = 质量“少了一点”**：裂变/聚变后总质量略小，少掉的质量按 `E = mc²` 变成能量；0625 只要求定性说“质量减少、释放能量”，不要求算。

---

## Part 3: 必背公式与关系（Equations and Relationships）

| Quantity | Relationship | Notes |
|---|---|---|
| Nucleon number | `A = Z + N` | N = number of neutrons |
| Alpha decay | `A − 4`, `Z − 2` | emits `^4_2 He` |
| Beta-minus decay | `A` unchanged, `Z + 1` | `n → p + e⁻` |
| Gamma emission | `A`, `Z` unchanged | emits a photon |
| Half-life | remaining `(1/2)^n` | n = number of half-lives |
| Corrected count rate | measured − background | counts/s or counts/min |
| Nuclear charge | relative charge `+Z` | nucleus is positive |
| Nuclear mass | relative mass ≈ `A` | nucleon number approximates mass |

| 名称 | 关系式 | 说明 |
|---|---|---|
| 核子数 | `A = Z + N` | N 为中子数 |
| α 衰变 | `A − 4`，`Z − 2` | 放出 `^4_2 He` |
| β⁻ 衰变 | `A` 不变，`Z + 1` | `n → p + e⁻` |
| γ 发射 | `A`、`Z` 不变 | 放出光子 |
| 半衰期 | 剩余 `(1/2)^n` | n 为半衰期个数 |
| 校正计数率 | 实测 − 背景 | 单位 counts/s 或 counts/min |
| 核电荷 | 相对电荷 `+Z` | 核带正电 |
| 核质量 | 相对质量 ≈ `A` | 核子数近似质量数 |

Decay examples:

常用衰变示例：

- α: `^238_92 U → ^234_90 Th + ^4_2 He`
- α：`^238_92 U → ^234_90 Th + ^4_2 He`
- β⁻: `^14_6 C → ^14_7 N + ^0_-1 e`
- β⁻：`^14_6 C → ^14_7 N + ^0_-1 e`
- γ: `^60_27 Co* → ^60_27 Co + γ` (* = excited state)
- γ：`^60_27 Co* → ^60_27 Co + γ`（* 表示激发态）

---

## Part 4: 高频易错点速查（Common Traps）

| Wrong statement | Correct understanding |
|---|---|
| Most alpha particles passing straight through shows the nucleus is positive | It shows the atom is **mostly empty space**; deflection/rebound shows the positive, massive nucleus |
| Isotopes have the same mass number | Same **proton number**, different **neutron number** |
| Fission is light nuclei joining | Fission is a **heavy nucleus splitting**; fusion is light nuclei joining |
| Alpha is weakly ionising but highly penetrating | Alpha is the **most ionising, least penetrating** |
| Gamma is deflected in an electric field | Gamma is **uncharged**, so it is not deflected |
| Beta particles come from orbiting electrons | They come from a **neutron changing into a proton** in the nucleus |
| Gamma emission changes the element | Gamma leaves **A and Z unchanged** |
| After 2 half-lives, half remains | **One quarter** remains: `(1/2)² = 1/4` |
| Heating a sample changes its half-life | Half-life is a nuclear property, **unaffected** by external conditions |
| Count rate can be used without subtracting background | Subtract it **when** you need the source's own count rate |
| Alpha is most dangerous externally | Alpha is easily stopped by paper; it is dangerous if **inhaled/swallowed** |
| Paper shields gamma | Gamma needs **thick lead/concrete** |

| 错误说法 | 正确理解 |
|---|---|
| 大多数 α 直穿说明核带正电 | 说明原子**大部分是空的**；核带正电由“偏转/反弹”说明 |
| 同位素质量数相同 | 质子数相同、**中子数不同** |
| 裂变是轻核结合 | 裂变是**重核分裂**；聚变是轻核结合 |
| α 电离弱、穿透强 | α **电离最强、穿透最弱** |
| γ 在电场中偏转 | γ **不带电**，不偏转 |
| β 来自核外电子 | β 来自**核内中子转变** |
| γ 改变元素种类 | γ **不改变 A、Z** |
| 2 个半衰期后剩一半 | 剩 **(1/2)² = 1/4** |
| 半衰期可被加热改变 | 半衰期是核性质，**不受外界影响** |
| 计数率不用减背景 | 需要样品**本身**的计数率时才减背景 |
| α 外照射最危险 | α 外照射易挡；**吸入/食入**才危险 |
| γ 用纸就能挡 | γ 需**厚铅/混凝土** |

---

## Part 5: Paper 4 答题模板（Paper 4 Answer Templates）

> 说明：答题模板的答案保留英文原文，便于直接背诵；标题为中英对照。

- **Alpha scattering / α 散射结论**：Most alpha particles passed straight through, showing that the atom is mostly empty space. A few were deflected and very few bounced back, showing that the mass and positive charge are concentrated in a very small nucleus.
- **Ion formation / 离子形成**：An atom becomes a positive ion by losing electrons and a negative ion by gaining electrons.
- **Isotopes / 同位素**：Isotopes are atoms of the same element with the same number of protons but different numbers of neutrons.
- **Fission/fusion / 裂变/聚变**：Nuclear fission is the splitting of a heavy nucleus into lighter nuclei, releasing energy. Nuclear fusion is the joining of light nuclei to form a heavier nucleus, releasing energy.
- **Background radiation / 背景辐射**：Background radiation is ionising radiation present in the environment from natural sources such as radon, rocks and buildings, food and drink, and cosmic rays.
- **Corrected count rate / 校正计数率**：Corrected count rate = measured count rate − background count rate.
- **Three emissions / 三种辐射**：Alpha particles are helium nuclei, beta particles are fast electrons, and gamma radiation is electromagnetic radiation. Alpha is the most ionising and least penetrating; gamma is the least ionising and most penetrating.
- **Electric field deflection / 电场偏转**：Alpha particles are deflected towards the negative plate, beta particles towards the positive plate, and gamma radiation is not deflected.
- **Alpha decay / α 衰变**：In alpha decay, the nucleon number decreases by 4 and the proton number decreases by 2.
- **Beta decay / β 衰变**：In beta decay, a neutron in the nucleus changes into a proton and an electron; the nucleon number is unchanged and the proton number increases by 1.
- **Half-life / 半衰期**：The half-life is the time taken for half the nuclei of a radioactive isotope in a sample to decay. After n half-lives, the fraction remaining is `(1/2)^n`.
- **Safety / 安全防护**：Reduce exposure time, increase the distance from the source, and use appropriate shielding (paper for alpha, aluminium for beta, thick lead for gamma).

---

## Part 6: 关键词词汇表（Keyword Glossary）

| Keyword | Definition |
|---|---|
| **Atom** | the smallest neutral unit of an element, made of a nucleus and orbiting electrons |
| **Nucleus** | the positively charged centre of an atom, containing protons and neutrons |
| **Proton** | relative charge +1, relative mass 1 |
| **Neutron** | no charge, relative mass 1 |
| **Electron** | relative charge −1, very small mass |
| **Ion** | an atom that has lost or gained electrons |
| **Proton number Z** | number of protons; determines the element |
| **Nucleon number A** | number of protons + neutrons |
| **Nuclide notation** | `^A_Z X` |
| **Isotope** | same proton number, different neutron number |
| **Alpha particle** | helium nucleus `^4_2 He` |
| **Beta particle** | fast electron `^0_-1 e` |
| **Gamma radiation** | high-frequency electromagnetic radiation / photon |
| **Ionising** | removing electrons from atoms to form ions |
| **Penetrating power** | ability to pass through matter |
| **Background radiation** | ionising radiation naturally present in the environment |
| **Count rate** | counts per unit time (counts/s or counts/min) |
| **Corrected count rate** | measured count rate − background count rate |
| **Spontaneous** | happening without external trigger |
| **Random** | impossible to predict which nucleus decays or when |
| **Radioactive decay** | unstable nucleus emits radiation and becomes more stable |
| **Half-life** | time for half the nuclei in a sample to decay |
| **Fission** | splitting of a heavy nucleus |
| **Fusion** | joining of light nuclei |
| **Mutation** | change in genetic material caused by radiation |
| **Shielding** | material used to absorb radiation |
| **Dosimeter** | device that monitors accumulated radiation dose *(beyond the syllabus)* |

| 关键词 | 定义 |
|---|---|
| **Atom**（原子） | 由原子核和核外电子组成 |
| **Nucleus**（原子核） | 原子中心，含质子和中子，带正电 |
| **Proton**（质子） | 相对电荷 +1，相对质量 1 |
| **Neutron**（中子） | 不带电，相对质量 1 |
| **Electron**（电子） | 相对电荷 −1，质量很小 |
| **Ion**（离子） | 原子失去/得到电子后带电 |
| **Proton number Z**（质子数） | 核内质子数，决定元素 |
| **Nucleon number A**（核子数） | 质子数 + 中子数 |
| **Nuclide notation**（核素符号） | `^A_Z X` |
| **Isotope**（同位素） | 质子数相同、中子数不同 |
| **Alpha particle**（α 粒子） | 氦核 `^4_2 He` |
| **Beta particle**（β 粒子） | 高速电子 `^0_-1 e` |
| **Gamma radiation**（γ 辐射） | 高频电磁波/光子 |
| **Ionising**（电离） | 使原子失去电子形成离子 |
| **Penetrating power**（穿透能力） | 穿过物质的本领 |
| **Background radiation**（背景辐射） | 环境中天然存在的电离辐射 |
| **Count rate**（计数率） | 单位时间计数（counts/s 或 /min） |
| **Corrected count rate**（校正计数率） | 实测 − 背景 |
| **Spontaneous**（自发） | 不受外界触发，自行发生 |
| **Random**（随机） | 无法预测哪一个核、何时衰变 |
| **Radioactive decay**（放射性衰变） | 不稳定核发射辐射变成更稳定的核 |
| **Half-life**（半衰期） | 一半核衰变所需时间 |
| **Fission**（裂变） | 重核分裂 |
| **Fusion**（聚变） | 轻核结合 |
| **Mutation**（突变） | 辐射导致基因改变 |
| **Shielding**（屏蔽） | 用材料吸收辐射 |
| **Dosimeter**（剂量计） | 监测累积辐射剂量（超出考纲） |

---

## Part 7: 考前自检（Final Self-check）

1. Can you describe the structure of the atom and how ions form?
1. 原子结构、离子形成能说清？
2. Can you link the three observations of alpha scattering to the three conclusions?
2. α 散射的三个现象与三个结论能一一对应？
3. Do you know the relative charges of protons, neutrons and electrons, and how to calculate Z, A and N?
3. 质子/中子/电子的相对电荷；Z、A、N 的关系会算？
4. Can you write nuclide notation and define isotopes?
4. 核素符号会写？同位素定义能说？
5. Can you distinguish fission and fusion and balance nuclear equations?
5. 裂变与聚变的区别、核反应方程会配平？
6. Do you know the four sources of background radiation and how to calculate a corrected count rate?
6. 背景辐射的四个来源？计数率与校正计数率？
7. Can you compare α, β and γ in nature, charge, ionising power and penetrating power?
7. α/β/γ 的本质、电荷、电离能力、穿透能力能列表？
8. Can you describe their deflection in electric and magnetic fields?
8. 电场/磁场中三种辐射如何偏转？
9. Can you write decay equations for α, β and γ and state the changes in A and Z?
9. α、β、γ 衰变对 A、Z 的影响会写方程？
10. Can you define half-life, use `(1/2)^n`, and find half-life from a curve?
10. 半衰期定义、`(1/2)^n` 计算、从曲线求半衰期？
11. Can you choose an isotope for smoke alarms, food irradiation, sterilisation, thickness control and cancer treatment?
11. 半衰期与辐射类型如何决定应用（烟雾报警器、辐照、灭菌、测厚、癌症）？
12. Can you explain the effects of radiation on living things and the three safety principles (time, distance, shielding)?
12. 辐射对生物的影响与防护三原则（时间、距离、屏蔽）？
