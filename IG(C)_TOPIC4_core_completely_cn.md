# IGCSE Physics 0625 – Topic 4: Electricity and Magnetism（电与磁）（Core 专用版）

> **Core 专用版**：只保留 0625 考纲 **Core** 层级条目，与 `(E)` 版同源（Core / Extended 是同一份考纲的两档，不是“完整版 → 删减版”的关系）。
> 📘 **学习顺序版（Learning-order edition）：** Part 2 的 Core 内容与 `IG(C)_TOPIC4_core_cn.md` 相同，只是顺序不同。相对考纲顺序版的**主要**改动见下：
>
> ① Part 2 按学习顺序重排，小节编号仍是考纲编号；② Part 2 增一句导语；③ 4.5 增一句导语；④ Part 1 增「学习序 / 硬前置」两列；⑤ 原 Part 1 的 Memory hook 移到 Part 1 表下；⑥ Part 3 的公式速查改为 **Core-only**（原版含 Supplement 公式）；
>
> 两个版本由同一次提交（`e7f1bbf`）产出、内容同步。同一次提交也**修正了考纲顺序版本身**（`end effects`、`brushes`、例题编号、电费 `¥0.50` 等），所以考纲顺序版并非“未改”。
> 小节内的 *Common traps* 已省略；Core 易错点汇总见 Part 4。
> **Core-only edition.** Supplement, Extension and not-examined content has been removed.

- 这份笔记由 LG-leo 整理和维护。如果你觉得这份笔记对你有帮助，欢迎在 GitHub 上关注我或给我一个 ⭐，这能帮助我持续产出更多免费的学习资源。
- 我的其他课程笔记：https://github.com/LG-leo?tab=repositories
- This note is maintained by LG-leo. If you find it helpful, feel free to follow me or leave a ⭐ on GitHub. It helps me keep producing more free study resources. Check out my other notes: https://github.com/LG-leo?tab=repositories
- 🇨🇳 国内镜像（GitCode）：https://gitcode.com/oiiioiiiooiiioio/IGCSE_physics_note

> ⚠️ **A note on AI chat tools for this chapter.** **Do not use GPT to study this chapter.** In testing (Dec 2026) GPT was the only assistant that gave *confident but wrong* explanations here: it silently fixes a quantity you never fixed (for example, treating the power wasted in the cable as a constant and then “deducing” that the cable resistance must increase), and it covers the missing premise with hedging. Claude, DeepSeek, Qwen, GLM and MiniMax did **not** do this in the same tests. If you ask GPT anyway, make it state **which quantity is fixed and which quantity changes** before it answers, and check every formula against this note or the syllabus — **a formula that cannot be derived from a syllabus statement or from two known equations does not exist.**

> ⚠️ **关于用 AI 聊天工具学这一章。** **不要用 GPT 学本章。** 实测（2026 年 12 月）中，GPT 是唯一在本章给出“自信但错误”解释的助手：它会**替你固定一个你并没有固定的量**（例如把电缆损耗当成常量，再“推出”电缆电阻必须增大），然后用限定语把缺失的前提盖住。同样的测试中，Claude、DeepSeek、Qwen、GLM、MiniMax **没有**出现这个问题。如果一定要问 GPT，先要求它写出**哪个量固定、哪个量变化**再作答，并把它给的每个公式对照本笔记或考纲核对——**凡不能由考纲条目或两个已知公式推出的公式，都视为不存在。**


---

## Part 1: 考纲结构（Syllabus Structure）

| No. | Content | Chinese | 学习序 | 硬前置 |
|-----|---------|---------|:------:|--------|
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

> **怎么看这张表：** 行序仍是**考纲顺序**，方便按编号查点；*学习序* 列才是 Part 2 的阅读顺序。学习序为 `—` 的是标题行，不是教学单元。同一编号的小节属于同一阶段；4.2 内部仍按 4.2.1 → 4.2.5 的顺序读。学习序 ⑨ 对应 4.5.2 交流发电机（Supplement，本 Core 版省略），所以编号从 ⑧ 直接跳到 ⑩。

> 🗺️ **学习路径：** ①4.2 → ②4.3 → ③4.4 → ④4.1 → ⑤4.5.3 → ⑥4.5.4 → ⑦4.5.5 → ⑧4.5.1 → ⑩4.5.6（⑨=4.5.2 属 Supplement，本版省略）。

> 说明：本文件只收录 Core 内容，不含 Supplement。

> 🧠 **记忆框架（按考纲顺序）：** 磁（4.1）→ 电学量（4.2）→ 电路（4.3）→ 安全（4.4）→ 电磁效应（4.5）。考前用这条线回忆；日常学习按上表的*学习序*读。

---

## Part 2: 考点整理（Knowledge Points）

> **本部分按学习顺序排列，不按考纲顺序。** 小节编号仍是考纲编号，所以 `4.5.3` 会出现在 `4.5.1` 之前。要按考纲查点，看 Part 1 的表。

### 4.2 电学量（Electrical Quantities）

- 4.2 answers five questions about charge: **how much** (Q), **how fast it flows** (I), **how much energy each unit charge carries or gives up** (e.m.f. and p.d.), **how hard the flow is** (R), and **how fast energy is transferred** (P).
- 4.2 围绕电荷回答五个问题：**有多少电荷**（Q）、**流得多快**（I）、**每单位电荷携带或交出多少能量**（e.m.f. 与 p.d.）、**流动有多难**（R）、**能量转移多快**（P）。

#### 4.2.1 电荷（Electric Charge）

- Two types of charge: **positive** and **negative**.
- 两种电荷：**正电荷（positive）** 与 **负电荷（negative）**。
- **Like charges repel, unlike charges attract**.
- **同种电荷相斥，异种电荷相吸**。
- A **neutral** object contains **equal amounts** of positive and negative charge — it is not "charge-free".
- **中性（neutral）** 物体内正、负电荷**等量**，并不是"没有电荷"。
- **Charging by friction**: rub two insulators together (e.g. a plastic rod or balloon on a cloth); the rubbed object attracts small pieces of paper; an **electroscope** can detect the charge.
- **摩擦起电**：把两个绝缘体相互摩擦（如塑料尺/气球与毛布）；摩擦后的物体能吸引纸屑；用**验电器（electroscope）** 检测电荷。
- **The mechanism**: only **negative charge (electrons)** is transferred; protons do not move.
- **摩擦起电的实质**：只有**负电荷（电子）** 发生转移，质子不移动。
  - Losing electrons → positive charge; gaining electrons → negative charge.
  - 失去电子 → 带正电；得到电子 → 带负电。
  - The two objects receive **equal and opposite** charges.
  - 两个物体带**等量异种**电荷。
- **Electroscope (detection only)**: touching the cap with a charged object **transfers** charge to the electroscope; bringing a charged object near also makes the leaf diverge. A **bigger angle means more charge**. How the charge redistributes inside the electroscope (cap opposite / leaf same) is *beyond the Core syllabus* and is **not required**.
- **验电器（只要求会用于检测电荷）**：带电体接触金属盘时**电荷转移到验电器**；带电体仅靠近时金箔也会张开。**张角越大说明电荷越多**。验电器内部电荷如何重新分布（盘异号、杆与箔同号）**超出 Core 考纲，不要求**。
- **Conductors vs insulators experiment**: test whether charge can move through different materials.
- **导体与绝缘体实验**：用不同材料连接/接触验电器，观察电荷能否转移。
- **Electron model**:
- **电子模型**：
  - Conductors (copper, aluminium, graphite) have **free electrons** that can move;
  - 导体（铜、铝、石墨）：有**自由电子**，电荷容易移动；
  - Insulators (plastic, glass, dry wood) have electrons that are not free to move.
  - 绝缘体（塑料、玻璃、干木头）：电子被束缚，电荷不易移动。

  - **Electric field strength `E` is a *vector*** *(Supplement 4.2.1 items 8–10)*: a field is a region where a charge experiences a force, and the field direction is the direction of the force on a **positive** charge. The formula `E = F/Q` is **not in the 0625 syllabus** (A-Level only) — do not use it in your answers.
  - **电场强度 `E` 是矢量** *（Supplement 4.2.1 第 8–10 条）*：电场是电荷受力的区域，电场方向 = **正电荷**受力的方向。计算公式 `E = F/Q` **不在 0625 考纲内**（属 A-Level），答题不要用。

#### 4.2.2 电流（Electric Current）

- Electric current is the **rate of flow of charge**.
- 电流是**每秒通过某点的电荷量**。
- **Ammeter**: connected **in series**; analogue and digital ammeters have different ranges.
- **电流表（ammeter）**：**串联**接入电路；模拟/数字电流表有不同量程。
- **Electrical conduction in metals**: the metal's **free electrons** move fast but **at random**, so by themselves they carry **no net current**. A p.d. across the wire pushes them along it in **one direction**; this slow overall **drift** on top of the random motion is the current.
- **金属导电（electrical conduction）**：金属中的**自由电子**运动很快但方向**随机**，所以本身不产生净电流。导线两端加上电压后，电子被**沿导线同一方向**推动；在热运动之上叠加的这个缓慢整体**漂移**就是电流。
- **Direct current (d.c.)**: current flows in one direction; **alternating current (a.c.)**: current repeatedly reverses direction.
- **直流（d.c.）**：电流方向不变；**交流（a.c.）**：电流方向周期性改变。
- **Why a.c. behaves like this (the underlying reason):**
- **a.c. 为什么是这样（底层原因）：**
  - An **a.c. generator** is a coil spinning in a magnetic field. During one half-turn the left side of the coil moves upward through the field while the right side moves downward; half a turn later the two sides have swapped places, so the side that was cutting upward is now cutting downward. The induced e.m.f. therefore **reverses every half-turn** — alternating current is what a rotating coil produces naturally, not a design choice. *(The a.c. generator itself is Supplement 4.5.2; this paragraph is the “why”.)*
  - **交流发电机**就是**一个在磁场中转动的线圈**。半圈之内，线圈左侧向上切过磁场、右侧向下；再过半圈，两侧位置互换——原来向上切的那一侧变成向下切。所以**感应电动势必然每半圈反向一次**：交流不是人为设计，而是“转动的线圈”天然产生的结果。*（交流发电机本身属 Supplement 4.5.2，这一段讲的是“为什么”。）*
  - **Why the graph is a smooth sine, not a square wave:** the *rate* at which the sides cut the field lines changes continuously — greatest when the coil plane is **parallel** to the field (sides moving straight across the lines), zero when the coil plane is **perpendicular** (sides moving along the lines). A greater rate of cutting gives a greater e.m.f., so the e.m.f. rises and falls smoothly and passes through zero twice per turn. *(4.5.1 Core 3 — factors affecting the magnitude of an induced e.m.f.)*
  - **为什么图像是平滑的正弦波而不是方波：** 线圈两侧**切割磁感线的速率**在连续变化——线圈平面与磁场**平行**时两侧垂直切割、速率最大；与磁场**垂直**时两侧顺着磁感线走、速率为零。切割速率越大电动势越大，所以电动势每转一圈平滑地升降、两次经过零。*（4.5.1 Core 第 3 条：影响感应电动势大小的因素。）*
  - **Why 50 Hz:** the frequency is fixed by the rotation speed (and the number of pole pairs) — 50 Hz means 50 complete turns every second, so the direction reverses 100 times a second.
  - **为什么是 50 Hz：** 频率由转速（和磁极对数）决定——50 Hz 就是每秒转 50 整圈，方向每秒反向 100 次。
  - **Why the grid uses a.c. and not d.c.:** a transformer works only when the current in the primary is **changing** — a steady d.c. gives a steady magnetic field and induces no e.m.f. at all. a.c. therefore makes transformers possible, transformers make high-voltage transmission possible, and **high-voltage transmission wastes less energy in the cables** (Core 4.5.6 items 4–5). *(The transformer principle and the `P = I²R` loss calculation are Supplement 4.5.6 items 6 and 8.)*
  - **为什么电网用 a.c. 不用 d.c.：** 变压器只在初级电流**变化**时才能工作——恒定直流产生恒定磁场，次级一点电动势都没有。所以有 a.c. 才有变压器，有变压器才能升压远距离输电，而**高压输电在电缆上浪费的能量少得多**（Core 4.5.6 第 4–5 条）。*（变压器原理与 `P = I²R` 损耗计算属 Supplement 4.5.6 第 6、8 条。）*
  - **Common misconception:** in a.c. the electrons do **not** travel from the power station to the house. At 50 Hz they only vibrate back and forth by a few micrometres; the **energy** is carried by the electromagnetic field, not by electrons making the journey.
  - **常见误解：** a.c. 里电子**不会**从电厂“跑”到你家。50 Hz 下电子只有零点几微米（1 mm² 铜导线通 1 A 时约 0.2 µm）的来回抖动；传递能量的是**电磁场**，不是电子本身的长途迁移。
- **A microscopic view — two layers of electron motion:**
- **微观图像：电子的两层运动**
  - Every free electron in the wire is (i) moving **randomly** in all directions at about 10⁶ m/s and (ii) **drifting** along the wire at about 10⁻⁴ m/s. Random motion gives **no net current** — only the drift carries charge. The two speeds differ by about **10¹⁰**, so “switching on” hardly disturbs the random motion at all.
  - 导线中每个自由电子同时在做两件事：(i) 以约 10⁶ m/s 的速率**向各个方向随机**运动；(ii) 以约 10⁻⁴ m/s 的速率**沿导线漂移**。随机运动**不产生净电流**，只有漂移才运送电荷。两者相差约 **10¹⁰ 倍**，所以“合上开关”几乎扰动不到电子的随机运动。
  - **Direction of motion — the only real difference:** in **d.c.** the drift keeps the **same direction**, so each electron's net displacement keeps growing one way (≈0.07 mm every second); in **a.c.** the drift **reverses every half-cycle** (100 times a second at 50 Hz), so an electron only shuffles back and forth through ≈0.2 µm and its **net displacement is zero**.
  - **运动方向的差别（唯一真正的差别）：** d.c. 里漂移**方向恒定**，每个电子的净位移朝一个方向不断累积（每秒约 0.07 mm）；a.c. 里漂移**每半周期反向**（50 Hz 下每秒 100 次），电子只在约 0.2 µm 的范围内来回抖动，**净位移为零**。

```text
d.c. —— 只看方向（不按比例）；从左到右是「时间」，不是空间位置

常规电流 conventional current  ────────────────►
电子漂移 electron drift        ◄────────────────
                              一直同向 / same direction all the time

a.c.（50 Hz）—— 只看方向；从左到右是「时间」

                       0–0.01 s        0.01–0.02 s     0.02–0.03 s
常规电流 conventional current   ────►           ◄────           ────►
电子漂移 electron drift         ◄────           ────►           ◄────
反向发生在                     ↑               ↑               ↑
                      （每次过零反向一次，即每 0.01 s）
```

  - **Why energy flows one way even though the electrons only shake:** across a resistor the p.d. and the current **reverse together**, so the instantaneous power `P = VI` is **always positive** — two minus signs make a plus. Energy therefore flows from the supply into the load during *both* halves of the cycle. *(Charges shaking ≠ energy shaking.)*
  - **为什么电子只在抖，能量却单向流：** 在电阻上，电压与电流**同时反向**，所以瞬时功率 `P = VI` **始终为正**——两个负号相乘得正。因此在**两个半周期里**能量都是从电源流向负载。*（电荷在抖 ≠ 能量在抖。）*
  - **Two consequences that only make sense at this level:** (i) a transformer responds only to a **changing** current — a steady d.c. gives a steady field, so the flux linking the secondary never changes and no e.m.f. is induced; (ii) a filament lamp does **not** appear to flicker at 50 Hz, because the filament cannot cool down within the 10 ms of one half-cycle.
  - **两个只有在这个层面才说得通的后果：** (i) 变压器只对**变化的**电流有反应——恒定直流产生恒定磁场，穿过次级线圈的磁通量从不变化，因此没有感应电动势；(ii) 50 Hz 下灯丝**看不出闪烁**，因为灯丝在半个周期（10 ms）内来不及冷却。
  - *(These are reasoning aids. The examined statement is 4.2.2 Core 4 — know the difference between a.c. and d.c.)*
  - *（这部分是推理辅助。真正的考点是 4.2.2 Core 第 4 条：知道 a.c. 与 d.c. 的区别。）*
  - **λ (wavelength) does not belong here — for either d.c. or a.c.:**
  - **λ（波长）在这里不适用，d.c. 和 a.c. 都一样：**
    - **d.c.** has **no repeating cycle** at all, so it has **no period and no wavelength**;
    - **d.c.** 根本没有**重复循环**，所以它**既没有周期、也没有波长**；
    - **a.c.** repeats in **time**, which gives it a **period `T`** (and `f = 1/T`), but the current in a wire is not a travelling wave, so **λ is not used** for it;
    - **a.c.** 在**时间**上重复，因此有**周期 `T`**（以及 `f = 1/T`），但导线里的电流不是行波，所以**不用 λ** 描述它；
    - **λ** is the **distance** between neighbouring crests of a **wave** (Topic 3), in metres. Watch out: on a displacement–**time** graph the mark for “one full cycle” looks exactly like the λ mark on a displacement–**distance** graph — same picture, different quantity (time vs distance).
    - **λ** 是**波**相邻两个波峰之间的**距离**（Topic 3），单位米。注意：位移–**时间**图上“一个完整循环”的标注，和位移–**距离**图上的 λ 标注长得一模一样——图形相同，量不同（时间 vs 距离）。
  - **Reading the a.c. waveform** (the graph of current or e.m.f. against time):
  - **怎么读 a.c. 的波形图**（电流或电动势随时间变化的图）：
    - **amplitude `A`** (also written `I₀` or `V₀`): the maximum value measured from the zero line — the height of a peak. A symmetrical a.c. supply has the same amplitude in both directions;
    - **振幅 `A`**（也写作 `I₀` 或 `V₀`）：从零线量起的最大值——就是波峰的高度。对称的交流电源，两个方向的振幅相同；
    - **peak** = **crest** (波峰): the maximum value in one direction; **trough** (波谷): the maximum in the opposite direction — for a symmetrical supply the two are the same size;
    - **峰值 = 波峰（peak = crest）**：一个方向上的最大值；**波谷（trough）**：相反方向上的最大值——对称的电源两者大小相同；
    - **zero**: the instant the current changes direction — the graph crosses the axis and the current is momentarily zero;
    - **零点（zero）**：电流换方向的那一瞬间——图线穿过坐标轴，此时电流瞬时为零；
    - **period `T`**: the time for one complete cycle; **frequency `f = 1/T`**. At 50 Hz, `T = 1/50 = 0.02 s`: every 0.02 s there is **one peak, one trough and two zeros**, and the direction reverses at each zero.
    - **周期 `T`**：完成一个完整循环所需的时间；**频率 `f = 1/T`**。50 Hz 时 `T = 1/50 = 0.02 s`：每 0.02 s 有**一个波峰、一个波谷、两个零点**，每次过零方向就反一次。
    - *(Sketching/reading these graphs and linking peaks, troughs and zeros to the coil position is Supplement 4.5.2 item 2.)*
    - *（画出并读懂这类图像、把峰值/波谷/零点与线圈位置对应起来，属 Supplement 4.5.2 第 2 条。）*

![交流电：电流方向每半个周期反转](images/topic4_ac_current.png)

> Figure: the current reverses direction every half cycle; red and blue show the two opposite directions.
> 图：a.c. 的电流方向每半个周期反转一次；红色/蓝色分别表示两个相反的电流方向。

#### 4.2.3 电动势与电势差（Electromotive Force and Potential Difference）

- **e.m.f.**: the electrical work done by a source in moving **unit charge** around a **complete circuit**; measured in **volts (V)**.
- **电动势（e.m.f.）**：电源把**单位电荷**沿**完整回路**移动所做的电功；单位**伏特（V）**。
- **p.d.**: the work done by **unit charge** as it passes through a **component**; measured in **volts (V)**.
- **电势差（p.d.）**：**单位电荷通过某个元件**时所做的功；单位**伏特（V）**。
- **Voltmeter**: connected **in parallel** across the component or supply; analogue and digital voltmeters have different ranges.
- **电压表（voltmeter）**：**并联**接在被测元件/电源两端；模拟/数字电压表有不同量程。

#### 4.2.4 电阻（Resistance）

- `R = V / I`, unit **ohm (Ω)**.
- 电阻定义式：`R = V / I`，单位**欧姆（Ω）**。
- **Experiment to determine resistance**:
- **测电阻实验**：
  - ammeter in series with the resistor; voltmeter in parallel across it;
  - 电流表**串联**、电压表**并联**在待测电阻两端；
  - use a variable resistor to obtain several pairs of V and I;
  - 用可变电阻改变电流，记录多组 V、I；
  - calculate `R = V / I` for each pair.
  - 计算 `R = V / I`。
- **Qualitative relationship for a metallic wire**:
- **金属导线电阻的定性关系**：
  - the longer the wire, the greater the resistance;
  - 导线**越长**，电阻越大；
  - the greater the cross-sectional area, the smaller the resistance.
  - **横截面积越大**，电阻越小。

#### 4.2.5 电能与电功率（Electrical Energy and Electrical Power）

- Circuits transfer energy from a source (cell or mains supply) to components and then to the surroundings.
- 电路把电能从电源（电池/市电）传给元件，再转化为其他形式散失到环境。
- Power: `P = I V`, unit **watt (W)**.
- 电功率：`P = I V`，单位**瓦特（W）**。
- Energy: `E = I V t`, unit **joule (J)**.
- 电能：`E = I V t`，单位**焦耳（J）**。
- **Kilowatt-hour (kWh)**: a practical unit of energy; `1 kWh = 3.6 × 10⁶ J`.
- **千瓦时（kWh）**：能量单位；`1 kWh = 3.6 × 10⁶ J`。
- **定义**：1 kW 的用电器工作 1 小时所消耗的能量（`1 kWh = 1000 W × 3600 s = 3.6 × 10⁶ J`）。
- Cost: `cost = energy used in kWh × price per kWh`.
- 电费：`费用 = 能耗(kWh) × 单价`。

### 4.3 电路（Electric Circuits）

#### 4.3.1 电路图与元件（Circuit Diagrams and Circuit Components）

**Core: recognise the symbols and know how the components behave / Core：需要认识符号并知道其在电路中的行为**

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

- **Draw and interpret circuit diagrams** containing the components listed above.

| 元件 | 作用/行为 |
|---|---|
| cell / battery | 提供 e.m.f. |
| d.c. power supply（长线 = +，短线 = −） | 恒定直流电源 |
| a.c. power supply | 交流电源 |
| generator | 提供 e.m.f.（发电机） |
| switch | 接通/断开电路 |
| junction of conductors | 导线连接点（用一个圆点表示） |
| earth / ground | 参考点；也是安全接地端 |
| fixed resistor | 固定电阻 |
| variable resistor | 电阻可调 |
| potential divider | 分压（两电阻串联，从分压点取出电压） |
| heater | 电能 → 内能 |
| thermistor（NTC only） | 温度升高 → 电阻**减小**；**NTC** = **negative temperature coefficient**（负温度系数）：温度升高 → 载流子增多 → 电阻下降 |
| LDR（light-dependent resistor） | 光照增强 → 电阻**减小** |
| lamp | 电能 → 光/热 |
| motor | 电能 → 动能 |
| bell | 电能 → 声 |
| ammeter | 测电流，**串联** |
| voltmeter | 测电压，**并联** |
| magnetising coil | 通电产生磁场（电磁铁） |
| transformer | 改变交流电压 |
| fuse | 电流过大时熔断 |
| relay coil | 电磁线圈（电磁开关） |

> 📌 官方符号表在 **0625 考纲 p.49「Electrical symbols」** —— 以那一页的图形为准。各家教材在笔画细节上不同（例如保险丝中间的线、变压器线圈的画法）；考卷上出现的符号，按官方那页来认，不要以某一本教材为准。

- **要会画、会读电路图**：包含上表列出的元件。

#### 4.3.2 串联与并联（Series and Parallel Circuits）

- In a series circuit the **current is the same at every point**.
- 串联电路：**电流处处相同**。
- Construct and use series and parallel circuits.
- 会连接并使用串联、并联电路。
- Sources in series: the combined e.m.f. is the sum of the individual e.m.f.s **when they are connected in the same direction**; a reversed cell subtracts from the total.
- 多个电源**串联**：**同向**连接时，总 e.m.f. = 各电源 e.m.f. 之和；接反的电源要**减去**。
- Resistors in series: `R = R₁ + R₂ + …`
- 串联电阻：`R = R₁ + R₂ + …`
- In a parallel circuit, the **current from the source is larger than the current in each branch**.
- 并联电路：**电源电流大于任一支路电流**。
- The combined resistance of two resistors in parallel is **less than the resistance of either resistor**.
- 两个电阻并联：**总电阻小于任一支路电阻**。
- **Advantages of connecting lamps in parallel**: each lamp receives the full supply p.d.; if one lamp fails, the others continue to work; lamps can be switched independently.
- **灯泡并联的优点**：每个灯泡都有完整电压；一个坏了其他仍工作；可独立开关。

#### 4.3.3 元件的作用与分压器（Action and Use of Circuit Components）

- For a constant current, the p.d. across a conductor increases as its resistance increases (`V = IR`).
- 对**恒定电流**，导体两端 p.d. 随电阻增大而增大（`V = IR`）。

### 4.4 用电安全（Electrical Safety）

- **Hazards**:
- **危险来源**：
  - damaged insulation;
  - 绝缘损坏（damaged insulation）；
  - overheating cables;
  - 电缆过热（overheating cables）；
  - damp conditions;
  - 潮湿环境（damp conditions）；
  - excess current from overloading plugs, extension leads, single and multiple sockets on a mains supply.
  - 插头、延长线、单/多插座**过载**导致过大电流。
  - Why they are dangerous: damaged insulation exposes the live conductor; overheating melts the insulation and may start a fire; damp conditions lower the resistance of the body, so at the same voltage a larger current flows through it and the shock is more dangerous.
  - 危险成因：绝缘损坏使火线裸露；电缆过热使绝缘熔化甚至起火；**潮湿使人体电阻降低**，同样电压下通过人体的电流更大，触电更危险。
- **Mains circuit**:

**How to write each hazard on the exam paper** — every answer is **cause → consequence**, one or two sentences:

**考卷上怎么写这四条** —— 每条都是「条件 → 后果」，一到两句：

- **Damaged insulation:** the **live wire is exposed**, so a person touching it receives an **electric shock**; two exposed wires may touch and cause a **short circuit** or a **fire**.
- **绝缘损坏：** 火线裸露，人一碰就会**触电**；两根裸线相碰则造成**短路**或**起火**。
- **Overheating cables:** the **insulation melts**, so the wires can touch (**short circuit**) or the cable **catches fire**.
- **电缆过热：** 绝缘层熔化，导线相碰造成**短路**，或电缆**起火**。
- **Damp conditions:** water **lowers the resistance of the body**, so at the same voltage a **larger current** flows through the person and the **shock is more dangerous**.
- **潮湿环境：** 水使**人体电阻下降**，同样电压下通过人体的**电流更大**，触电更危险。
- **Overloading** (extra plugs, extension leads, sockets): too many appliances draw an **excess current**, so the **cable overheats**, the insulation melts and may **start a fire**.
- **过载**（多插头、延长线、多插座）：电器太多导致**电流过大**，电缆过热、绝缘熔化，可能**起火**。
- Marking: “it is dangerous” scores **nothing** — the mark is for the **consequence** (shock / short circuit / fire).
- 判分：只写 “it is dangerous” **不给分** —— 分数给的是**后果**（触电 / 短路 / 起火）。

- **市电三线**：
  - **live (line)** wire: at a high potential;
  - **live 火线（line）**：高电势；
  - **neutral** wire: near earth potential;
  - **neutral 中性线**：接近地电势；
  - **earth** wire: safety connection.
  - **earth 地线**：安全保护。
- A **switch must be connected to the live wire** so that the appliance is isolated when switched off.
- **开关必须接在火线**上，断开开关时用电器才不带电。
- If the switch were placed in the neutral wire, the lamp would still be connected to the live wire when switched off, so a person changing the bulb could be electrocuted.
- 若开关接在**中性线**上，关断后灯具仍与**火线**相连，人换灯泡时就会触电。
- **Fuse**: melts when the current is too large; its rating should be **slightly greater** than the normal operating current.
- **保险丝（fuse）**：电流过大时熔断；额定电流应**略大于**正常工作电流。
- **Mechanism**: a current larger than the rating heats the fuse wire until it melts, breaking the circuit before the cables overheat.
- 熔断机理：电流超过额定值 → 熔丝发热 → 熔丝熔断，在电缆过热之前切断电路。
- The fuse, like the switch, must be fitted in the **live** wire; in the neutral wire the appliance would still be connected to the live wire after the fuse had blown.
- **保险丝同样必须接在火线上**，理由与开关相同：若接在中性线上，熔断后用电器仍与火线相连。
- **Trip switch**: switches off the circuit when there is excess current or a fault; it can be reset.
- **跳闸开关（trip switch）**：过流/漏电时切断电路，可复位。
- **Mechanism**: the excess current operates an electromagnet (or heats a bimetallic strip), which releases a spring-loaded latch, so the contacts open in a fraction of a second.
- 跳闸机理：过大电流使电磁铁动作（或使双金属片受热弯曲），释放弹簧锁扣，触点在极短时间内断开。
- **Casing safety**:
- **外壳安全**：
  - **Fault path:** the insulation fails → the live wire touches the metal casing → the casing is at a high potential → a person touching it drives a current through the body to earth (electric shock).
  - **故障回路：**绝缘失效 → 火线碰到金属外壳 → 外壳带电（高电势）→ 人一接触，电流就经人体流入大地 → 触电。
  - **So a metal casing must be earthed:** earthing holds the casing at earth potential and lets a large current flow through the earth wire to blow the fuse or trip the switch, so the supply is cut off.
  - **所以金属外壳必须接地：**接地把外壳钳在地电势；故障时大电流经地线流走，使保险丝熔断或跳闸开关断开，从而切断电源。
  - **Or the appliance is double-insulated:** an insulating casing means a single fault cannot make the casing live, so no earth wire is needed.
  - **或采用双重绝缘：**外壳为绝缘材料，单次故障不会使外壳带电，因此不需要地线。
- A fuse without an earth wire still protects the circuit and cabling of a double-insulated appliance.
- 双重绝缘电器即使**没有地线**，保险丝仍能保护电路和电缆。

### 4.1 简单磁现象（Simple Phenomena of Magnetism）

- Magnetic poles: **north (N)** and **south (S)**; **like poles repel, unlike poles attract**.
- 磁极：**N 极（north pole）** 与 **S 极（south pole）**；**同名磁极相斥，异名磁极相吸**（repulsion / attraction）。
- Magnets attract **magnetic materials** (iron, steel, nickel, cobalt); they do not attract non-magnetic materials such as copper, aluminium, plastic, glass and wood.
- 磁铁能吸引**磁性材料**（magnetic materials）：铁、钢、镍、钴；不能吸引**非磁性材料**：铜、铝、塑料、玻璃、木材。
- **Induced magnetism**: a magnetic material placed near a magnet becomes magnetised; the end nearest the magnet acquires the **opposite polarity**.
- **诱导磁性（induced magnetism）**：磁性材料靠近磁铁后被磁化；靠近磁极的一端出现**相反磁极**，远离的一端出现同名磁极。
- **Temporary vs permanent magnets**:
- **暂时磁铁 vs 永久磁铁**：
  - **Soft iron**: easily magnetised and easily demagnetised → used for **electromagnet cores**.
  - **软铁（soft iron）**：易磁化、易退磁 → 用作**电磁铁芯**（暂时磁铁）。
  - **Steel**: harder to magnetise but retains magnetism → used for **permanent magnets**.
  - **钢（steel）**：较难磁化、能保持磁性 → 用作**永久磁铁**。
- **Magnetic field**: a region in which a magnetic pole experiences a force.
- **磁场**：磁极受到磁力的区域。
- **Direction of a magnetic field** at a point: the direction of the force on the **N pole** placed at that point.
- **磁场方向**：放在该点的小磁针 **N 极受力方向**。
- **Field lines around a bar magnet**: outside the magnet they go from **N to S**; inside they go from S to N; field lines **never cross**.
- **条形磁铁的磁感线**：外部从 **N 极到 S 极**，内部从 S 极到 N 极；磁感线**不相交**。
- **Plotting**: iron filings show the pattern; a **plotting compass** shows the direction.
- 用**铁屑**显示磁感线形状，用**小磁针（plotting compass）** 确定方向。
- **Uses**:
- **用途**：
  - Permanent magnets: compasses, permanent magnets in loudspeakers, door catches, fridge magnets.
  - 永久磁铁：指南针、扬声器中的永磁体、门吸、冰箱贴；
  - Electromagnets: cranes, relays, motors, generators, loudspeaker coils.
  - 电磁铁：起重机、继电器、电动机、发电机、扬声器线圈。

### 4.5 电磁效应（Electromagnetic Effects）

本节按因果顺序排列：电流产生磁场（4.5.3）；磁场中的电流受到力（4.5.4）；这个力使电动机转动（4.5.5）。然后把箭头反过来：变化的磁场产生感应 e.m.f.（4.5.1），这是变压器（4.5.6）的工作原理。

> 说明：**4.5.2 交流发电机（The a.c. Generator）** 属于 Supplement，本 Core 版已省略。

#### 4.5.3 电流的磁效应（Magnetic Effect of a Current）

- **Straight wire**: the field lines are **concentric circles**; direction given by the **right-hand grip rule** (thumb = current, fingers = field).
- **直导线**：周围磁感线是**同心圆**；方向用**右手螺旋定则**（拇指指电流，四指指磁场）。
- **Solenoid**: the field outside is like that of a bar magnet; inside it is strong and fairly uniform; polarity found with the right-hand grip rule (fingers = current, thumb = N pole).
- **螺线管（solenoid）**：外部像条形磁铁；内部磁场较强且较均匀；极性用右手握法（四指沿电流，拇指指 N 极）。
- Experiments: iron filings and plotting compasses to show the pattern and direction.
- 实验：用铁屑/小磁针显示直导线和螺线管的磁场图样与方向。
- **Uses**: **relays** and **loudspeakers**.
- 应用：**继电器（relay）** 和 **扬声器（loudspeaker）**。
  - Relay: an electromagnet attracts an armature to make or break another circuit.
  - 继电器：电磁铁吸引衔铁，接通/断开另一电路；
    - **What a relay is for:** a relay is an **electromagnetic switch** — a small current in one circuit switches a large current in a **different** circuit, and the two circuits are **not joined by any wire**. Use it when the part that *decides* cannot carry the load: a 5 V sensor or a dashboard button cannot carry the ~100 A of a car starter motor, and a thermostat should not sit at 230 V.
    - **继电器的用途：** 继电器是一种**电磁开关**——一个电路里的小电流，去开关**另一个**电路里的大电流，两个电路之间**没有任何导线相连**。当“做决定的部分”背不动负载时就用它：5 V 的传感器或仪表盘按钮背不动汽车启动电机那上百安培的电流；温控器也不该整天带着 230 V 的市电。
    - **How it is used — two separate circuits:**
    - **怎么用——两个彼此独立的电路：**
      - **Step 1 · control circuit:** a small current is switched on through the **coil**.
      - **第 1 步 · 控制电路：** 让一个小电流通过**线圈**。
      - **Step 2 · magnetise:** the **soft-iron core** becomes an **electromagnet**.
      - **第 2 步 · 磁化：** **软铁芯**变成**电磁铁**。
      - **Step 3 · attract:** it pulls the **armature** — a hinged iron bar that carries the contacts.
      - **第 3 步 · 吸引：** 吸动**衔铁（armature）**——一根可以转动的铁片，上面装着触点（contacts）。
      - **Step 4 · switch the load:** as the armature moves, the **contacts close** (or open) → the **load circuit** is switched on (or off).
      - **第 4 步 · 开关负载：** 衔铁一动，**触点闭合**（或断开）→ **负载电路**接通（或断开）。
      - **Step 5 · release:** switch off the small current → the core loses its magnetism → a **spring** pulls the armature back → the contacts open again.
      - **第 5 步 · 复位：** 断开小电流 → 铁芯失去磁性 → **弹簧**把衔铁拉回 → 触点重新断开。
    - **Why not an ordinary switch:** **isolation** (the switch/sensor side stays at a safe low voltage), **current gain** (a few mA in the coil controls many A in the load), **automatic control** (a sensor, thermostat or timer does the switching), and **one signal can switch several contacts** at once.
    - **为什么不用普通开关：** **隔离**（开关/传感器一侧始终是安全低压）、**电流放大**（线圈里几毫安控制负载里几安培）、**自动控制**（传感器、温控器、定时器就能完成开关），以及**一个信号可同时切换几组触点**。
    - **Examples of application** (4.5.3 asks for these): car starter motor and headlights; a room thermostat switching the boiler and pump; washing-machine, oven and immersion-heater elements; industrial motor control panels; burglar- and car-alarm sirens; electric door locks.
    - **应用实例**（4.5.3 明确要求给出应用例子）：汽车启动电机与前灯；房间温控器控制锅炉与循环泵；洗衣机、烤箱、热水器的加热元件；工业电机控制柜；防盗报警器与汽车报警器的警笛；电子门锁。
    - Contacts that are open when the coil is off are **normally open**, so if the control circuit fails the load stays off. *(understanding only)*
    - 线圈断电时处于断开状态的触点叫**常开触点（normally open）**，所以控制电路一坏，负载默认是关的。*（仅帮助理解）*
  - Loudspeaker: the current-carrying coil experiences a force in the permanent magnet's field, making the cone vibrate.
  - 扬声器：通电线圈在永磁体磁场中受力，带动纸盆振动发声。

#### 4.5.4 磁场对通电导体的力（Force on a Current-Carrying Conductor）

- A current-carrying conductor in a magnetic field experiences a **force** (motor effect).
- 通电导体在磁场中会受到**力**（motor effect）。
- Experiment: a wire between magnet poles moves when current flows; reversing either the current or the field reverses the force.
- 实验：导体夹在两磁极之间，通电后运动；**改变电流方向**或**改变磁场方向**，受力方向反向。

#### 4.5.5 直流电动机（The d.c. Motor）

- A current-carrying coil in a magnetic field may experience a **turning effect**.
- 通电线圈在磁场中可能受到**转动力矩**。
- The current in the two sides of the coil flows in **opposite directions**, so the forces on those two sides act in **opposite directions**; the pair of forces forms a **couple** that turns the coil.
- 线圈两侧的**电流方向相反** → 两侧**受力方向相反** → 两个力形成**力偶**，使线圈转动。
- The turning effect is increased by: **more turns on the coil, a larger current, a stronger magnetic field**.
- 增强转动效果：**增加线圈匝数、增大电流、增强磁场**。

![线圈两侧受力大小相等、方向相反，形成力偶使线圈转动（图中未画换向器）](images/topic4_motor_couple.png)

#### 4.5.1 电磁感应（Electromagnetic Induction）

- An e.m.f. is induced in a conductor when it **moves across a magnetic field** (cuts field lines) or when the **magnetic field linking it changes**.
- **导体切割磁感线**，或**穿过导体的磁场发生变化**时，导体中会产生**感应 e.m.f.**。
- Experiment: moving a magnet into or out of a coil causes a galvanometer to deflect.
- 实验：磁铁插入/拔出线圈，电流计偏转。
- **Factors affecting the magnitude of the induced e.m.f.**: speed of movement, strength of the magnetic field, number of turns on the coil.
- **影响感应 e.m.f. 大小的因素**：运动速度、磁场强弱、线圈匝数。

#### 4.5.6 变压器（The Transformer）

- Construction: **soft-iron core** + primary coil + secondary coil.
- 构造：**软铁芯（soft-iron core）** + 原线圈（primary）+ 副线圈（secondary）。
- Terms: **step-up** (`N_s > N_p`) and **step-down** (`N_s < N_p`).
- 术语：**升压 step-up**（`N_s > N_p`）、**降压 step-down**（`N_s < N_p`）。
- `V_p / V_s = N_p / N_s`.
- 电压比：`V_p / V_s = N_p / N_s`。
- Used in **high-voltage transmission** of electricity.
- 用途：**高压输电**。
- **Advantage of high-voltage transmission**: for the same power, a higher voltage means a smaller current, so less energy is wasted as heat in the cables.
- **高压输电的优点**：在输送功率一定时，电压越高电流越小，电缆发热损耗越小。
- **Two different powers — do not mix them up.** Only two things need names: the **cable** that carries the current, and the **device** that uses the energy.
- **两个不同的“功率”，别混。** 只需记住两个东西：传输电流的**电缆 cable**、使用电能的**设备 device**。
  - `V_line × I` is the power **reaching the device**; the line voltage is **not** the p.d. across the cable.
  - `V_线 × I` 是**送到设备**的功率；线电压**不是**电缆两端的 p.d.。
  - The power **wasted as heat in the cable** depends on the **current** and on the **cable's own resistance**, so a smaller current (higher transmission voltage, same power) wastes far less energy.
  - **电缆发热浪费**的功率取决于**电流**和**电缆自身的电阻**——所以同功率下升高电压、减小电流，浪费的能量少得多。
  - The cable's resistance is **not** the device's resistance; the two must never be put into one equation.
  - 电缆的电阻**不是**设备的电阻，两者不能塞进同一个式子。

---

## Part 3: 必背公式（Equations and Constants）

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

| 名称 | 公式 | 单位 |
|---|---|---|
| 电阻定义 (移项即 `V = IR`（仅对**恒温**金属导体成立）) | `R = V / I` | Ω、V、A |
| 电功率 | `P = I V` | W、A、V |
| 电能 | `E = I V t` | J、A、V、s |
| 由功率算电能 | `E = P t` | J、W、s |
| 电阻功率 —— **Supplement，Core 卷不考** | `P = I² R` | W、A、Ω |
| 电阻功率（电压形式）—— **Supplement，Core 卷不考** | `P = V² / R` | W、V、Ω |
| 千瓦时 | `1 kWh = 3.6 × 10⁶ J` | kWh、J |
| 串联电阻 | `R = R₁ + R₂ + …` | Ω |
| 变压器电压比 | `V_p / V_s = N_p / N_s` | V、匝 |

> ⚠️ **符号提醒：** `E` 可能表示 e.m.f. 或电能；答题时在符号旁写清物理量名称。

### 3.1 公式怎么选（先看题目给了什么）

| 题目给你…… | 先想这个公式 | 注意 |
|---|---|---|
| 电压 V 和电流 I | `R = V/I` | 只对题目给出的那个元件 |
| 电压 V、电流 I、时间 t | `E = I V t` | 也可以先算 `P = IV` 再乘 t |
| 功率 P 和时间 t | `E = P t` | kWh 用 kW 和 h；J 用 W 和 s |
| 电流 I 和电阻 R | `P = I²R` —— **Supplement** | 仅电缆发热题用，Core 不考 |
| 电压 V 和电阻 R | `P = V²/R` —— **Supplement** | Core 卷不需要 |
| 串联电路 | `I` 相同；`V` 相加；`R` 相加 | 先求总电阻通常最方便 |
| 变压器 | `Vp/Vs = Np/Ns` | 只适用于交流 |
> ⚠️ **有意保留**：“串联电压相加”“并联各支路电压相同”正式归属 **Supplement 4.3.2 8(b)(c)**，但串并联推理离不开它们（例如并联灯各自得到全部电源电压，这正是 Core 4.3.2 第 7 条“并联优点”的标准答案）。要会用，但别当成 Core 条目引用。

> 🇬🇧 **Quick formula chooser (Core only):** given `V` and `I` → `R = V/I`; given `V`, `I` and `t` → `E = IVt`; given `P` and `t` → `E = Pt`; series → same `I`, add `V` and `R`; parallel → same `V`, add `I`; transformer → `Vp/Vs = Np/Ns`.
>
> ⚠️ `Q = It`、`W = QV`、`P = I²R`、`P = V²/R`、并联 `1/R = 1/R₁ + 1/R₂` 属 **Supplement**，本 Core 版不涉及（原版这行把它们也列了进来，已删）。

> ⚠️ **`P = V²/R` 里的 `V` 到底是哪一个？** `V` 必须是**该电阻两端**的电压，而不是电源电压——除非两者恰好相等。
> - **串联：** 电源电压被**分掉**了，用电源电压会算大。例：12 V 电源接两个 6 Ω 串联 → 总电阻 12 Ω → `I = 1 A`；每个电阻两端只有 6 V，所以 `P = 6²/6 = 6 W`。若误用 12 V，得 `12²/6 = 24 W`——**大了 4 倍**。
> - **并联：** 每条支路**确实**承受全部电源电压，所以在这个支路上 `V` = 电源电压是对的。
> - **更稳的做法：** 如果知道通过该电阻的电流，改用 `P = I²R`——串联支路里电流处处相同，不存在“取哪个电压”的歧义。
> *（就考纲而言：`P = I²R` 只在 **4.5.6 Supplement 8** 出现；`P = V²/R` 全文没有出现。4.2.5 的 Supplement 栏是空的，所以这两条都不在 Core 卷，也不属 4.2.5 的考点。）*

### 3.2 单位换算速查

| 换算 | 关系 |
|---|---|
| 时间 | `1 min = 60 s`；`1 h = 3600 s` |
| 功率 | `1 kW = 1000 W` |
| 电能 | `1 kWh = 3.6 × 10⁶ J` |
| 电流 | `1 mA = 1 × 10⁻³ A` |
| 电荷 | `1 μC = 1 × 10⁻⁶ C` |
| 电压 | `1 mV = 1 × 10⁻³ V` |

> 🇬🇧 **Unit conversions:** `1 min = 60 s`, `1 h = 3600 s`, `1 kW = 1000 W`, `1 kWh = 3.6 × 10⁶ J`, `1 mA = 10⁻³ A`, `1 μC = 10⁻⁶ C`.

> ⚠️ IGCSE 计算题最常见的丢分原因不是不会公式，而是：**min 没换成 s、kW 没换成 W、答案没写单位**。

---

## Part 4: 高频易错点速查（Common Traps）

- Only **electrons** are transferred during friction; protons stay in the nucleus.
- 摩擦起电只有**电子**转移，质子留在原子核里。
- Ammeter in **series**; voltmeter in **parallel**.
- 电流表**串联**；电压表**并联**。
- e.m.f. and p.d. are both work per unit charge, but e.m.f. is the energy **given** to the charge by the source and p.d. is the energy **transferred from** the charge in a component.
- e.m.f. 与 p.d. 都是“每单位电荷的功”，但 e.m.f. 是电源**给**电荷的能量，p.d. 是电荷在元件上**交出**的能量。
- In series the **current** is the same at every point; the **p.d. is shared** in proportion to resistance.
- 串联电路**电流处处相同**，**电压按电阻分配**。
- The combined resistance of two resistors in parallel is **less than either resistor** — more paths, smaller total resistance.
- 两个电阻并联，总电阻**小于任一支路**——通路更多，总电阻更小。
- Thermistor (**NTC**): temperature ↑ → resistance ↓.
- 热敏电阻（**NTC**）：温度升 → 电阻降。
- LDR: light intensity ↑ → resistance ↓.
- LDR：光强升 → 电阻降。
- The **fuse and the switch** must be on the **live** wire, never the neutral.
- **保险丝和开关**必须接在**火线**上，不能接中性线。
- The **earth** wire is a safety wire: it carries current only when there is a fault.
- **地线**是保护线：只有故障时才有电流。
- A transformer works only with **alternating** current, because it needs a changing magnetic flux.
- 变压器只对**交流电**工作，因为它需要变化的磁通量。
- An e.m.f. is induced only when the conductor **cuts field lines** or the **flux through the circuit changes** — a steady field induces nothing.
- 只有导体**切割磁感线**或**回路磁通量发生变化**时才产生感应电动势——稳恒磁场不产生。

---

## Part 5: 关键词词汇表（Keyword Glossary）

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

| 关键词 | 定义 |
|---|---|
| **Magnetic pole**（磁极） | 磁铁上磁性最强的区域（N 极/S 极） |
| **Induced magnetism**（诱导磁性） | 磁性材料靠近磁铁后被磁化 |
| **Temporary magnet**（暂时磁铁） | 软铁制成，易磁化易退磁 |
| **Permanent magnet**（永久磁铁） | 钢制成，能长期保持磁性 |
| **Magnetic field**（磁场） | 磁极受到磁力的区域 |
| **Magnetic field line**（磁感线） | 表示磁场方向与强弱的假想线 |
| **Electric charge**（电荷） | 正电荷或负电荷 |
| **Electric current**（电流） | 每秒通过某点的电荷量 |
| **e.m.f.**（电动势） | 电源对单位电荷沿完整回路所做的功 |
| **p.d.**（电势差） | 单位电荷通过元件时所做的功 |
| **Resistance**（电阻） | `R = V/I`，单位 Ω |
| **Series circuit**（串联） | 只有一条路径，电流处处相同 |
| **Parallel circuit**（并联） | 多条支路，各支路电压相同 |
| **Thermistor**（热敏电阻） | NTC：温度升，电阻降（**NTC** = **negative temperature coefficient**，负温度系数；温度升高 → 载流子增多 → 电阻下降） |
| **LDR**（光敏电阻） | 光照增强，电阻减小 |
| **Relay**（继电器） | 用电磁铁控制的开关 |
| **Live / neutral / earth**（火线/中性线/地线） | 市电三根线，地线用于保护 |
| **Fuse**（保险丝） | 电流过大时熔断的保护元件 |
| **Double insulation**（双重绝缘） | 外壳绝缘，不需要接地 |
| **Electromagnetic induction**（电磁感应） | 导体切割磁感线或磁通变化产生 e.m.f. |
| **Transformer**（变压器） | 改变交流电压，`V_p/V_s = N_p/N_s` |

---

## Part 6: 考前自检（Final Self-check）

| # | Can you…（英文自测句） | 中文 |
|---|---|---|
| 1 | explain pole forces, induced magnetism, and the difference between soft iron and steel? | 磁极间作用、诱导磁性、软铁/钢的区别能说清？ |
| 2 | state the direction of field lines and how to plot them? | 磁感线方向、如何用小磁针/铁屑描绘？ |
| 3 | explain charging by friction (electron transfer) and the electron model of conductors/insulators? | 摩擦起电的电子转移、导体/绝缘体的电子模型？ |
| 4 | Do you know the correct meter connections (ammeter in series, voltmeter in parallel)? | 电流表串联、电压表并联的接法？ |
| 5 | Can you define e.m.f. and p.d.? | e.m.f. 与 p.d. 的定义？ |
| 6 | Can you use `R = V/I` and describe the resistance experiment? | `R = V/I` 与测电阻实验？ |
| 7 | Do you know the series and parallel current and p.d. rules? | 串联/并联的电流、电压规律？ |
| 8 | explain live/neutral/earth, switch/fuse positions, double insulation and earthing? | 市电三线、开关/保险丝位置、双重绝缘与接地？ |
| 9 | Can you explain electromagnetic induction and when an e.m.f. is induced? | 电磁感应的条件？什么时候会产生感应电动势？ |
| 10 | Do you know the turning effect on a current-carrying coil, the d.c. motor, and the transformer voltage ratio? | 通电线圈的转动效果、直流电动机、变压器电压比？ |
