# IGCSE Physics 0625 – Topic 4: Electricity and Magnetism（电与磁）
> 双语对照：每个考点、例题和答题模板都给出 **English / 中文对照**；`IG(E)_TOPIC4_completely_en.md` 与中文版同步更新。
> 📘 **学习顺序版（Learning-order edition）：** 本文件 **Part 2 各小节的内容** 与 `IG(E)_TOPIC4_cn.md` 相同，只是顺序不同。相对考纲顺序版的**主要**改动见下：
>
> ① Part 2 按学习顺序重排（小节编号仍是考纲编号）；② Part 2 增一句导语；③ 4.5 增两句导语（因果顺序 + “工作原理”）；④ Part 1 增「学习序 / 硬前置」两列；⑤ Part 1 的 Memory hook 删除，其内容改由 0.1 承接；⑥ 0.2 路径图按学习顺序重画，并新增跨线说明；⑦ 目录中 Part 2 一行改为学习顺序；⑧ 0.1 末句增“阅读顺序见 0.2”；⑨ Part 2.6 增“例题按考纲编号排列”声明。
>
> 两个版本由同一次提交（`e7f1bbf`）产出。该提交同时修正了考纲顺序版本身（`end effects`、`brushes`、例题编号、电费 `¥0.50` 等），所以考纲顺序版并非“未改”。
- 这份笔记由 LG-leo 整理和维护。如果你觉得这份笔记对你有帮助，欢迎在 GitHub 上关注我或给我一个 ⭐，这能帮助我持续产出更多免费的学习资源。
- 我的其他课程笔记：https://github.com/LG-leo?tab=repositories
- This note is maintained by LG-leo. If you find it helpful, feel free to follow me or leave a ⭐ on GitHub. It helps me keep producing more free study resources. Check out my other notes: https://github.com/LG-leo?tab=repositories
- 🇨🇳 国内镜像（GitCode）：https://gitcode.com/oiiioiiiooiiioio/IGCSE_physics_note

> ⚠️ **A note on AI chat tools for this chapter.** **Do not use GPT to study this chapter.** In testing (Dec 2026) GPT was the only assistant that gave *confident but wrong* explanations here: it silently fixes a quantity you never fixed (for example, treating the power wasted in the cable as a constant and then “deducing” that the cable resistance must increase), and it covers the missing premise with hedging. Claude, DeepSeek, Qwen, GLM and MiniMax did **not** do this in the same tests. If you ask GPT anyway, make it state **which quantity is fixed and which quantity changes** before it answers, and check every formula against this note or the syllabus — **a formula that cannot be derived from a syllabus statement or from two known equations does not exist.**

> ⚠️ **关于用 AI 聊天工具学这一章。** **不要用 GPT 学本章。** 实测（2026 年 12 月）中，GPT 是唯一在本章给出“自信但错误”解释的助手：它会**替你固定一个你并没有固定的量**（例如把电缆损耗当成常量，再“推出”电缆电阻必须增大），然后用限定语把缺失的前提盖住。同样的测试中，Claude、DeepSeek、Qwen、GLM、MiniMax **没有**出现这个问题。如果一定要问 GPT，先要求它写出**哪个量固定、哪个量变化**再作答，并把它给的每个公式对照本笔记或考纲核对——**凡不能由考纲条目或两个已知公式推出的公式，都视为不存在。**


> 🎯 **这是一份 IGCSE 0625 专用笔记。** 重点始终是：**CAIE IGCSE Physics 0625 考什么、怎么答、怎么拿分**。
>
> - 🚫 **标为“拓展 / 不考 / 附录 A”的内容**：帮助理解，**不要求考试作答**；第一遍可以直接跳过。
> - 🧪 文中的“IGCSE 例题”是**按 0625 风格自编**的；mark scheme 用 IGCSE 常见的 **M1 / A1 / B1** 方式标分，不是官方原题答案。

## 重要说明（Important Notes）

This document follows the **CAIE 0625 Syllabus for 2026, 2027 and 2028** (Version 2) point by point, and adds exam keywords and common traps based on Paper 2 and Paper 4 questions.

本文档依据 **CAIE 0625 Syllabus for 2026, 2027 and 2028**（Version 2）逐条整理，并参考 Paper 2 / Paper 4 常见考法补充答题关键词与易错点。

Points to note compared with older resources:

与一些旧资料相比，本考纲需要注意：

- **Digital electronics / logic gates are not in the syllabus** (NOT, AND, OR, etc. have been removed).
- **不考数字电子学 / 逻辑门**（NOT、AND、OR 等已不在 0625 中）。
- Current structure: **4.4 is Electrical safety** and **4.5 is Electromagnetic effects**; older numbering such as "4.4 Digital electronics, 4.5 Dangers, 4.6 EM effects" is out of date.
- 现行结构：**4.4 是 Electrical safety（用电安全）**，**4.5 是 Electromagnetic effects（电磁效应）**；旧资料的“4.4 Digital electronics、4.5 Dangers、4.6 EM effects”编号已经过时。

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

## 目录（Contents）

- Part 0 先读这一页：学习路线、答题入门、边界
- Part 1 考纲结构（4.1–4.5.6）
- Part 2 考点整理（学习顺序：4.2 → 4.3 → 4.4 → 4.1 → 4.5.3 → 4.5.4 → 4.5.5 → 4.5.1 → 4.5.2 → 4.5.6）
- Part 2.5 直观理解
- Part 2.6 例题 + Mark Scheme（16 题）
- Part 2.7 知识连接
- Part 3 必背公式
- Part 4 高频易错点
- Part 5 Paper 4 答题模板
- Part 6 关键词词汇表
- Part 7 考前自检
- 附录 A 底层原理（4.2.1–4.2.5，不考）

---

## Part 0: 先读这一页（IGCSE 学习路线）

### 0.1 用一句话看懂 Topic 4

**电与磁其实是“同一家人”**：电荷会受力，运动的电荷形成电流；电流会产生磁场；变化的磁场又能产生电。Topic 4 就是把这条链条拆成五段来考（下面按考纲顺序列出；阅读顺序见 0.2）：

1. **磁（4.1）**：磁铁、磁场、磁化。
2. **电学量（4.2）**：电荷 Q → 电流 I → 电压 V → 电阻 R → 功率 P / 电能 E。
3. **电路（4.3）**：把元件串起来，研究串联、并联和分压。
4. **安全（4.4）**：保险丝、地线、开关为什么能保护人。
5. **电磁效应（4.5）**：电生磁、磁生电、电动机、发电机、变压器。

### 0.2 学习路径图（按理解顺序，不按考纲顺序）

> 竖线只表示**阅读顺序**，不表示因果。真正的前置关系看 Part 1 的表。

```text
① 4.2 电学量     Q → I → V → R → P
   │
   ▼
② 4.3 电路       串联 / 并联 / 分压器
   │
   ▼
③ 4.4 安全       熔丝、地线、双绝缘
   │
   ▼
④ 4.1 磁学       极、场线、软铁 vs 钢
   │
   ▼
⑤ 4.5.3 电生磁   右手螺旋定则
   │
   ▼
⑥ 4.5.4 磁场力   左手定则
   │
   ▼
⑦ 4.5.5 电动机   换向器
   │
   ▼
⑧ 4.5.1 感应     右手定则
   │
   ├──> ⑨ 4.5.2 发电机
   └──> ⑩ 4.5.6 变压器 ──> 高压输电
```

**跨线（不画进图，避免打结）：**
- 4.1 软铁 → 4.5.6 铁芯
- 4.2.5 `P = IV` → 4.5.6 高压输电
- 4.2.2 电流（运动的电荷）→ 4.5.4 带电粒子束（磁场只对运动的电荷施力）

**按学习顺序分四段：** ①②③ 电学基础 → ④ 磁学 → ⑤⑥⑦ 电生磁 → 力 → 电动机 → ⑧⑨⑩ 磁生电 → 发电机 / 变压器。（0.1 的“五段”是按考纲编号 4.1–4.5 分的，两套分组不冲突。）

**记住三条主线：**

| 主线 | 从什么到什么 | IGCSE 常见考法 |
|---|---|---|
| **电的“量”** | Q → I → V → R → P → E | 公式计算、单位、图像、实验 |
| **电的“路”** | 串联 / 并联 / 分压器 | 求电流、电压、电阻；解释灯泡亮度 |
| **电与磁的“互变”** | 电流 → 磁场；磁场变化 → 感应电流 | 右手/左手定则、发电机、电动机、变压器 |

### 0.3 三个生活类比（只帮助理解，不背）

| Analogy 类比 | Quantity 物理量 | 中文 | English |
|---|---|---|---|
| 水流 | 电流 I | 每秒流过多少水 = 每秒流过多少电荷 | water per second = charge per second |
| 水压 / 水泵 | 电压 V / e.m.f. | 水泵给每库仑电荷“能量”；元件把能量用掉 | the pump gives energy per coulomb; components take it away |
| 水管粗细、长度 | 电阻 R | 管越细、越长，越难流 | a narrower, longer pipe is harder to flow through |

> ⚠️ 类比只用于建立直觉。考试要写物理术语，例如“current is the rate of flow of charge”，不要写“电流像水”。

### 0.4 IGCSE 答题与 Mark scheme 入门（很重要）

**先看懂题目在问什么：**

| Command word | 题目要什么 | English meaning | 答题长度 |
|---|---|---|---|
| **State / Give** | 直接写出事实 | give a fact directly | 一个词或一句话 |
| **Define** | 下定义 | give a complete definition with the key physics | 一句完整定义 |
| **Describe** | 描述“发生了什么” | say what happens, in order | 按顺序写现象 |
| **Explain** | 解释“为什么” | say why it happens, using physics | 必须用 because → so → therefore |
| **Calculate** | 算出数值 | produce a numerical answer | 公式 → 代入 → 答案 → 单位 |
| **Determine** | 从图/表/实验找答案 | obtain a value from data | 读数或计算，写出依据 |
| **Suggest** | 把知识用到新情境 | apply physics to a new situation | 合理、物理上说得通 |

**Mark scheme 常见符号：**

| Symbol | 中文 | English meaning | 你要做什么 |
|---|---|---|---|
| **M1** | 方法分 | method mark | 写对公式、代入正确、步骤合理 |
| **A1** | 答案分 | accuracy mark | 数值/单位/方向正确 |
| **B1** | 独立知识点分 | independent mark | 写出一个正确物理陈述 |
| **any two from** | 任写两点给分 | any two valid points | 多写不扣分，但不要互相矛盾 |
| **ecf** | 允许前一步错后一步带 | error carried forward | 前面算错，后面方法对仍可能得分 |
| **unit penalty** | 单位错误扣分 | missing/wrong unit penalty | 计算题最后一定写单位 |

**计算题固定四步：**

```text
① 写公式        ② 代入数值        ③ 算出结果        ④ 写单位
```

**解释题固定结构：**

```text
现象/原因（because…） → 物理机制（so…） → 结果（therefore…）
```

> 📌 IGCSE 评分看“得分点”，不是看字数。**一个清楚的关键词，比一大段模糊的话更有分。**

### 0.5 IGCSE 边界：这些不要花时间硬背

- 0625 **不要求**用库仑定律算力、不要求用 `E = V/d` 算电场、不要求内阻公式计算、不要求漂移速度公式、不要求 r.m.s. 计算。
- 0625 **只要求定性理解** Lenz’s law、电磁感应、变压器原理；不要背大学物理推导。
- 附录 A 的“底层原理”是**理解用**。考试时请回到每节的 **考纲**表述。
- 如果一道题看起来像 A Level，先问自己：**0625 的考纲是否真的要求这个公式？** 大多数时候，只要解释现象。

### 0.6 这份笔记怎么用（三遍法）

| Pass 阶段 | 只看什么 | Goal 目标 |
|---|---|---|
| **第 1 遍：懂 / Pass 1** | **🧠 一句话理解** + **🏠 生活例子** + **考点正文** | know what each section is about |
| **第 2 遍：练 / Pass 2** | **Part 2.6 例题 + Mark scheme** + **Part 5 答题模板** | turn knowledge into marks |
| **第 3 遍：串 / Pass 3** | **Part 2.7 知识连接** + **Part 4 易错点** + **Part 7 自检** | find gaps and build the whole picture |

**想快速定位：**

| 你现在想…… | 直接去 |
|---|---|
| 搞懂一个概念 | Part 2 对应小节的“一句话理解” |
| 看例子、对答案、学评分 | **Part 2.6** |
| 把前后知识连起来 | **Part 2.7** |
| 背公式 | Part 3 |
| 避开常见陷阱 | Part 4 |
| 练 Paper 4 写法 | Part 5 |
| 考前自测 | Part 7 |
| 深入原理（不考） | 附录 A（第一遍跳过） |

> ✅ **IGCSE 复习原则：** 先把基础全部拿下，再攻难题；先把定义和现象说清楚，再追求难题。不要被附录 A 的大学物理内容带偏。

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
| 4.5.2 | The a.c. generator | 交流发电机 | ⑨ | 4.5.1 |
| 4.5.3 | Magnetic effect of a current | 电流的磁效应 | ⑤ | 4.1, 4.2.2 |
| 4.5.4 | Force on a current-carrying conductor | 磁场对通电导体的力 | ⑥ | 4.5.3 |
| 4.5.5 | The d.c. motor | 直流电动机 | ⑦ | 4.5.4 |
| 4.5.6 | The transformer | 变压器 | ⑩ | 4.5.1, 4.2.5, 4.1 |

> **怎么看这张表：** 行序仍是**考纲顺序**，方便按编号查点；*学习序* 列才是 Part 2 的阅读顺序。学习序为 `—` 的是标题行，不是教学单元。同一编号的小节属于同一阶段；4.2 内部仍按 4.2.1 → 4.2.5 的顺序读。

---

## Part 2: 考点整理（Knowledge Points）

> **本部分按学习顺序排列，不按考纲顺序。** 小节编号仍是考纲编号，所以 `4.5.3` 会出现在 `4.5.1` 之前。要按考纲查点，看 Part 1 的表。

### 4.2 电学量（Electrical Quantities）

- 4.2 answers five questions about charge: **how much** (Q), **how fast it flows** (I), **how much energy each coulomb carries or gives up** (e.m.f. and p.d.), **how hard the flow is** (R), and **how fast energy is transferred** (P).
- 4.2 围绕电荷回答五个问题：**有多少电荷**（Q）、**流得多快**（I）、**每库仑携带或交出多少能量**（e.m.f. 与 p.d.）、**流动有多难**（R）、**能量转移多快**（P）。
- All the equations come from the definitions: `I = Q/t`, `V = W/Q`, `R = V/I`, `P = IV`, `E = IVt`.
- 所有公式都来自定义：`I = Q/t`、`V = W/Q`、`R = V/I`、`P = IV`、`E = IVt`。
- ⚠️ The **底层原理（Underlying principles）** blocks go beyond the syllabus and are for understanding only; in the exam, write the syllabus statements. Numbers marked "不要求记忆 / not required" will not be examined.
- ⚠️ 标有**底层原理（Underlying principles）**的段落超出考纲，仅供理解；考试写考纲表述即可。标注"不要求记忆"的数值不会考。

#### 4.2.1 电荷（Electric Charge）

> 🧠 **一句话理解：** 摩擦起电只转移**电子**；同种电荷相斥、异种相吸；电场方向 = **正电荷**受力方向。
> 🏠 **生活例子：** 冬天脱毛衣有火花、气球摩擦后贴墙、验电器检测电荷。
> 🔗 **知识连接：** 电荷运动起来就是 4.2.2 的电流；电流产生磁场（4.5.3）；变化的磁场又能感应电场（4.5.1）。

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
- **Conductor/insulator test**: connect a cell, a lamp and two leads with a gap; place the material across the gap. The lamp lights if the material is a conductor; it does not light if it is an insulator.
- **导体/绝缘体实验**：把电池、灯泡和两根带缺口的导线连成电路；把材料接在缺口两端。灯亮 → 导体；灯不亮 → 绝缘体。
- **Electroscope**: bring a charged object near or touch it to the cap. If touched, charge is **transferred** and spreads to the stem and leaf; if only brought near, the electroscope's charge is **redistributed** (cap: opposite charge to the object; stem and leaf: same charge as the object). Like charges on the leaf repel, so it diverges. More charge → larger angle. Charging by contact gives the same sign; charging by induction gives the opposite sign.
- **验电器**：带电体**接触**金属盘时，电荷传到金属杆和金箔；仅**靠近**时，验电器内电荷**重新分布**（盘带异种电荷，杆与金箔带同种电荷）；金箔同种电荷相斥而张开。电荷越多，张角越大。接触起电带同种电荷；感应起电带异种电荷。
- **Electron model / 电子模型**:
  - Conductors (copper, aluminium, graphite) have **free electrons** that can move;
  - 导体（铜、铝、石墨）：有**自由电子**，电荷容易移动；
  - Insulators (plastic, glass, dry wood) have electrons that are not free to move.
  - 绝缘体（塑料、玻璃、干木头）：电子被束缚，电荷不易移动。
- Charge is measured in **coulombs (C)**.
- 电荷单位：**库仑（coulomb, C）**。
- **Electric field**: a region in which an electric charge experiences a force.
- **电场（electric field）**：电荷受到力的区域。
- **Direction of an electric field**: the direction of the force on a **positive charge**.
- **电场方向**：**正电荷**在该点受力方向。
- **Field patterns / 电场图样**:
  - around a point charge: radial;
  - 点电荷周围：放射状；
  - around a charged conducting sphere: radial outside, like a point charge;
  - 带电导体球外部：类似点电荷的放射状；
  - between two oppositely charged parallel conducting plates: **uniform field**, from the positive plate to the negative plate.
  - 两块带异种电荷的平行金属板之间：**匀强电场**，方向从正极板指向负极板。
- The syllabus states that **end effects are not examined**.
- 考纲说明：**端部效应（end effects）不考**。
- Field lines are **imaginary** and **never cross**.
- 电场线是**假想线**，**永不相交**。

> 🚀 **第一遍请跳过这里。** IGCSE 只需要记住上面列出的考纲内容。想深入理解，见文末 **附录 A.1**。

**Common traps / 易错点**
- Friction transfers **electrons**, not protons; charge is separated, not created.
- 摩擦转移的是**电子**，不是质子；电荷被分开，不是被创造。
- Electric field direction is defined by the force on a **positive** charge (an electron feels the opposite force).
- 电场方向是**正电荷**受力方向（电子受力相反）。
- An uncharged light object is attracted by a charged object because of **polarisation**; attraction alone does not prove it has the opposite charge.
- 不带电轻小物体因**极化**被吸引；仅凭吸引不能判断它带异种电荷。

  - **Electric field strength `E` is a *vector* (1.1 S6) and is *not* calculated in 0625:** a field is a region where a charge experiences a force, and its direction is the direction of the force on a **positive** charge (4.2.1 item 9). The formula `E = F/Q` is **A-Level only** — it is not in the 0625 syllabus, so do not use it in an answer.
  - **电场强度 `E` 是矢量（1.1 S6），但 0625 不要求计算：** 电场是电荷受力的区域，其方向 = **正电荷**受力的方向（4.2.1 第 9 条）。计算公式 `E = F/Q` **只属 A-Level**，不在 0625 考纲内，答题不要用。

#### 4.2.2 电流（Electric Current）

> 🧠 **一句话理解：** 电流 = **每秒通过多少电荷**（`I = Q/t`）；规定电流方向从 + 到 −，金属中电子实际从 − 到 +；电流表必须**串联**。
> 🏠 **生活例子：** 水管里的水流；1 A 就是每秒有 1 C 电荷通过。
> 🔗 **知识连接：** 电流由 4.2.1 的电荷运动形成；电流越大，4.5.3 的磁场越强；4.4 的保险丝按电流大小选择。

- Electric current is the **rate of flow of charge**.
- 电流是**每秒通过某点的电荷量**。
- `I = Q / t`, unit ampere (A), 1 A = 1 C/s.
- `I = Q / t`，单位安培（A），1 A = 1 C/s。
- **Ammeter**: connected **in series**; analogue and digital ammeters have different ranges. Choose a range larger than the expected current, as close to it as possible; read an analogue meter to half a division.
- **电流表（ammeter）**：**串联**接入电路；模拟/数字电流表有不同量程。量程要大于待测电流并尽量接近；模拟表读数估读到半格。
- **Electrical conduction in metals**: a metal already contains **free electrons** moving at high speed **at random**, so by themselves they carry **no net current**. Apply a p.d. and the resulting **electric field** pushes every electron the same way, adding a small **drift** on top of the random motion; that drift *is* the current.
- **金属导电（electrical conduction）**：金属中本来就有**自由电子**，它们高速**无规则**运动、方向随机，所以本身**不产生净电流**。加上电压后，导线内建立的**电场**把每个电子往同一方向推，于是在热运动之上叠加一个很小的**漂移**——这个漂移**就是**电流。
  - Drift is very slow (≈ 0.1 mm/s), yet the lamp lights instantly: it is the **field** (and the energy it carries) that spreads at nearly the speed of light, not the electrons.
  - 漂移非常慢（≈ 0.1 mm/s），可是灯瞬间就亮：快的是**电场**（以及它携带的能量）以接近光速建立，不是电子。
- **Conventional current**: from the **positive** terminal of the supply, through the external circuit, to the **negative** terminal.
- **规定电流方向（conventional current）**：从电源**正极**经外电路到**负极**。
- **Free electrons** actually flow in the **opposite** direction (from negative to positive).
- **自由电子实际流向**：与规定电流方向**相反**（从负极到正极）。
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

- At a junction, the current entering equals the current leaving (conservation of charge).
- 节点处：流入的电流等于流出的电流（电荷守恒）。

> 🚀 **第一遍请跳过这里。** IGCSE 只需要记住上面列出的考纲内容。想深入理解，见文末 **附录 A.3**。

**Common traps / 易错点**
- Conventional current and electron flow are in opposite directions.
- 规定电流与电子流动方向相反（+ → −；− → +）。
- Electrons do **not** travel at the speed of light; the **field/energy** does.
- 电子**不**以光速运动；以近光速传播的是**电场/能量**。
- An ammeter must be in series; connecting it in parallel can short-circuit the supply.
- 电流表必须串联；并联可能造成短路。
- Current is the **rate of flow of charge**, not the amount of charge; it is not "used up".
- 电流是**每秒通过的电荷量**（不是电荷总量）；电流不会被"用完"。

#### 4.2.3 电动势与电势差（Electromotive Force and Potential Difference）

> 🧠 **一句话理解：** 电压 = **每库仑电荷转移多少能量**；电源“给”的叫 **e.m.f.**，元件“用掉”的叫 **p.d.**；电压表必须**并联**。
> 🏠 **生活例子：** 电池像水泵，给电荷能量；灯泡像水轮机，把能量转成光和热。
> 🔗 **知识连接：** 4.2.4 的 `V = IR`、4.2.5 的 `P = IV`、4.3.2 的串联分压、4.5.6 的变压器电压比都要用到电压。
>
> 📌 **术语：** p.d. 中文常称“电压”；在 IGCSE 中两者指同一个量。

- **e.m.f.**: the electrical work done by a source in moving **unit charge** around a **complete circuit**; measured in **volts (V)**.
- **电动势（e.m.f.）**：电源把**单位电荷**沿**完整回路**移动所做的电功；单位**伏特（V）**。
- **p.d.**: the work done by **unit charge** as it passes through a **component**; measured in **volts (V)**.
- **电势差（p.d.）**：**单位电荷通过某个元件**时所做的功；单位**伏特（V）**。
- **Voltmeter**: connected **in parallel** across the component or supply; analogue and digital voltmeters have different ranges. Choose a range larger than the expected p.d.; read an analogue meter to half a division.
- **电压表（voltmeter）**：**并联**接在被测元件/电源两端；模拟/数字电压表有不同量程。量程要大于待测电压；模拟表读数估读到半格。
- `E = W / Q` (e.m.f.)
- `E = W / Q`（e.m.f.）
- `V = W / Q` (p.d.)
- `V = W / Q`（p.d.）
- ⚠️ **Symbol alert:** `E` carries three meanings in this chapter — **e.m.f.** (`E = W/Q`), **electrical energy** (`E = IVt`) and **electric field strength** (`E = F/Q`, Appendix A.1). Read the context, and in your answers write the quantity name next to the symbol.
- ⚠️ **符号提醒**：本章 `E` 有三种含义——**电动势**（`E = W/Q`）、**电能**（`E = IVt`）、**电场强度**（`E = F/Q`，见附录 A.1）。答题时把物理量名称写在符号旁边。
- In a resistor: `V = I R` (link to 4.2.4).
- 在电阻上：`V = I R`（与 4.2.4 联系）。

> 🚀 **第一遍请跳过这里。** IGCSE 只需要记住上面列出的考纲内容。想深入理解，见文末 **附录 A.4**。

**Common traps / 易错点**
- Both are "work per unit charge" in volts, but e.m.f. refers to the **source/complete circuit** and p.d. refers to a **component**.
- e.m.f. 与 p.d. 都是"每单位电荷的功"，但 e.m.f. 对应**电源/整个回路**，p.d. 对应**某个元件**；单位都是 V。
- e.m.f. is **not** a force; it is energy per unit charge.
- e.m.f. **不是**力，而是每单位电荷的能量。
- Terminal p.d. is **less than** e.m.f. when current flows (internal resistance; extension — no calculation required); they are equal only at open circuit.
- 有电流时端电压**小于** e.m.f.（内阻；拓展，不要求计算）；只有开路时两者相等。
- A voltmeter is connected in parallel, never in series.
- 电压表并联，不能串联。
- e.m.f. is measured when **no current** flows (open circuit, high-resistance voltmeter).
- 测 e.m.f. 时**没有电流**（开路、高阻电压表）。

#### 4.2.4 电阻（Resistance）

> 🧠 **一句话理解：** 电阻 = **电流通过的困难程度**（`R = V/I`）；导线越长越难、越粗越易；灯丝越热电阻越大。
> 🏠 **生活例子：** 细水管比粗水管更难流水；电水壶的加热丝有较大电阻，所以发热。
> 🔗 **知识连接：** 4.3.2 串联/并联电阻；4.3.3 热敏电阻、LDR 和分压器；4.2.5 的 `P = I²R`；4.5.6 电缆损耗。

- `R = V / I`, unit **ohm (Ω)**.
- 电阻定义式：`R = V / I`，单位**欧姆（Ω）**。
- **Experiment to determine resistance / 测电阻实验**:
  - ammeter in series with the resistor; voltmeter in parallel across it;
  - 电流表**串联**、电压表**并联**在待测电阻两端；
  - use a variable resistor to obtain several pairs of V and I;
  - 用可变电阻改变电流，记录多组 V、I；
  - calculate `R = V / I` for each pair.
  - 计算 `R = V / I`。
- **Qualitative relationship for a metallic wire / 金属导线电阻的定性关系**:
  - the longer the wire, the greater the resistance;
  - 导线**越长**，电阻越大；
  - the greater the cross-sectional area, the smaller the resistance.
  - **横截面积越大**，电阻越小。
- **Quantitative relationships (syllabus item 5)**: for a uniform metallic conductor, `R ∝ L` and `R ∝ 1/A` — you must be able to **calculate**: double the length → double the resistance; double the cross-sectional area → half the resistance.
- **定量关系（考纲第 5 条）**：均匀金属导体 `R ∝ L`、`R ∝ 1/A` —— 要能**计算**：长度加倍 → 电阻加倍；横截面积加倍 → 电阻减半。
- **Ohm's law**: for a metallic conductor at **constant temperature**, the current is **proportional** to the p.d. (so `R` is constant).
- **欧姆定律**：**温度不变**时，金属导体中的电流与电压**成正比**（所以 `R` 恒定）。
- **I–V graphs / I–V 图像**:
  - **fixed resistor**: a straight line through the origin (constant resistance);
  - **固定电阻**：过原点的直线（电阻恒定）；
  - **filament lamp**: a curve; as current and temperature increase, resistance increases and the curve flattens;
  - **灯丝（filament lamp）**：曲线；电流增大、温度升高 → 电阻增大 → 曲线变平；
  - **diode**: negligible current in reverse; in forward direction it conducts only after a certain voltage.
  - **二极管（diode）**：正向电压超过一定值才明显导通；反向几乎不导电。

> 🚀 **第一遍请跳过这里。** IGCSE 只需要记住上面列出的考纲内容。想深入理解，见文末 **附录 A.5**。

**Common traps / 易错点**
- `R = V/I` is the **definition** of resistance, but filament lamps and diodes are **non-ohmic**; their I–V graphs are not straight lines.
- `R = V/I` 是电阻的**定义式**；灯丝和二极管不满足"I 与 V 成正比"，它们的 I–V 图不是直线。
- `V = IR` is **not** a statement of Ohm's law: it is the definition of resistance rearranged, and it applies to any component at any instant.
- `V = IR` **不是**欧姆定律的陈述：它只是电阻定义式的移项，对任何元件、任何时刻都成立。
- Ohm's law is: for a metallic conductor at **constant temperature**, the current is **proportional** to the p.d. (`I ∝ V`, so `R` is constant).
- 欧姆定律是：**恒温**金属导体中，电流与电压**成正比**（`I ∝ V`，即 `R` 恒定）。
- **Why the old wording is wrong:** a filament lamp still satisfies `V = IR` at any instant (with its instantaneous `R`); what fails is Ohm's law, because `R` is not constant.
- **为什么旧写法错：** 灯丝在任一时刻仍满足 `V = IR`（R 取该时刻的值）；失效的是“R 恒定”的欧姆定律，不是 `V = IR` 本身。
- For a metal, resistance **increases** with temperature; for an NTC thermistor it **decreases**.
- 金属电阻随温度**增大**；NTC 热敏电阻随温度**减小**。
- Resistance is not the same as **resistivity** (extension): R depends on the object's dimensions, ρ is a material property.
- 电阻不等于**电阻率**（拓展）：R 与物体尺寸有关，ρ 是材料属性。
- Axis convention: exam questions may plot either **I against V** or **V against I**. If I is on the vertical axis (I–V graph), the filament curve **flattens**; on a V–I graph it **steepens**. `R = V/I` is the ratio of the coordinates at one point, not the slope of either graph.
- 坐标约定：题目可能画 **I–V** 或 **V–I** 图；若 I 在纵轴（I–V 图），灯丝曲线**变平**，V–I 图上则**变陡**。`R = V/I` 是某点两坐标之比，不是图的斜率——这只对**曲线（非欧姆）图**重要；过原点的直线（欧姆）V–I 图斜率才等于 R。
- Do not swap the ammeter and voltmeter connections.
- 测电阻时电压表并联、电流表串联，接反会出错。
- In reverse, a diode has **negligible (almost zero) current**; do not call it a perfect insulator.
- 二极管反向电流**几乎为零（可忽略）**；不要说成“完全绝缘”。

#### 4.2.5 电能与电功率（Electrical Energy and Electrical Power）

> 🧠 **一句话理解：** 功率 = **每秒用多少能量**（`P = IV`）；电能 = **功率 × 时间**（`E = IVt`）；电费按 **kWh** 算。
> 🏠 **生活例子：** 2 kW 电水壶工作 1 小时用 2 kWh 电；电费单上的“度”就是 kWh。
> 🔗 **知识连接：** 4.4 用 `I = P/V` 选保险丝；4.5.6 用 `P = I²R` 解释高压输电为什么省电。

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

> 🚀 **第一遍请跳过这里。** IGCSE 只需要记住上面列出的考纲内容。想深入理解，见文末 **附录 A.6**。

**Common traps / 易错点**
- For kWh calculations use power in **kW** and time in **hours**; for joules use W and s.
- 用 kWh 算电费时，功率用 **kW**、时间用 **h**；用 J 时 P 用 W、t 用 s。
- 1 kWh is 3.6 × 10⁶ J, not 1 J.
- 1 kWh 不是 1 J，而是 3.6×10⁶ J。
- In `P = IV`, V is the p.d. **across that component**.
- P=IV 中 I 是电流、V 是**该元件两端**的电压。
- Power and energy are different: W is a rate, J and kWh are amounts.
- 功率和能量不同：W 是速率，J、kWh 是总量。
- **`P = V²/R` — which `V`?** `V` must be the p.d. **across that particular resistor**, not the supply p.d. — unless the two happen to be equal.
  - **Series:** the supply p.d. is **shared**, so using it overstates `P`. Example: 12 V across two 6 Ω resistors in series → total 12 Ω → `I = 1 A`; each resistor has only 6 V across it, so `P = 6²/6 = 6 W`. Using 12 V would give `12²/6 = 24 W` — **four times too big**.
  - **Parallel:** each branch *does* have the **full supply p.d.** across it, so there `V` = supply p.d. is correct for that branch.
  - **Safer route:** if you know the current through the resistor, use `P = I²R` — in a series branch that current is the same everywhere, so there is no ambiguity.
  - *(For 0625: `P = I²R` is required by Supplement 4.5.6 item 8; `P = V²/R` does not appear in the syllabus at all — it is the same equation rearranged, so use it only when it helps.)*
- **`P = V²/R` 里的 `V` 到底是哪一个？** `V` 必须是**该电阻两端**的电压，而不是电源电压——除非两者恰好相等。
  - **串联：** 电源电压被**分掉**了，用电源电压会算大。例：12 V 电源接两个 6 Ω 串联 → 总电阻 12 Ω → `I = 1 A`；每个电阻两端只有 6 V，所以 `P = 6²/6 = 6 W`。若误用 12 V，得 `12²/6 = 24 W`——**大了 4 倍**。
  - **并联：** 每条支路**确实**承受全部电源电压，所以在这个支路上 `V` = 电源电压是对的。
  - **更稳的做法：** 如果知道通过该电阻的电流，改用 `P = I²R`——串联支路里电流处处相同，不存在“取哪个电压”的歧义。
  - *（就 0625 而言：`P = I²R` 是 Supplement 4.5.6 第 8 条要求的内容；`P = V²/R` 根本不在考纲里，只是同一个式子变形，有用再用。）*

---

### 4.3 电路（Electric Circuits）

#### 4.3.1 电路图与元件（Circuit Diagrams and Circuit Components）

> 🧠 **一句话理解：** 先认符号，再记每个元件“干什么”：电流表串联、电压表并联；热敏电阻和 LDR 都是**温度/光强升高 → 电阻减小**。
> 🏠 **生活例子：** 台灯调光、路灯天黑自动亮、电饭煲温控。
> 🔗 **知识连接：** 4.3.3 用热敏电阻/LDR 组成分压器；4.5.3 的继电器是电磁开关；4.5.5 的电动机把电能变动能。

**Recognise the symbols and know how the components behave / 需要认识符号并知道其在电路中的行为**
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
| thermistor（NTC only） | 温度升高 → 电阻**减小**（NTC：升温释放更多**载流子**，所以电阻下降） |
| LDR（light-dependent resistor） | 光照增强 → 电阻**减小** |
| lamp | 电能 → 光/热；灯丝非欧姆 |
| motor | 电能 → 动能 |
| bell | 电能 → 声 |
| ammeter | 测电流，**串联** |
| voltmeter | 测电压，**并联** |
| magnetising coil | 通电产生磁场（电磁铁） |
| transformer | 改变交流电压 |
| fuse | 电流过大时熔断 |
| relay coil | 电磁线圈（电磁开关） |

> 以书本上的图片为准。各家教材在笔画细节上不同（例如保险丝中间的线、变压器线圈的画法）

> ⚠️ 生图工具出错，抱歉了。**只认考纲 p.49 列出的元件**，图形照那一页抄。

- **Diode**: allows current in one direction only.
- **二极管（diode）**：只允许电流单向通过；
- **LED**: a diode that emits light when conducting.
- **发光二极管（LED）**：导通时发光。

**For understanding only — not examined: why an LDR's resistance falls in light / 理解参考（不考）：LDR 为什么见光电阻变小**
- An LDR is a semiconductor device (e.g. cadmium sulfide). In darkness there are few free charge carriers, so the resistance is high. When light falls on it, photons give energy to bound electrons, exciting them into the conduction band; this increases the number of charge carriers, so the resistance decreases.
- LDR 是半导体元件（如硫化镉）。黑暗中可自由移动的载流子很少 → 电阻很大；受光照时，光子把能量交给束缚电子，使其进入导带 → 载流子增多 → 导电性增强、电阻减小。
- Typical orders of magnitude: several MΩ in the dark, a few hundred Ω in bright light (orders of magnitude only — do not memorise values).
- 典型量级：黑暗时可达 MΩ，强光下可降到几百 Ω（只是数量级，不要求记）。
- Common use: an LDR in a potential divider converts a change in light intensity into a change in voltage (street lights, light-operated switches, burglar alarms). If the output is taken across the LDR: dim light → high LDR resistance → larger share of the p.d.; bright light → smaller share.
- 常见用法：与固定电阻组成分压器，把光强变化转成电压变化（路灯、光控开关、防盗报警）。以取 LDR 两端电压为例：光弱 → LDR 电阻大 → 分得电压大；光强 → 分得电压小。
- The syllabus only requires: **resistance decreases as light intensity increases**; the mechanism and values above are not examined.
- 考纲只要求：**光照增强 → LDR 电阻减小**；上述机制与数值不考。

> ⚠️ 上面的**机制**不考，但**分压器应用**（热敏电阻/LDR）是 4.3.3 的考点。

**Common traps / 易错点**
- Thermistor is **NTC**: temperature ↑ → resistance ↓; LDR: light ↑ → resistance ↓.
- 热敏电阻是 **NTC**：温度升 → 电阻降；LDR：光强升 → 电阻降。
- A diode conducts in one direction only.
- 二极管单向导电；反向几乎不导电。
- A relay is an **electromagnetic switch**, not an ordinary switch.
- 继电器是**电磁开关**，不是普通开关。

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

#### 4.3.2 串联与并联（Series and Parallel Circuits）

> 🧠 **一句话理解：** **串联一条路**：电流处处相同，电压分配，电阻相加；**并联多条路**：电压相同，电流分配，总电阻比任一支路都小。
> 🏠 **生活例子：** 家里的灯是并联（坏一个不影响其他）；一串小彩灯常是串联（坏一个全灭）。
> 🔗 **知识连接：** 串联/并联规则来自 4.2.4 的 `R = V/I` 和电荷/能量守恒；4.3.3 分压器就是串联分压的应用。

- In a series circuit the **current is the same at every point**.
- 串联电路：**电流处处相同**。
- Sources in series: the combined e.m.f. is the sum of the individual e.m.f.s **when they are connected in the same direction**; a reversed cell subtracts from the total.
- 多个电源**串联**：**同向**连接时，总 e.m.f. = 各电源 e.m.f. 之和；接反的电源要**减去**。
- Resistors in series: `R = R₁ + R₂ + …`
- 串联电阻：`R = R₁ + R₂ + …`
- In series, the **total p.d. = sum of the individual p.d.s**.
- 串联：**总 p.d. = 各元件 p.d. 之和**。
- In parallel, the **p.d. across each branch is the same**.
- 并联：**各支路 p.d. 相同**。
- In a parallel circuit, the **current from the source is larger than the current in each branch**.
- 并联电路：**电源电流大于任一支路电流**。
- The combined resistance of two resistors in parallel is **less than the resistance of either resistor**.
- 两个电阻并联：**总电阻小于任一支路电阻**。
- For two resistors in parallel: `1/R = 1/R₁ + 1/R₂`.
- 两个电阻并联：`1/R = 1/R₁ + 1/R₂`。
- After adding the reciprocals you must **invert** to get `R`; the answer is in Ω, not Ω⁻¹.
- 相加得到的是 `1/R`，必须**再取倒数**才是 `R`；答案单位是 Ω，不是 Ω⁻¹。
- Example: two 6 Ω resistors in parallel → `1/R = 1/6 + 1/6 = 1/3` → `R = 3 Ω` (less than 6 Ω).
- 例：两只 6 Ω 并联 → `1/R = 1/6 + 1/6 = 1/3` → `R = 3 Ω`（小于 6 Ω）。
- Example: 4 Ω ∥ 6 Ω → `1/R = 1/4 + 1/6 = 5/12` → `R = 12/5 = 2.4 Ω` (less than 4 Ω).
- 例：4 Ω ∥ 6 Ω → `1/R = 1/4 + 1/6 = 5/12` → `R = 12/5 = 2.4 Ω`（小于 4 Ω）。
- Shortcut: two **equal** resistors in parallel give **half** the resistance; `R = R₁R₂/(R₁+R₂)` also gives the answer in one step.
- 快捷：两个**相同**电阻并联，总电阻 = 一半；`R = R₁R₂/(R₁+R₂)` 也能一步算出。
- Trap: stopping at `1/R = 1/3` and writing `R = 0.33 Ω` — the final inversion is missing.
- 陷阱：算到 `1/R = 1/3` 就写 `R = 0.33 Ω` —— 少了一步取倒数。
- **Advantages of connecting lamps in parallel**: each lamp receives the full supply p.d.; if one lamp fails, the others continue to work; lamps can be switched independently.
- **灯泡并联的优点**：每个灯泡都得到电源的全部电压；一个坏了其他仍工作；可独立开关。
- At a junction, the **sum of currents entering = sum of currents leaving**.
- 节点电流：**流入节点的电流之和 = 流出节点的电流之和**。
- Construct and use series and parallel circuits.
- 会连接并使用串联、并联电路。

**Common traps / 易错点**
- Series: current is the same, p.d. is shared. Parallel: p.d. is the same, current is shared.
- 串联电流相同、电压分配；并联电压相同、电流分配。
- The combined resistance in parallel is **smaller** than either resistor, not the sum.
- 并联总电阻**小于任一支路**，不是相加。
- The source current in a parallel circuit is larger than any single branch current, while the branch p.d.s are equal.
- 并联的电源电流大于任一支路，但各支路电压相同。

#### 4.3.3 元件的作用与分压器（Action and Use of Circuit Components）

> 🧠 **一句话理解：** 分压器把电源电压按电阻比分出一部分：`V₁/V₂ = R₁/R₂`；把热敏电阻/LDR 放进分压器，就能把“温度/光强变化”变成“电压变化”。
> 🏠 **生活例子：** 音量旋钮、路灯自动开关、温控报警器。
> 🔗 **知识连接：** 分压器 = 4.3.2 串联分压 + 4.3.1 传感器；后面 4.4 的安全电路也常需要限流/分压。

- For a constant current, the p.d. across a conductor increases as its resistance increases (`V = IR`).
- 对**恒定电流**，导体两端 p.d. 随电阻增大而增大（`V = IR`）。
- **Variable potential divider**: a variable resistor connected as a three-terminal device. The **sliding contact** divides the resistance track into two parts, R₁ (input end to slider) and R₂ (slider to the other end); the output is taken across one part. Moving the slider changes the ratio `R₁/R₂`, so the output p.d. `V_out = V_supply × R₂/(R₁ + R₂)` changes **continuously** (shown for output across R₂; if the output is across R₁, swap R₁ and R₂).
- **可变分压器**：滑动变阻器接成三端。**滑动触点**把电阻轨道分成两段：R₁（输入端到触点）和 R₂（触点到另一端），输出取自其中一段。移动触点就改变 `R₁/R₂` 的比值，所以 `V_out = V_supply × R₂/(R₁ + R₂)` **连续变化**（以 R₂ 端输出为例；若取 R₁ 端输出，把 R₁、R₂ 对调）。
- **Potential divider equation**: `R₁ / R₂ = V₁ / V₂`.
- **分压公式**：`R₁ / R₂ = V₁ / V₂`。
- **Sensor divider**: if the thermistor is `R₂`, temperature ↑ → `R₂` ↓ → `V_out` ↓. If the LDR is `R₂`, light ↑ → `R₂` ↓ → `V_out` ↓. Swapping the positions reverses the response.
- **传感器分压**：热敏电阻作 `R₂` 时，温度 ↑ → `R₂` ↓ → `V_out` ↓；LDR 作 `R₂` 时，光强 ↑ → `R₂` ↓ → `V_out` ↓。两者位置对调，响应反转。

**Common traps / 易错点**
- The voltage ratio follows the **resistance ratio**, not simply the length ratio (unless the resistance wire is uniform).
- 分压比对应的是**电阻比**，不是长度比（均匀电阻丝才可近似长度比）。
- The output of a potential divider changes when a load is connected across it.
- 分压器输出端接负载后，输出电压会受负载影响（考纲只要求基本分压计算）。

---

### 4.4 用电安全（Electrical Safety）

> 🧠 **一句话理解：** 用电安全抓三件事：**防过流（fuse）**、**防触电（earth / double insulation）**、**断电后不带电（switch 接在 live wire）**。
> 🏠 **生活例子：** 三脚插头、保险丝、漏电保护器、金属外壳接地。
> 🔗 **知识连接：** 4.2.5 用 `I = P/V` 选保险丝；4.2.4 解释为什么电流过大、导线会发热；4.5.6 解释高压输电和变压器。

- **Hazards / 危险来源**:
  - damaged insulation;
  - 绝缘损坏（damaged insulation）；
  - overheating cables;
  - 电缆过热（overheating cables）；
  - damp conditions;
  - 潮湿环境（damp conditions）；
  - excess current from overloading plugs, extension leads, single and multiple sockets on a mains supply.
  - 插头、延长线、单/多插座**过载**导致过大电流。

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

- **Mains circuit / 市电三线**:
  - **live (line)** wire: at a high potential;
  - **live 火线（line）**：高电势；
  - **neutral** wire: near earth potential;
  - **neutral 中性线**：接近地电势；
  - **earth** wire: safety connection.
  - **earth 地线**：安全保护。
- A **switch must be connected to the live wire** so that the appliance is isolated when switched off.
- **开关必须接在火线**上，断开开关时用电器才不带电。
- **Explain why:** the **live** wire is at a high potential and the **neutral** is near earth potential. If the switch were in the neutral wire, switching off would leave the appliance still joined to the live wire; anyone touching it would then complete the path live → body → earth and receive a shock.
- **为什么（4.4.2 要求 explain）：** 火线处于高电位，中性线接近地电位。若开关接在中性线上，关掉开关后用电器仍与火线相连；人一碰它就形成“火线 → 人体 → 大地”的通路，因而触电。
- **Fuse**: melts when the current is too large; its rating should be **slightly greater** than the normal operating current.
- **保险丝（fuse）**：电流过大时熔断；额定电流应**略大于**正常工作电流。
- **Why it melts:** too large a current heats the thin fuse wire (`P = I²R`); when the wire reaches its melting point it melts and breaks the circuit.
- **为什么熔断：** 电流过大使细熔丝发热（`P = I²R`），温度达到熔点时熔丝熔化、电路断开。
- The fuse must also be in the **live** wire, for the same reason as the switch: once it has melted, the appliance is isolated from the high potential.
- 保险丝也必须接在**火线**上，理由同开关：熔断后用电器就与高电位脱离。
- **Trip switch**: switches off the circuit when there is excess current or a fault; it can be reset.
- **跳闸开关（trip switch）**：过流或故障（如漏电）时切断电路，可复位。
- **How it works:** the excess current makes an **electromagnet** strong enough to release a spring-loaded contact, so the circuit is broken quickly; unlike a fuse, no part is replaced — it is simply reset.
- **工作原理：** 过流使**电磁铁**吸力增大，释放被弹簧拉住的触点，电路迅速断开；与保险丝不同，不需要更换零件，复位即可再用。
- The trip-switch setting should be slightly above the normal operating current but below the rating of the cable it protects.
- 跳闸开关的设定值应略高于正常工作电流，但低于它所保护电缆的额定电流。
- **Choosing a fuse rating:** find the working current with `P = IV` (`I = P/V`), then choose a fuse rated **slightly above** that current (working 2.6 A → 3 A fuse), so normal use does not melt it but a fault does.
- **怎么选保险丝额定值：** 先用 `P = IV`（即 `I = P/V`）算出工作电流，再选**略大于**它的额定值（工作 2.6 A → 3 A），正常使用不熔断、故障时熔断。
- **Casing safety / 外壳安全**:
  - a metal casing must be **earthed**;
  - 金属外壳必须**接地（earthed）**；
  - or the appliance is **double-insulated**, with an insulating casing, so no earth connection is needed.
  - 或采用**双重绝缘（double insulation）**，外壳为绝缘材料，不需要接地。
  - **Why earthing works:** if the insulation fails, the metal casing becomes live; a person touching it would complete a path through the body to earth. The earth wire holds the casing at **earth potential** (so there is no p.d. across the person) and lets a large current flow to earth, which melts the fuse or trips the switch.
  - **接地为什么有效：** 绝缘一旦失效，金属外壳带电；人触碰时经人体到地形成通路。地线把外壳钳在地电位（人与外壳之间没有 p.d.），并让大电流经地线流入大地，使保险丝熔断或跳闸开关动作。
  - **Why double insulation is enough:** a second insulating layer means a single fault cannot make the outer casing live, so the casing never becomes a shock hazard and no earth wire is needed.
  - **双重绝缘为什么足够：** 多一层绝缘，单一故障不会让外壳带电，所以外壳不构成触电危险，不需要接地线。
- A fuse without an earth wire still protects the circuit and cabling of a double-insulated appliance.
- 双重绝缘电器即使**没有地线**，保险丝仍能保护电路和电缆。

**Common traps / 易错点**
- Both the switch and the fuse are connected to the **live** wire, not the neutral.
- 保险丝和开关都接**火线**，不是中性线。
- The earth wire carries current only in a fault; it is not a normal current path.
- 地线是保护线，正常时不承载工作电流。
- Never replace a fuse with copper wire or foil.
- 不能用铜丝或金属箔代替保险丝。
- Damp conditions lower the resistance of the human body, increasing the danger.
- 潮湿使人体电阻降低，触电危险增大。

---

### 4.1 简单磁现象（Simple Phenomena of Magnetism）

> 🧠 **一句话理解：** 磁铁有 N/S 两极，同名相斥、异名相吸；磁场方向看小磁针 N 极；**软铁做电磁铁芯，钢做永久磁铁**。
> 🏠 **生活例子：** 冰箱贴、指南针、门吸、电磁起重机。
> 🔗 **知识连接：** 4.1 的磁场 → 4.5.3 电流产生磁场 → 4.5.4 磁场对电流的力 → 4.5.5 电动机；软铁也用于 4.5.6 变压器铁芯。

- Magnetic poles: **north (N)** and **south (S)**; **like poles repel, unlike poles attract**.
- 磁极：**N 极（north pole）** 与 **S 极（south pole）**；**同名磁极相斥，异名磁极相吸**（repulsion / attraction）。
- Magnets attract **magnetic materials** (iron, steel, nickel, cobalt); they do not attract non-magnetic materials such as copper, aluminium, plastic, glass and wood.
- 磁铁能吸引**磁性材料**（magnetic materials）：铁、钢、镍、钴；不能吸引**非磁性材料**：铜、铝、塑料、玻璃、木材。
- **Induced magnetism**: a magnetic material placed near a magnet becomes magnetised; the end nearest the magnet acquires the **opposite polarity**.
- **诱导磁性（induced magnetism）**：磁性材料靠近磁铁后被磁化；靠近磁极的一端出现**相反磁极**，远离的一端出现同名磁极。
- **Temporary vs permanent magnets / 暂时磁铁 vs 永久磁铁**:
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
- The **spacing** of field lines represents the relative strength of the field: closer lines = stronger field.
- 磁感线的**疏密**表示磁场的相对强弱：越密越强。
- **Plotting**: iron filings show the pattern; a **plotting compass** shows the direction.
- 用**铁屑**显示磁感线形状，用**小磁针（plotting compass）** 确定方向。
- **Iron filings:** lay a sheet of paper over the magnet, sprinkle iron filings thinly and tap gently — each filing becomes an induced magnet and lines up along the field, showing the pattern.
- **铁屑法：** 把纸盖在磁铁上，薄薄撒一层铁屑并轻敲，每粒铁屑被磁化后沿磁场方向首尾相接排列，显示出磁场图案。
- **Plotting compass:** mark where the N pole points, move the compass so that its S pole sits on the mark, mark the next N-pole position, and repeat to trace one field line; draw the arrow from N to S.
- **小磁针描点法：** 先记下小磁针 N 极的指向，把磁针移到 S 极落在该点，再记新的 N 极位置，逐点连成一条磁感线；箭头由 N 极指向 S 极。
- **Uses / 用途**:
  - Permanent magnets: compasses, permanent magnets in loudspeakers, door catches, fridge magnets.
  - 永久磁铁：指南针、扬声器中的永磁体、门吸、冰箱贴；
  - Electromagnets: cranes, relays, motors, generators, loudspeaker coils.
  - 电磁铁：起重机、继电器、电动机、发电机、扬声器线圈。
- Magnetic forces are due to **interactions between magnetic fields**.
- 磁力来源于**磁场之间的相互作用**。
- Each magnet brings its own field, and where the two fields overlap they **add**: between two like poles the two fields point in opposite directions there, so they oppose each other → repulsion; between unlike poles they point the same way and reinforce → attraction.
- 每块磁铁都有自己的磁场，两个磁场叠加：同极之间在该处磁场方向相抗 → 相互排斥；异极之间方向相同、相互加强 → 相互吸引。

**Common traps / 易错点**
- Field lines are **imaginary** and never cross.
- 磁感线是**假想线**，不是真实存在的线；磁感线不会相交。
- Magnets attract magnetic materials, not all metals (copper and aluminium are not attracted).
- 磁铁吸引的是**磁性材料**，不是所有金属（铜、铝不被吸引）。
- Soft iron is used for electromagnet cores, not permanent magnets; steel is used for permanent magnets.
- 软铁适合做电磁铁芯，**不适合**做永久磁铁；钢适合做永久磁铁。
- The induced pole nearest the magnet is **opposite** to the magnet's pole.
- 诱导磁性的磁极方向：靠近磁铁的一端与磁铁该极**相反**。

---

### 4.5 电磁效应（Electromagnetic Effects）

本节按因果顺序排列：电流产生磁场（4.5.3）；磁场中的电流受到力（4.5.4）；这个力使电动机转动（4.5.5）。然后把箭头反过来：变化的磁场产生感应 e.m.f.（4.5.1），这是发电机（4.5.2）和变压器（4.5.6）的工作原理。

#### 4.5.3 电流的磁效应（Magnetic Effect of a Current）

> 🧠 **一句话理解：** 电流周围一定有磁场；直导线磁场是同心圆，螺线管像条形磁铁；方向用**右手螺旋定则**判断。
> 🏠 **生活例子：** 电磁起重机、继电器、扬声器、电磁门锁。
> 🔗 **知识连接：** 4.1 磁场 → 4.5.3 电生磁 → 4.5.4 磁场对电流的力 → 4.5.5 电动机。

- **Straight wire**: the field lines are **concentric circles**; direction given by the **right-hand grip rule** (thumb = current, fingers = field).
- **直导线**：周围磁感线是**同心圆**；方向用**右手螺旋定则**（拇指指电流，四指指磁场）。
- **Solenoid**: the field outside is like that of a bar magnet; inside it is strong and fairly uniform; polarity found with the right-hand grip rule (fingers = current, thumb = N pole).
- **螺线管（solenoid）**：外部像条形磁铁；内部磁场较强且较均匀；极性用右手握法（四指沿电流，拇指指 N 极）。
- Experiments: iron filings and plotting compasses to show the pattern and direction.
- 实验：用铁屑/小磁针显示直导线和螺线管的磁场图样与方向。
- **Uses / 应用**: **relays** and **loudspeakers**.
  - Relay: an electromagnet attracts an armature to make or break another circuit.
  - 继电器：电磁铁吸引衔铁，接通/断开另一电路；
  - Loudspeaker: the current-carrying coil experiences a force in the permanent magnet's field, making the cone vibrate.
  - 扬声器：通电线圈在永磁体磁场中受力，带动纸盆振动发声。
  - **Why it makes sound:** the current is **alternating**, so it reverses every half cycle → the force on the coil reverses → the coil and the cone fixed to it are pushed in and out → the air vibrates → a sound wave of the same frequency as the a.c. is produced.
  - **为什么发声：** 交流电每半周期反向 → 线圈受力方向反向 → 线圈连同纸盆往复振动 → 推动空气振动，发出与交流电同频率的声波。
- For a **straight wire**, the field is stronger closer to the wire and is increased by a larger current.
- **直导线**：离导线越近磁场越强；增大电流会增强磁场。
- For a **solenoid**, the field is increased by a larger current, more turns and a soft-iron core.
- **螺线管**：增大电流、增加匝数、插入软铁芯会增强磁场。
- Reversing the current reverses the field direction.
- 改变电流方向 → 磁场方向反向。

**Common traps / 易错点**
- The field around a straight wire is circular, not a set of lines from N to S.
- 直导线磁场是围绕导线的**圆**，不是从 N 到 S 的直线。
- Inside a solenoid the field direction is opposite to the field outside at the sides (the field lines form closed loops).
- 螺线管内部磁场方向与外侧外部磁场相反（磁感线闭合）。
- A loudspeaker uses the **force on a current-carrying conductor** (motor effect).
- 扬声器利用的是**磁场对电流的力**（电动机效应），本质与电流磁效应相关。

#### 4.5.4 磁场对通电导体的力（Force on a Current-Carrying Conductor）

> 🧠 **一句话理解：** 通电导体放在磁场中会受力（motor effect）；方向用**左手定则**；改变电流或磁场方向，受力反向。
> 🏠 **生活例子：** 电动机转动、扬声器纸盆振动。
> 🔗 **知识连接：** 4.5.3 产生磁场 → 4.5.4 磁场对电流的力 → 4.5.5 电动机；扬声器同时用了这两步。

- A current-carrying conductor in a magnetic field experiences a **force** (motor effect).
- 通电导体在磁场中会受到**力**（motor effect）。
- Experiment: a wire between magnet poles moves when current flows; reversing either the current or the field reverses the force.
- 实验：导体夹在两磁极之间，通电后运动；**改变电流方向**或**改变磁场方向**，受力方向反向。
- The force is maximum when the conductor is **perpendicular** to the field and zero when it is **parallel** to the field.
- 导体与磁场垂直时受力最大；与磁场平行时不受力。
- **Fleming's left-hand rule**: first finger = field, second finger = current, thumb = force.
- **电动机左手定则**：食指 = 磁场，中指 = 电流，拇指 = 力。
- For a beam of **charged particles**, use the left-hand rule with the direction of **conventional current**. For a negative charge, conventional current is opposite to its velocity; apply the rule once with that direction. (Equivalently, find the force on a positive charge moving the same way, then reverse it.)
- **带电粒子束**：用**规定电流方向**套左手定则。负电荷的规定电流方向与其速度相反；按这个方向套一次即可。（等价做法：先按同方向运动的正电荷求力，再反向。）

> **Quick check:** A wire carries conventional current to the right in a field pointing into the page. By Fleming's left-hand rule, the force is **upwards**. Reverse the current → force downwards; reverse the field → force downwards; reverse both → force upwards.
>
> **快速检查：** 导线中规定电流向右，磁场垂直纸面向里。用左手定则，受力方向为**向上**。只反电流 → 向下；只反磁场 → 向下；两者都反 → 向上。

**Common traps / 易错点**
- Left-hand rule → motor/force; right-hand rule → generator/induced current.
- 左手定则：电动机/受力；右手定则：发电机/感应电流。
- Reversing one of current/field reverses the force; reversing both leaves the force direction unchanged.
- 电流方向、磁场方向只改变一个，力反向；两个都改变，力方向不变。

#### 4.5.5 直流电动机（The d.c. Motor）

> 🧠 **一句话理解：** 通电线圈在磁场中受力而转动；**换向器**每半圈改变线圈中的电流方向，使线圈持续同向转。
> 🏠 **生活例子：** 玩具电机、电风扇、电动车窗。
> 🔗 **知识连接：** 4.5.3 电流生磁 + 4.5.4 磁场对电流的力；增强转动效果的三招与 4.5.3 增强磁场的方法一致。

- A current-carrying coil in a magnetic field may experience a **turning effect**.
- 通电线圈在磁场中可能受到**转动力矩**。
- The two sides of the coil carry current in opposite directions, so the forces on them are in opposite directions; this pair of forces makes the coil turn.
- 线圈两条边中的电流方向相反，所以受力方向相反；这对力使线圈转动。
- The turning effect is increased by: **more turns on the coil, a larger current, a stronger magnetic field**.
- 增强转动效果：**增加线圈匝数、增大电流、增强磁场**。
- Construction: coil + magnets + **split-ring commutator** + brushes.
- 构造：线圈 + 磁铁 + **换向器（split-ring commutator）** + 电刷。
- The commutator reverses the current in the coil every half-turn, so the coil continues to rotate in the same direction.
- 换向器每半圈改变线圈中的电流方向，使线圈持续同向转动。
- The **brushes** press against the commutator and make sliding contact, so the rotating coil is connected to the external circuit.
- **电刷（brushes）** 压在换向器上滑动接触，把旋转线圈接到外电路。

![线圈两侧受力大小相等、方向相反，形成力偶使线圈转动（图中未画换向器）](images/topic4_motor_couple.png)

**Common traps / 易错点**
- The commutator reverses the **current in the coil**, not the magnetic field.
- 换向器的作用是改变线圈中电流方向，不是改变磁场方向。
- Without a commutator, the coil would oscillate about its equilibrium position.
- 没有换向器，线圈会在平衡位置附近来回摆动。

#### 4.5.1 电磁感应（Electromagnetic Induction）

> 🧠 **一句话理解：** **导体切割磁感线**或**穿过线圈的磁场发生变化**时，才会产生感应 e.m.f.；感应电流的方向总是**阻碍**这个变化（Lenz’s law）。
> 🏠 **生活例子：** 手摇发电机、自行车发电机、无线充电（拓展）。
> 🔗 **知识连接：** 4.1 的磁场（关键是磁场变化）；感应是 4.5.2 发电机和 4.5.6 变压器的基础。

- An e.m.f. is induced in a conductor when it **moves across a magnetic field** (cuts field lines) or when the **magnetic field linking it changes**.
- **导体切割磁感线**，或**穿过导体的磁场发生变化**时，导体中会产生**感应 e.m.f.**。
- **Magnetic flux**: the total number of magnetic field lines passing through a given area; the flux through a coil changes when the field strength, the area or the angle of the coil changes.
- **磁通量（magnetic flux）：** 穿过某一面积的磁感线总数；磁场强弱、面积或线圈与磁场的夹角改变时，穿过线圈的磁通量就改变。
- Experiment: moving a magnet into or out of a coil causes a galvanometer to deflect; alternatively, move a wire between the poles of a magnet.
- 实验：磁铁插入/拔出线圈，检流计偏转；也可让导线在磁极之间运动。
- **Factors affecting the magnitude of the induced e.m.f.**: speed of movement, strength of the magnetic field, number of turns on the coil, area of the coil.
- **影响感应 e.m.f. 大小的因素**：运动速度、磁场强弱、线圈匝数、线圈面积（切割方式/角度也有影响）。
- **Lenz's law**: the direction of the induced e.m.f./current **opposes the change** that causes it.
- **楞次定律（Lenz's law）**：感应 e.m.f./电流的方向**阻碍**引起它的变化。
- **Fleming's right-hand rule** (generator): thumb = motion, first finger = field, second finger = induced current.
- **发电机右手定则**（相对方向）：拇指 = 运动，食指 = 磁场，中指 = 感应电流。

**Common traps / 易错点**
- No induced e.m.f. if the field is not changing and the conductor is not cutting field lines.
- 磁场不变化、导体不切割磁感线 → 没有感应 e.m.f.。
- The direction of the induced current is found from "opposing the change", not arbitrarily.
- 感应电流方向由“阻碍变化”判断，不是随意方向。
- Right-hand rule is for **generators/induced current**; do not confuse it with the left-hand rule for motors.
- 右手定则用于**发电机/感应电流**；不要与电动机的左手定则混。

#### 4.5.2 交流发电机（The a.c. Generator）

> 🧠 **一句话理解：** 线圈在磁场中转动 → 感应 e.m.f. 的大小和方向周期性变化 → 旋转线圈式用**滑环**输出交流电。
> 🏠 **生活例子：** 自行车发电机、手摇发电机、发电厂交流发电机。
> 🔗 **知识连接：** 4.5.1 电磁感应；e.m.f.–时间图像与 Topic 3 的波形、频率知识相连。

- **Rotating-coil generator**: a coil rotates between the poles of a magnet; **slip rings** and **brushes** connect the rotating coil to the external circuit.
- **旋转线圈式**：线圈在磁极间转动；**滑环（slip rings）** 和 **电刷（brushes）** 把旋转线圈接到外电路。
- **Rotating-magnet generator**: a magnet rotates near a stationary coil; the changing field induces an e.m.f. **without slip rings**.
- **旋转磁铁式**：磁铁在固定线圈旁转动；磁场变化在线圈中感应 e.m.f.，**不需要滑环**。
- The coil rotates at constant speed → the induced e.m.f. changes in magnitude and direction periodically → **alternating current**.
- 线圈匀速转动 → 感应 e.m.f. 的大小和方向周期性变化 → **交流电**。
- **e.m.f.–time graph** is approximately sinusoidal (the ideal case: coil rotating at constant speed in a uniform field):
- **e.m.f.–时间图像**为**近似**正弦曲线（理想情况：匀速转动、匀强磁场）：
  - when the **plane of the coil is parallel** to the field, the sides cut field lines at the greatest rate → e.m.f. is **maximum**;
  - 线圈平面**平行**磁场时，边切割磁感线最快 → e.m.f. **最大**；
  - when the **plane of the coil is perpendicular** to the field, the flux is maximum but its rate of change is zero → e.m.f. is **zero**.
  - 线圈平面**垂直**磁场时，磁通量最大但瞬时变化率为零 → e.m.f. **为零**。
- **Frequency and period**: if the coil rotates `f` times per second, the output frequency is `f` Hz and the period is `T = 1/f`.
- **频率与周期**：线圈每秒转 `f` 圈，输出频率就是 `f` Hz，周期 `T = 1/f`。
- **Increasing the speed of rotation** increases both the **peak e.m.f.** and the **frequency** (the graph is compressed horizontally).
- **转速加快**：峰值 e.m.f. 和频率**都增大**（图像横向压缩）。
- **Increasing the number of turns** or **using a stronger magnet** increases the **peak e.m.f.** but does not change the frequency.
- **增加匝数**或**增强磁场**：峰值 e.m.f. 增大，但频率不变。
- **Energy transfer**: kinetic energy → electrical energy.
- **能量转化**：动能 → 电能。
- The output alternates because each side of the coil moves through the field in opposite directions every half-turn.
- 输出方向每半圈反转，因为线圈每条边穿过磁场的方向每半圈反转。

**Common traps / 易错点**
- **a.c. generators** use **slip rings**; d.c. motors use a **split-ring commutator**.
- **交流发电机**用**滑环**，直流电动机用**换向器**。
- When the e.m.f. is zero, the flux is maximum, not zero.
- e.m.f. 为零时磁通量最大，不是“没有磁场”。

#### 4.5.6 变压器（The Transformer）

> 🧠 **一句话理解：** 变压器只对**交流电**工作；`Vp/Vs = Np/Ns`；升压会降流，所以高压输电能用更小电流减少 `I²R` 电缆损耗。
> 🏠 **生活例子：** 手机充电器、电网的升压/降压变压器、变电站。
> 🔗 **知识连接：** 4.5.1 电磁感应 + 4.2.4 电阻发热 + 4.2.5 功率；铁芯用软铁，和 4.1 的磁性材料相连。

- Construction: **soft-iron core** + primary coil + secondary coil.
- 构造：**软铁芯（soft-iron core）** + 原线圈（primary）+ 副线圈（secondary）。
- Principle: an alternating current in the primary produces a changing magnetic flux in the core, which induces an e.m.f. in the secondary.
- 原理：原线圈通**交流** → 铁芯中产生交变磁通 → 副线圈感应 e.m.f.。
- Terms: **step-up** (`N_s > N_p`) and **step-down** (`N_s < N_p`).
- 术语：**升压 step-up**（`N_s > N_p`）、**降压 step-down**（`N_s < N_p`）。
- `V_p / V_s = N_p / N_s`.
- 电压比：`V_p / V_s = N_p / N_s`。
- Ideal transformer (100% efficiency): `I_p V_p = I_s V_s`.
- 理想变压器（100% 效率）：`I_p V_p = I_s V_s`。
- Power loss: `P = I²R`, so a higher transmission voltage (smaller current) gives smaller cable losses.
- 损耗：`P = I² R`，所以电压越高、电流越小，线路损耗越小。
- **Two different powers — do not mix them up.** Only two things need names: the **cable** that carries the current, and the **device** that uses the energy. (This is the trap that makes `P = I²R` look contradictory.)
- **两个不同的“功率”，别混**。只需记住两个东西：传输电流的**电缆 cable**、使用电能的**设备 device**。（这正是 `P = I²R` 看起来矛盾的原因。）
  - `P_transmitted = V_line × I` is the power **reaching the device**; `V_line` is the voltage between the supply lines (e.g. 25 000 V) and is **not** the p.d. across the cable.
  - `P_输送 = V_线 × I` 是**送到设备**的功率；`V_线` 是两根供电线之间的电压（如 25 000 V），**不是**电缆两端的 p.d.。
  - `P_loss = I² × R_cable` is the power **wasted as heat in the cable**; this `R` is the cable's own resistance (e.g. 0.05 Ω), **not** the device's.
  - `P_损耗 = I² × R_电缆` 是**电缆发热浪费**的功率；这里的 `R` 是电缆自己的电阻（如 0.05 Ω），**不是**设备的电阻。
  - `P = VI = I²R` is only valid for **one component at a time**: the cable's own p.d. is `V_cable = I × R_cable` (4 A × 0.05 Ω = 0.2 V), so `P_loss = V_cable × I = I²R_cable = 0.8 W`. Putting the line voltage together with the cable resistance is what produces the absurd answer.
  - `P = VI = I²R` 只在**同一个元件**上成立：电缆两端 p.d. `V_电缆 = I × R_电缆`（4 A × 0.05 Ω = 0.2 V），所以 `P_损耗 = V_电缆 × I = I²R_电缆 = 0.8 W`。把线电压和电缆电阻塞进同一个式子，才会算出荒谬值。
  - Numbers check (100 kW sent at 25 kV through a 0.05 Ω cable): `I = P/V = 4 A`; `P_loss = 4² × 0.05 = 0.8 W`; the cable's own p.d. is only `0.2 V`, and `0.2 × 4 = 0.8 W` — same result. Using `V_line² / R_cable` would give 1.25 × 10⁹ W, which is impossible.
  - 数字核对（100 kW 用 25 kV 送、电缆 0.05 Ω）：`I = P/V = 4 A`；`P_损耗 = 4² × 0.05 = 0.8 W`；电缆两端只有 `0.2 V`，`0.2 × 4 = 0.8 W`，结果一致。若用 `V_线² / R_电缆` 会得到 1.25 × 10⁹ W，物理上不可能。
- Used in **high-voltage transmission** of electricity.
- 用途：**高压输电**。
- **Advantage of high-voltage transmission**: for the same power, a higher voltage means a smaller current, so less energy is wasted as heat in the cables.
- **高压输电的优点**：在输送功率一定时，电压越高电流越小，电缆发热损耗越小。

**Common traps / 易错点**
- A transformer **does not work with d.c.** (no changing flux).
- 变压器**不能用于直流**（直流不产生交变磁通）。
- Step-up increases voltage but decreases current (ideal power is constant).
- 升压时电压升、电流降（理想功率不变）。
- The core is **soft iron**, not steel; soft iron is easily magnetised and demagnetised.
- 铁芯用**软铁**，不是钢；软铁易磁化/退磁，便于传递交变磁通。
- A transformer does not change the frequency.
- 变压器不改变频率。

---

## Part 2.5: 直观理解（类比不考，结论要记）（Part 2.5: Intuitive Understanding (analogies not examined; conclusions are examinable)）

- **Current = water flow**: I is "how much charge flows per second"; voltage is like "water pressure"; resistance is like "pipe width and length".
- **电流 = 水流**：I 是“每秒流多少电荷”；电压像“水压”，电阻像“水管粗细/长度”。
- **Conventional current vs electrons**: conventional current is the "positive-charge direction"; in a metal the electrons move the opposite way. Both describe the same current.
- **规定电流 vs 电子**：规定电流是“正电荷方向”，金属里电子反向跑；两种说法描述同一个电流。
- **e.m.f. vs p.d.**: e.m.f. is "the pump giving energy per coulomb"; p.d. is "the turbine taking energy per coulomb". Both are measured in volts.
- **e.m.f. vs p.d.**：e.m.f. 是“水泵给每库仑能量”，p.d. 是“水轮机每库仑耗的能量”；单位都是 V。
- **Series vs parallel**: series is "one road" – the current is the same everywhere; parallel is "many roads" – the p.d. is the same and the total resistance is smaller.
- **串联 vs 并联**：串联像“一条路”，电流处处相同；并联像“多条路”，电压相同、总电阻更小。
- **Resistance**: a longer wire is harder to push current through; a thicker wire is easier. A hot filament has a higher resistance.
- **电阻**：导线越长越难走，越粗越容易走；灯丝越热电阻越大。
- **I–V graphs**: a fixed resistor is a straight line; a filament lamp is a curve (hotter → harder to push current); a diode is a "one-way street".
- **I–V 图**：固定电阻是直线；灯丝是曲线（越热越难走）；二极管是“单行道”。
- **Power and energy**: `P = IV` is "energy used per second"; `E = IVt` is "total energy used"; kWh is the unit used on electricity bills.
- **电功率/电能**：`P = IV` 是“每秒用多少能量”；`E = IVt` 是“总共用多少”；kWh 是电费单位。
- **Safety**: a fuse is a "safety valve" that melts first when the current is too large; the earth wire is an "escape route" for fault current; switches and fuses go on the live wire.
- **安全**：保险丝是“安全阀”，电流过大先熔断；地线是“漏电逃生通道”；开关/保险丝接火线。
- **Electromagnetic induction**: moving a magnet in or out of a coil makes the galvanometer deflect; you need cutting of field lines or a changing flux.
- **电磁感应**：磁铁进出线圈 → 检流计偏转；必须“切割磁感线/磁通变化”才有感应。
- **Left/right-hand rules**: left hand = motor (force); right hand = generator (induced current).
- **左右手定则**：左手 = 电动机（受力）；右手 = 发电机（感应电流）。
- **Transformers**: each turn has the same voltage, so the turns ratio equals the voltage ratio; step-up increases voltage and decreases current; high-voltage transmission reduces `I²R` losses.
- **变压器**：每匝电压相同，匝数比 = 电压比；升压降电流；高压输电减少 `I²R` 线路损耗。

![左右手定则](images/topic4_hand_rules.png)

> Figure: Fleming's left-hand rule is used for the force on a motor; the right-hand rule is used for the induced current in a generator.
> 图：左手定则用于电动机受力；右手定则用于发电机感应电流。
> 注：图为示意。B、I、F（或 v）两两垂直；斜箭头表示垂直于纸面的方向。

---

## Part 2.6: IGCSE 例题 + Mark Scheme（先做，再看答案）

> 🧪 下面所有题目都是 **IGCSE 0625 风格自编题**，用来练“怎么把知识写成得分点”，不是官方真题。
>
> **使用方式：** 先盖住答案，自己写；再对照 mark scheme 给自己打分；最后看“IGCSE 易错提醒”。
>
> **顺序：** 例题按**考纲编号**排列，不是学习顺序。学完一节，用下面的索引找对应例题。
>
> **评分总则：**
> - 1 个有效得分点 = 1 分；解释题通常按关键词给分。
> - 计算题：公式/方法 **M1**，代入或正确计算 **M1**，最终答案与单位 **A1**。
> - 答案对了但没写公式，有时仍可得 A1；但写公式更稳。
> - 单位错误、方向写反、把 e.m.f. 和 p.d. 混淆，都是 IGCSE 高频失分点。
> - `ecf`：前一步算错，后面用错误数值但方法正确，仍可能得分。

**例题索引（按考点找题）：**

| 考点 | 对应例题 |
|---|---|
| 4.1 磁性材料 | 例题 1 |
| 4.2.1 电荷 | 例题 2、3 |
| 4.2.2 电流 | 例题 4 |
| 4.2.3 e.m.f. 与 p.d. | 例题 5 |
| 4.2.4 电阻与 I–V 图 | 例题 6 |
| 4.2.5 电功率与电能 | 例题 7 |
| 4.3.1 电路图与元件 | —（本版暂无对应例题）|
| 4.3.2 串联与并联 | 例题 8 |
| 4.3.3 分压器与传感器 | 例题 9 |
| 4.4 用电安全 | 例题 10 |
| 4.5.1 电磁感应 | 例题 11 |
| 4.5.2 交流发电机 | 例题 12 |
| 4.5.3 电流的磁场 | 例题 13 |
| 4.5.4 磁场对通电导体的力 | 例题 14 |
| 4.5.5 直流电动机 | 例题 15 |
| 4.5.6 变压器与高压输电 | 例题 16 |

### 例题 1｜4.1 磁性材料 [3 marks]

**题目 / Question：** A student has soft iron and steel. Explain why soft iron is used for the core of an electromagnet, but steel is used to make a permanent magnet.

**中文对照 / Chinese：**
- 题意：软铁和钢各适合做什么磁铁，并解释原因。
- 答案要点：软铁易磁化、易退磁，断电后失去磁性；钢难退磁、能保留磁性，适合做永磁体。

**参考答案 / Model answer：**
Soft iron is **easily magnetised**, so it becomes a strong electromagnet when current flows. It is also **easily demagnetised**, so it loses its magnetism when the current is switched off. Steel is **hard to demagnetise**, so it **retains its magnetism** and makes a permanent magnet.

**Mark scheme / 评分标准：**

| Mark | 得分点 / Mark-scheme point |
|---|---|
| B1 | soft iron is easily magnetised / becomes magnetised when current flows |
| B1 | soft iron is easily demagnetised / loses magnetism when current stops |
| B1 | steel retains its magnetism / is hard to demagnetise / is suitable for a permanent magnet |

**IGCSE 易错提醒 / Trap：** 不要写“soft iron is a permanent magnet”。软铁是**暂时磁铁**；钢才是永久磁铁材料。

---

### 例题 2｜4.2.1 摩擦起电 [4 marks]

**题目 / Question：** A plastic rod is rubbed with a dry cloth. The rod becomes negatively charged. Explain what happens, using the idea of electrons.

**中文对照 / Chinese：**
- 题意：塑料棒与干布摩擦后带负电，用电子转移解释。
- 答案要点：电子从布转移到塑料棒；棒得电子带负电，布失电子带正电；两者带等量异种电荷。

**参考答案 / Model answer：**
When the rod and cloth are rubbed, **electrons are transferred** from the cloth to the rod. The rod **gains electrons**, so it becomes **negatively charged**. The cloth **loses electrons**, so it becomes **positively charged**. The two charges are **equal and opposite** because charge is conserved.

**Mark scheme / 评分标准：**

| Mark | 得分点 / Mark-scheme point |
|---|---|
| B1 | friction transfers electrons from one object to the other |
| B1 | rod gains electrons → negatively charged |
| B1 | cloth loses electrons → positively charged |
| B1 | charges are equal and opposite / total charge is conserved / protons do not move |

**IGCSE 易错提醒 / Trap：** 摩擦起电转移的是**电子**，不是质子；也不是“产生了电荷”。

---

### 例题 3｜4.2.1 电场线 [2 marks]

**题目 / Question：** Two parallel metal plates are connected to a d.c. supply. Describe the electric field between the plates, including its direction.

**中文对照 / Chinese：**
- 题意：描述平行金属板之间的电场及方向。
- 答案要点：匀强电场；电场线是平行、等距的直线；方向从正极板指向负极板。

**参考答案 / Model answer：**
The field is **uniform**: the field lines are **straight, parallel and equally spaced**. The field direction is from the **positive plate to the negative plate**.

**Mark scheme / 评分标准：**

| Mark | 得分点 / Mark-scheme point |
|---|---|
| B1 | uniform field / straight parallel equally spaced field lines |
| B1 | direction from positive plate to negative plate |

**IGCSE 易错提醒 / Trap：** 电场方向是**正电荷受力方向**，所以从正极板指向负极板。

---

### 例题 4｜4.2.2 电流与电荷 [4 marks]

**题目 / Question：** A current of 0.50 A flows through a wire for 2.0 minutes.
(a) Calculate the charge that passes a point in the wire.
(b) State the direction of conventional current in the external circuit.

**中文对照 / Chinese：**
- 题意：0.50 A 电流持续 2.0 分钟，求通过的电荷量，并说明外电路中规定电流方向。
- 答案要点：Q = It = 0.50 × 120 = 60 C；规定电流从电源正极经外电路到负极。

**参考答案 / Model answer：**
(a) `Q = I t = 0.50 × (2.0 × 60) = 0.50 × 120 = 60 C`
(b) From the **positive terminal** of the supply, through the external circuit, to the **negative terminal**.

**Mark scheme / 评分标准：**

| Mark | 得分点 / Mark-scheme point |
|---|---|
| M1 | uses `Q = I t` |
| M1 | converts 2.0 min to 120 s |
| A1 | `Q = 60 C` (unit required) |
| B1 | conventional current: positive terminal → external circuit → negative terminal |

**IGCSE 易错提醒 / Trap：** 金属中电子实际从负极流向正极，但**规定电流方向**从正极到负极；两个方向相反。

---

### 例题 5｜4.2.3 e.m.f. 与 p.d. [4 marks]

**题目 / Question：**
(a) Define electromotive force (e.m.f.).
(b) Define potential difference (p.d.).
(c) A 12 V battery transfers 3.0 C of charge around a circuit. Calculate the energy supplied by the battery.

**中文对照 / Chinese：**
- 题意：定义 e.m.f. 和 p.d.；12 V 电池转移 3.0 C 电荷，求电池提供的能量。
- 答案要点：e.m.f. = 电源对单位电荷沿完整回路所做的功；p.d. = 单位电荷通过元件时所做的功；W = QV = 36 J。

**参考答案 / Model answer：**
(a) The **work done by the source per unit charge** in moving charge around a **complete circuit**.
(b) The **work done per unit charge** as charge passes through a **component**.
(c) `W = Q V = 3.0 × 12 = 36 J`

**Mark scheme / 评分标准：**

| Mark | 得分点 / Mark-scheme point |
|---|---|
| B1 | e.m.f. = work done (by source) per unit charge around a complete circuit |
| B1 | p.d. = work done per unit charge through a component |
| M1 | uses `W = Q V` (or `V = W/Q`) |
| A1 | `36 J` (unit required) |

**IGCSE 易错提醒 / Trap：** 两者单位都是 V，但 e.m.f. 对应**电源/整个回路**，p.d. 对应**某个元件**。

---

### 例题 6｜4.2.4 电阻与 I–V 图像 [9 marks]

**题目 / Question：** A student obtains these readings for a fixed resistor.

| V / V | 1.0 | 2.0 | 3.0 | 4.0 |
|---|---|---|---|---|
| I / A | 0.20 | 0.40 | 0.60 | 0.80 |

(a) Calculate the resistance of the resistor. [2]
(b) Describe the shape of the I–V graph for this resistor. [2]
(c) The resistor is replaced by a filament lamp. Explain why the I–V graph for the lamp is curved. [2]
(d) A uniform wire of resistance 8.0 Ω is folded in half, and the two halves are connected in parallel. Calculate the resistance of the folded wire. [3]

**中文对照 / Chinese：**
- 题意：由 I–V 数据求电阻；描述电阻的 I–V 图形；解释灯丝 I–V 曲线为什么弯曲；(d) 用 `R ∝ L` 与 `R ∝ 1/A` 求对折后的电阻。
- 答案要点：R = V/I = 5.0 Ω；固定电阻的 I–V 图为过原点直线，体现欧姆行为；灯丝温度升高使电阻增大，所以曲线弯曲；(d) 长度减半 → 每半 4.0 Ω，两段并联 → 2.0 Ω。

**参考答案 / Model answer：**
(a) `R = V/I = 1.0/0.20 = 5.0 Ω` (using any pair gives 5.0 Ω).
(b) A **straight line through the origin**; the resistance is constant, so the resistor is **ohmic**.
(c) As the current increases, the filament’s **temperature increases**, so its **resistance increases**. Therefore `V/I` is not constant and the graph curves.
(d) Folding halves the length, so each half has `R = 8.0/2 = 4.0 Ω` (`R ∝ L`). The two halves in parallel: `1/R = 1/4.0 + 1/4.0 = 1/2`, so `R = 2.0 Ω`. (Equivalent route: folding doubles the cross-sectional area, so `R ∝ 1/A` gives the same answer.)

**Mark scheme / 评分标准：**

| Mark | 得分点 / Mark-scheme point |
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

**IGCSE 易错提醒 / Trap：** 欧姆定律只适用于**温度不变**的金属导体。灯丝发热后电阻变大，是**非欧姆**元件。

---

### 例题 7｜4.2.5 电功率、电能与电费 [8 marks]

**题目 / Question：** An electric kettle has a power rating of 2.0 kW at 230 V. It is used for 3.0 minutes.
(a) Calculate the current in the kettle. [2]
(b) A fuse is chosen from 3 A, 5 A and 13 A. Which fuse is most suitable? Give a reason. [2]
(c) Calculate the energy used in joules. [2]
(d) Calculate the energy used in kWh and the cost at ¥0.50 per kWh. [2]

**中文对照 / Chinese：**
- 题意：2.0 kW、230 V 电水壶工作 3.0 min，求电流、合适保险丝、电能和电费。
- 答案要点：I = P/V = 8.7 A；选 13 A 保险丝；E = Pt = 3.6 × 10^5 J；即 0.10 kWh，费用 ¥0.05。

**参考答案 / Model answer：**
(a) `I = P/V = 2000/230 = 8.7 A`
(b) **13 A**, because it is the smallest standard fuse rating **greater than** the normal current of 8.7 A.
(c) `E = P t = 2000 × (3.0 × 60) = 3.6 × 10^5 J`
(d) `E = 3.6 × 10^5 / 3.6 × 10^6 = 0.10 kWh`; cost `= 0.10 × 0.50 = ¥0.05`.

**Mark scheme / 评分标准：**

| Mark | 得分点 / Mark-scheme point |
|---|---|
| M1 | uses `I = P/V` |
| A1 | `8.7 A` (accept 8.70 A) |
| B1 | 13 A (the smallest standard rating above 8.7 A) |
| B1 | the 3 A and 5 A fuses **would melt** in normal use, so they are unsuitable |
| M1 | uses `E = P t` and converts minutes to seconds |
| A1 | `3.6 × 10^5 J` |
| B1 | `0.10 kWh` |
| A1 | `¥0.05`（必须带币种）|

**IGCSE 易错提醒 / Trap：** kWh 计算中功率用 **kW**、时间用 **h**；焦耳计算中功率用 **W**、时间用 **s**。不要混用。

---

### 例题 8｜4.3.2 串联与并联 [9 marks]

**题目 / Question：** A 6.0 V battery is connected to a 4.0 Ω resistor `R₁` and a 6.0 Ω resistor `R₂`.
(a) The resistors are connected in series. Calculate the total resistance, the current, and the p.d. across each resistor.
(b) The resistors are connected in parallel. Calculate the total resistance, the total current, and the current in each branch.

**中文对照 / Chinese：**
- 题意：6.0 V 电源接 4.0 Ω 和 6.0 Ω 电阻，分别求串联与并联时的总电阻、电流和电压/支路电流。
- 答案要点：串联：10 Ω、0.60 A、2.4 V 和 3.6 V；并联：2.4 Ω、2.5 A、支路电流 1.5 A 和 1.0 A。

**参考答案 / Model answer：**
(a) Series:
`R_total = 4.0 + 6.0 = 10 Ω`; `I = V/R = 6.0/10 = 0.60 A`;
`V₁ = I R₁ = 0.60 × 4.0 = 2.4 V`; `V₂ = 0.60 × 6.0 = 3.6 V`.
(b) Parallel:
`1/R_total = 1/4.0 + 1/6.0 = 5/12`, so `R_total = 2.4 Ω`;
`I_total = 6.0/2.4 = 2.5 A`;
branch currents: `I₁ = 6.0/4.0 = 1.5 A`, `I₂ = 6.0/6.0 = 1.0 A`.

**Mark scheme / 评分标准：**

| Mark | 得分点 / Mark-scheme point |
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

**IGCSE 易错提醒 / Trap：** 串联**电流相同、电压分配**；并联**电压相同、电流分配**。并联总电阻必须**小于任一支路电阻**。

---

### 例题 9｜4.3.3 分压器与传感器 [5 marks]

**题目 / Question：** A 12 V supply is connected across a fixed 200 Ω resistor `R₁` in series with a 100 Ω resistor `R₂`. The output voltage `V_out` is taken across `R₂`.
(a) Calculate `V_out`. [3]
(b) `R₂` is replaced by an NTC thermistor. The temperature increases. State and explain what happens to `V_out`. [2]

**中文对照 / Chinese：**
- 题意：12 V 分压器中 R₁=200 Ω、R₂=100 Ω，求 R₂ 两端电压；将 R₂ 换成 NTC 并升温，输出如何变化？
- 答案要点：V_out = 12 × 100/300 = 4.0 V；NTC 升温电阻减小，分得电压减小，所以 V_out 减小。

**参考答案 / Model answer：**
(a) `V_out = 12 × 100/(200 + 100) = 12 × 100/300 = 4.0 V`.
(b) The thermistor’s resistance **decreases** when temperature increases, so it takes a **smaller share** of the supply p.d.; therefore `V_out` **decreases**.

**Mark scheme / 评分标准：**

| Mark | 得分点 / Mark-scheme point |
|---|---|
| M1 | uses potential-divider ratio `V₂ = V_supply × R₂/(R₁ + R₂)` |
| M1 | substitutes `12 × 100/(200 + 100)` |
| A1 | `4.0 V` |
| B1 | NTC resistance decreases as temperature increases |
| B1 | smaller resistance → smaller share of p.d. → `V_out` decreases |

**IGCSE 易错提醒 / Trap：** 分压比跟**电阻比**走，不是“谁离电源近谁电压大”。接上负载后输出还会变化（考纲只要求基本分压计算）。

---

### 例题 10｜4.4 用电安全 [5 marks]

**题目 / Question：** A metal-cased electric kettle is connected to the mains. Explain how the fuse and the earth wire protect the user if the live wire touches the metal case.

**中文对照 / Chinese：**
- 题意：火线碰到金属外壳时，解释保险丝和地线如何保护用户。
- 答案要点：保险丝接在火线，故障产生大电流使其熔断并断开火线；地线接金属外壳，提供低阻入地通路，使外壳保持地电势并让保险丝熔断。

**参考答案 / Model answer：**
The **fuse is in the live wire**. A fault causes a **large current**, so the fuse **melts and breaks the circuit**, disconnecting the live wire. The **earth wire is connected to the metal case** and provides a **low-resistance path to earth**, so a large current flows and the fuse melts. The case is kept at earth potential, so the user does not receive a shock.

**Mark scheme / 评分标准：**

| Mark | 得分点 / Mark-scheme point |
|---|---|
| B1 | fuse connected in the live wire |
| B1 | fault causes a large current |
| B1 | fuse melts / breaks circuit / disconnects live wire |
| B1 | earth wire connected to metal case and provides low-resistance path to earth |
| B1 | large fault current blows fuse / case stays at earth potential / user protected from shock |

**IGCSE 易错提醒 / Trap：** 开关和保险丝都要接在 **live wire**；地线正常工作时**不承载电流**，只在故障时保护。

---

### 例题 11｜4.5.1 电磁感应 [5 marks]

**题目 / Question：** A magnet is pushed into a coil connected to a galvanometer. The galvanometer deflects. Explain why a current is induced, and state two ways to increase the deflection.

**中文对照 / Chinese：**
- 题意：磁铁插入线圈使检流计偏转，解释原因并说出两种增大偏转的方法。
- 答案要点：穿过线圈的磁通量变化，产生感应 e.m.f.；闭合回路产生感应电流；更快移动、更强磁铁、更多匝数或更大面积可增大偏转。

**参考答案 / Model answer：**
As the magnet moves, the **magnetic field through the coil changes** (the coil cuts field lines). This induces an **e.m.f.** in the coil. Because the circuit is closed, an **induced current** flows. To increase the deflection: move the magnet **faster**; use a **stronger magnet**; use **more turns** in the coil.

**Mark scheme / 评分标准：**

| Mark | 得分点 / Mark-scheme point |
|---|---|
| B1 | magnetic field through the coil changes / coil cuts magnetic field lines |
| B1 | an e.m.f. is induced |
| B1 | closed circuit → induced current flows |
| B1 | faster movement / stronger magnet |
| B1 | more turns on the coil / larger area of coil |

**IGCSE 易错提醒 / Trap：** 磁铁**停在**线圈里不动时，磁场不变化，**没有**感应电流。必须是“变化/切割”。

---

### 例题 12｜4.5.2 交流发电机 [4 marks]

**题目 / Question：** A coil rotates between the poles of a magnet.
(a) State the position of the coil when the induced e.m.f. is maximum, and explain why. [2]
(b) The slip rings are replaced by a split-ring commutator. State what kind of output is produced. [2]

**中文对照 / Chinese：**
- 题意：线圈在磁场中转动：何时感应 e.m.f. 最大并解释；若用换向器代替滑环，输出什么？
- 答案要点：线圈平面平行于磁场时最大，因为切割磁感线最快；换向器输出方向不变的脉动直流电（d.c.）。

**参考答案 / Model answer：**
(a) The e.m.f. is maximum when the **plane of the coil is parallel to the magnetic field**, because the sides of the coil are **cutting the field lines at the greatest rate** (the rate of change of magnetic flux is greatest).
(b) A **direct current (d.c.)** is produced: the commutator reverses the connections every half-turn, so the current in the external circuit stays in **one direction** (though it is not steady).

**Mark scheme / 评分标准：**

| Mark | 得分点 / Mark-scheme point |
|---|---|
| B1 | maximum when coil plane is parallel to the field |
| B1 | because the sides cut field lines at the greatest rate / flux changes fastest |
| B1 | split-ring commutator produces d.c. |
| B1 | current in external circuit stays in one direction / reverses every half-turn internally |

**IGCSE 易错提醒 / Trap：** **滑环 → a.c.**；**换向器 → d.c.**。线圈平面**垂直**磁场时，磁通量最大，但瞬时变化率为零，所以 e.m.f. 为零。

---

### 例题 13｜4.5.3 电流的磁场 [4 marks]

**题目 / Question：** Describe the magnetic field produced by (a) a long straight current-carrying wire and (b) a solenoid. State the rule used to find the direction.

**中文对照 / Chinese：**
- 题意：描述直导线和螺线管的磁场，并说明判断方向的定则。
- 答案要点：直导线：同心圆磁场，右手螺旋定则；螺线管：内部强而均匀、外部像条形磁铁，右手螺旋定则判断 N 极。

**参考答案 / Model answer：**
(a) Around a straight wire, the field lines are **concentric circles** centred on the wire. The direction is given by the **right-hand grip rule**: thumb = current, fingers = field.
(b) Inside a solenoid the field is **strong and fairly uniform**, along the axis; outside it is like the field of a **bar magnet**. The **N pole** is found with the right-hand grip rule: fingers = current, thumb = N pole.

**Mark scheme / 评分标准：**

| Mark | 得分点 / Mark-scheme point |
|---|---|
| B1 | straight wire: concentric circles around the wire |
| B1 | right-hand grip rule / thumb current, fingers field |
| B1 | solenoid inside: strong, uniform, along axis; outside: like a bar magnet |
| B1 | polarity/field direction by right-hand grip rule (fingers current, thumb N) |

**IGCSE 易错提醒 / Trap：** 直导线的磁场是**一圈一圈的同心圆**，不是从 N 到 S 的直线；螺线管内部磁场方向和外侧外部磁场相反（磁感线闭合）。

---

### 例题 14｜4.5.4 磁场对通电导体的力 [4 marks]

**题目 / Question：** A straight wire is placed between the poles of a magnet. The magnetic field is uniform and points **into the page**. The conventional current in the wire is **to the right**.
(a) State the direction of the force on the wire. [1]
(b) The current is reversed. State the new direction of the force. [1]
(c) The magnetic field is reversed instead, while the current stays to the right. State the new direction of the force. [1]
(d) The wire is turned so that it is parallel to the magnetic field. State the magnitude of the force now. [1]

**中文对照 / Chinese：**
- 题意：直导线置于磁极之间，磁场垂直纸面向里，常规电流向右。判断受力方向；分别反转电流、反转磁场后的方向；导线与磁场平行时的受力大小。
- 答案要点：受力向上；反转电流后向下；反转磁场后向下；平行时为零。

**参考答案 / Model answer：**
(a) **Upwards** (towards the top of the page).
(b) **Downwards**.
(c) **Downwards**.
(d) **Zero**.

**Mark scheme / 评分标准：**

| Mark | 得分点 / Mark-scheme point |
|---|---|
| B1 | force upwards / 受力向上 |
| B1 | force downwards after reversing the current / 反转电流后向下 |
| B1 | force downwards after reversing the field / 反转磁场后向下 |
| B1 | zero when parallel / 平行时为零 |

**IGCSE 易错提醒 / Trap：** 电流和磁场**同时**反转，受力方向不变；导线与磁场**平行**时受力为零，不是最大。

---

### 例题 15｜4.5.5 直流电动机 [4 marks]

**题目 / Question：** A simple d.c. motor has a coil in a magnetic field.
(a) State two ways to increase the turning effect on the coil. [2]
(b) Explain the function of the split-ring commutator. [2]

**中文对照 / Chinese：**
- 题意：说出两种增强电动机转矩的方法，并解释换向器的作用。
- 答案要点：更多匝数、更大电流、更强磁场（任两种）；换向器每半圈改变线圈中电流方向，使线圈持续同向转动。

**参考答案 / Model answer：**
(a) Use **more turns** on the coil; increase the **current**; use a **stronger magnetic field**. (Any two.)
(b) The commutator **reverses the current in the coil every half-turn**. This reverses the direction of the force on each side of the coil, so the coil continues to rotate in the **same direction** instead of oscillating.

**Mark scheme / 评分标准：**

| Mark | 得分点 / Mark-scheme point |
|---|---|
| B1 | more turns / larger current / stronger magnetic field (any one) |
| B1 | a second correct factor from the same list |
| B1 | commutator reverses current in the coil every half-turn |
| B1 | force reverses → coil keeps rotating in same direction |

**IGCSE 易错提醒 / Trap：** 换向器改变的是**线圈中的电流方向**，不是磁场方向；没有换向器，线圈会在平衡位置附近来回摆动。

---

### 例题 16｜4.5.6 变压器与高压输电 [8 marks]

**题目 / Question：** A transformer has 1000 turns on the primary coil and 50 turns on the secondary coil. The primary is connected to a 240 V a.c. supply. (UK mains may be quoted as 230 V or 240 V in Cambridge questions; use the value given.)
(a) Calculate the secondary voltage. [2]
(b) The current in the secondary coil is 2.0 A. Calculate the current in the primary coil, assuming an ideal transformer. [2]
(c) Explain why the transformer does not work with a d.c. supply. [2]
(d) Explain why electricity is transmitted at high voltage. [2]

**中文对照 / Chinese：**
- 题意：1000 匝原线圈、50 匝副线圈、240 V 交流输入，求副电压；副电流 2.0 A 求原电流；解释直流不工作和高压输电优点。
- 注：剑桥真题中市电有 230 V 与 240 V 两种，按题目给的数值计算。
- 答案要点：Vs = 240 × 50/1000 = 12 V；理想时 Ip = 0.10 A；直流磁通不变，无感应 e.m.f.；高压同功率下电流更小，减少 I²R 线路损耗。

**参考答案 / Model answer：**
(a) `V_s = V_p × N_s/N_p = 240 × 50/1000 = 12 V`.
(b) Ideal: `I_p V_p = I_s V_s`, so `I_p = (2.0 × 12)/240 = 0.10 A`.
(c) With d.c. the current is constant, so the **magnetic flux in the core is constant**. There is **no changing flux**, so no e.m.f. is induced in the secondary.
(d) For the same transmitted power, a higher voltage means a **smaller current** (`P = IV`). Cable heating loss is `P = I²R`, so a smaller current gives **less energy wasted as heat**.

**Mark scheme / 评分标准：**

| Mark | 得分点 / Mark-scheme point |
|---|---|
| M1 | uses `V_p/V_s = N_p/N_s` |
| A1 | `12 V` |
| M1 | uses `I_p V_p = I_s V_s` (or power equality) |
| A1 | `0.10 A` |
| B1 | d.c. gives constant current / constant magnetic flux |
| B1 | no changing flux → no induced e.m.f. in secondary |
| B1 | higher voltage → smaller current for same power |
| B1 | smaller current → less `I²R` heating loss in cables |

**IGCSE 易错提醒 / Trap：** 变压器**只改变交流电压，不改变频率**；升压时电流变小，理想情况下功率不变。铁芯用**软铁**，不是钢。

---

## Part 2.7 知识连接：把 Topic 4 串成一张网

> 🎯 IGCSE 题目很少只考一个孤立知识点。下面这些连接，就是 Paper 2 选择题和 Paper 4 解释题最常“串联”的地方。

### 2.7.1 Topic 4 内部的因果链

| From 起点 | Through 经过 | To 终点 | 中文连接 | English connection |
|---|---|---|---|---|
| 4.1 磁铁 / 磁场 | 电流产生磁场 | 4.5.3 电磁铁 | 电磁铁 = 4.1 的磁场 + 4.2.2 的电流 | electromagnet = 4.1 field + 4.2.2 current |
| 4.2.1 电荷 | 电荷定向移动 | 4.2.2 电流 | 电流就是每秒通过某点的电荷量 | current is the rate of flow of charge |
| 4.2.2 电流 | `I = Q/t` | 4.2.5 电能 | 电荷量 × 电压 = 能量；再除以时间 = 功率 | charge × voltage = energy; energy / time = power |
| 4.2.2 电流 + 4.2.3 电压 | `R = V/I` | 4.2.4 电阻 | 电压与电流之比定义电阻 | voltage and current together define resistance |
| 4.2.4 电阻 | 串联/并联组合 | 4.3.2 电路 | 电阻规则决定电流和电压分配 | resistance rules determine current and p.d. sharing |
| 4.2.4 电阻 | 温度/光强改变电阻 | 4.3.3 分压器 | 热敏电阻/LDR 把环境变化变成电压信号 | thermistor/LDR converts an environmental change into a voltage change |
| 4.2.5 功率 | `P = IV` | 4.4 保险丝 | 由功率和电压算电流，再选保险丝 | find current from power and voltage, then choose a fuse |
| 4.2.5 功率 | `P = I²R` | 4.5.6 高压输电 | 电流越小，电缆发热损耗越小 | smaller current → less cable heating |
| 4.5.3 电流生磁 | 磁场对电流的力 | 4.5.4 + 4.5.5 电动机 | 电动机 = 电流 + 磁场 + 换向器 | motor = current + field + commutator |
| 4.5.1 磁生电 | 线圈转动 | 4.5.2 发电机 | 发电机 = 电磁感应 + 滑环 | generator = induction + slip rings |
| 4.5.1 磁生电 | 变化磁通穿过铁芯 | 4.5.6 变压器 | 变压器 = 互感 + 匝数比 | transformer = mutual induction + turns ratio |

### 2.7.2 跨 Topic 连接

| This Topic 本 Topic | Connects to 连接到 | 中文怎么连 | English link |
|---|---|---|---|
| 4.2.5 电功率 / 电能 | **Topic 2 热学** | 电流通过电阻 → 电能转内能 → 温度升高（焦耳热） | current through resistance → electrical to internal energy → temperature rise |
| 4.2.4 电阻与温度 | **Topic 2 热学** | 金属电阻随温度升高而增大；NTC 热敏电阻相反 | metal resistance increases with temperature; an NTC thermistor is the opposite |
| 4.5 电磁效应（A.2 电磁场） | **Topic 3 3.3 电磁波谱** | 变化的电场和磁场互相激发，形成电磁波；光也是电磁波 | changing E and B fields regenerate each other to form EM waves; light is an EM wave |
| 4.3 电路（电表使用） | **Topic 1 物理量与测量** | 选量程、读表、处理数据 | choose meter ranges, read meters and process data |
| 4.4 用电安全（保险丝选型） | **Topic 1 能量、功与功率** | 由 `P = IV` 算电流，再选保险丝 | find current from `P = IV`, then choose a fuse |

### 2.7.3 用一个电水壶串完整章

把下面这条故事读懂，Topic 4 的主干就通了：

1. **电荷**在电源两端被分开，电源提供 **e.m.f.**。
2. 接通后，**电流**通过加热丝；电流大小 `I = P/V`。
3. 加热丝有**电阻** `R`，电能转化为内能，功率 `P = IV = I²R`。
4. 使用时间 `t`，消耗电能 `E = Pt`；电费按 `kWh` 算。
5. 如果电流过大，**保险丝**（接在 live wire）熔断；金属外壳接 **earth**，防止漏电触电。
6. 发电厂端用**变压器**升压输电，因为 `P = I²R` 告诉我们：电流越小，线路损耗越少。

### 2.7.4 IGCSE 最爱考的“对比”

| Confusion 容易混 | 正确区分 | English distinction |
|---|---|---|
| **e.m.f. vs p.d.** | 都是“每单位电荷的能量”；e.m.f. 是电源给的，p.d. 是元件用掉的 | e.m.f. is supplied by the source; p.d. is transferred in a component |
| **motor effect vs generator effect** | 通电导体在磁场中**受力** = motor；导体**切割磁感线/磁通变化** = generator | current-carrying conductor feels a force = motor; cutting field lines/changing flux = generator |
| **左手定则 vs 右手定则** | 左手 = 电动机/受力；右手 = 发电机/感应电流 | left hand = motor/force; right hand = generator/induced current |
| **滑环 vs 换向器** | 滑环 = a.c. 发电机；换向器 = d.c. 电动机 | slip rings = a.c. generator; split-ring commutator = d.c. motor |
| **串联 vs 并联** | 串联：I 相同、V 分配；并联：V 相同、I 分配 | series: same I, p.d.s add; parallel: same V, currents add |
| **保险丝 vs 地线** | 保险丝防**过流**；地线防**漏电触电** | fuse protects against excess current; earth wire protects against electric shock |
| **热敏电阻 vs LDR** | 温度升高 → NTC 电阻降；光照增强 → LDR 电阻降 | temperature ↑ → NTC resistance ↓; light ↑ → LDR resistance ↓ |
| **升压 vs 降压** | 升压：`N_s > N_p`，V 升、I 降；降压相反 | step-up: `N_s > N_p`, V ↑, I ↓; step-down is the reverse |

---

## Part 3: 必背公式（Equations and Constants）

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

| 名称（说明） | 公式 | 单位 |
|---|---|---|
| 电流 | `I = Q / t` | A、C、s |
| e.m.f. | `E = W / Q` | V、J、C |
| p.d. | `V = W / Q` | V、J、C |
| 电阻定义（始终成立） | `R = V / I` | Ω、V、A |
| 欧姆定律（恒温金属导体） | `I ∝ V`（即 `V = I R`，R 恒定） | A、V、Ω |
| 电功率 | `P = I V` | W、A、V |
| 电能 | `E = I V t` | J、A、V、s |
| 由功率算电能 | `E = P t` | J、W、s |
| 电阻功率 (由 `P=IV`、`V=IR` 推出) | `P = I² R` | W、A、Ω |
| 电阻功率（电压形式） (由 `P=IV`、`I=V/R` 推出) | `P = V² / R` | W、V、Ω |
| 千瓦时 | `1 kWh = 3.6 × 10⁶ J` | kWh、J |
| 串联电阻 | `R = R₁ + R₂ + …` | Ω |
| 并联电阻（两个） | `1/R = 1/R₁ + 1/R₂` | Ω |
| 分压器 | `R₁ / R₂ = V₁ / V₂` | — |
| 变压器电压比 | `V_p / V_s = N_p / N_s` | V、匝 |
| 理想变压器 | `I_p V_p = I_s V_s` | A、V |
| 线路损耗 | `P = I² R` | W、A、Ω |

> ⚠️ **符号提醒：** `E` = e.m.f.（`E = W/Q`）、电能（`E = IVt`）或电场强度（`E = F/Q`，不考）。

### 3.1 公式怎么选（先看题目给了什么）

| 题目给你…… | 先想这个公式 | 注意 |
|---|---|---|
| 电流 I 和时间 t | `Q = I t` | 时间换成秒 |
| 电压 V 和电荷 Q | `W = Q V` | 算的是能量（J） |
| 电压 V 和电流 I | `R = V/I` | 只对题目给出的那个元件 |
| 电压 V、电流 I、时间 t | `E = I V t` | 也可以先算 `P = IV` 再乘 t |
| 功率 P 和时间 t | `E = P t` | kWh 用 kW 和 h；J 用 W 和 s |
| 电流 I 和电阻 R | `P = I²R` | 常考“电缆发热损耗” |
| 电压 V 和电阻 R | `P = V²/R` | V 必须是该电阻两端的电压 |
| 串联电路 | `I` 相同；`V` 相加；`R` 相加 | 先求总电阻通常最方便 |
| 并联电路 | `V` 相同；`I` 相加；`1/R` 相加 | 总电阻一定小于任一支路 |
| 分压器 | `V₁/V₂ = R₁/R₂` | 电压比 = 电阻比 |
| 变压器 | `Vp/Vs = Np/Ns` | 只适用于交流 |
| 理想变压器 | `IpVp = IsVs` | 输入功率 = 输出功率 |

### 3.2 单位换算速查

| 换算 | 关系 |
|---|---|
| 时间 | `1 min = 60 s`；`1 h = 3600 s` |
| 功率 | `1 kW = 1000 W` |
| 电能 | `1 kWh = 3.6 × 10⁶ J` |
| 电流 | `1 mA = 1 × 10⁻³ A` |
| 电荷 | `1 μC = 1 × 10⁻⁶ C` |
| 电压 | `1 mV = 1 × 10⁻³ V` |

> ⚠️ IGCSE 计算题最常见的丢分原因不是不会公式，而是：**min 没换成 s、kW 没换成 W、答案没写单位**。

---

## Part 4: 高频易错点速查（Common Traps）

- Only **electrons** are transferred during friction; protons stay in the nucleus.
- 摩擦起电只有**电子**转移，质子留在原子核里。
- Conventional current runs from **+ to −**; electrons drift from **− to +**.
- 规定电流方向是**+→−**；电子漂移方向是**−→+**。
- Electrons drift at only about **0.1 mm/s** — the energy is carried by the electromagnetic field, not by electrons racing along the wire.
- 电子定向漂移只有约 **0.1 mm/s**——能量由电磁场传递，不是电子沿着导线飞奔。
- Ammeter in **series**; voltmeter in **parallel**.
- 电流表**串联**；电压表**并联**。
- e.m.f. and p.d. are both work per unit charge, but e.m.f. is the energy **given** to the charge by the source and p.d. is the energy **transferred from** the charge in a component.
- e.m.f. 与 p.d. 都是“每单位电荷的功”，但 e.m.f. 是电源**给**电荷的能量，p.d. 是电荷在元件上**交出**的能量。
- Filament lamps and diodes are **non-ohmic**: their I–V graphs are not straight lines through the origin.
- 灯丝和二极管是**非欧姆**元件：I–V 不是过原点的直线。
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
- An ideal **step-up** transformer raises the voltage and **reduces** the current (`Vp Ip = Vs Is`).
- 理想**升压**变压器：电压升、电流降（`Vp Ip = Vs Is`）。
- **a.c. generators** use **slip rings**; a d.c. motor uses a **split-ring commutator**.
- **交流发电机**用**滑环**；直流电动机用**换向器（split-ring commutator）**。
- The **left-hand** rule gives the force on a current-carrying conductor; the **right-hand** rule gives the direction of an induced current.
- **左手**定则给出通电导体**受力**方向；**右手**定则给出**感应电流**方向。
- An e.m.f. is induced only when the conductor **cuts field lines** or the **flux through the circuit changes** — a steady field induces nothing.
- 只有导体**切割磁感线**或**回路磁通量发生变化**时才产生感应电动势——稳恒磁场不产生。

---

## Part 5: Paper 4 答题模板（IGCSE Answer Templates）

> 🎯 Paper 4 是结构化题，评分按**得分点**给分。下面模板的作用不是让你死背整段，而是提醒你：**这类题必须出现哪些关键词**。
>
> **写解释题的万能结构：** `because … → so … → therefore …`
>
> **写计算题的万能结构：** `formula → substitution → answer → unit`

### 5.1 定义与解释题模板

| 题型 | English template（考试可写） | 中文理解 | 必含关键词 |
|---|---|---|---|
| **Define e.m.f.** | The e.m.f. is the **work done by the source per unit charge** in moving charge around a **complete circuit**. | 电源对单位电荷沿完整回路所做的功 | work done / per unit charge / complete circuit |
| **Define p.d.** | The p.d. is the **work done per unit charge** as charge passes through a **component**. | 单位电荷通过元件时所做的功 | work done / per unit charge / component |
| **Define electric current** | The electric current is the **charge passing a point per unit time** (`I = Q/t`). | 单位时间内通过某一点的电荷量 | charge / per unit time |
| **Define electric field** | An electric field is a **region in which an electric charge experiences a force**. | 电荷受到力的区域 | region / charge / force |
| **Define magnetic field** | A magnetic field is a **region in which a magnetic pole experiences a force**. | 磁极受到力的区域 | region / magnetic pole / force |
| **Charging by friction** | When two insulators are rubbed, **electrons are transferred** from one to the other. The object that **loses electrons** becomes **positive**; the one that **gains electrons** becomes **negative**. | 摩擦使电子转移；失电子带正电，得电子带负电 | electrons transferred / lose → positive / gain → negative |
| **Electric field direction** | The direction of the electric field is the direction of the **force on a positive charge** placed at that point. | 电场方向 = 正电荷受力方向 | force / positive charge |
| **Soft iron vs steel** | **Soft iron** is easily magnetised and demagnetised, so it is used for **electromagnet cores**. **Steel** retains its magnetism, so it is used for **permanent magnets**. | 软铁易磁化易退磁，做电磁铁芯；钢保磁，做永磁体 | easily magnetised/demagnetised / retains magnetism |
| **Ohm's law** | For a metallic conductor at **constant temperature**, the **current is proportional to the p.d.** | 温度不变时，金属导体中 I ∝ V | constant temperature / proportional |
| **Filament lamp curve** | As current increases, the filament’s **temperature increases**, so its **resistance increases**; therefore the I–V graph is **not a straight line**. | 电流增大 → 温度升高 → 电阻增大 → 图线弯曲 | temperature / resistance / not straight |
| **Series circuit** | In series, the **current is the same at every point** and the **p.d.s add** to give the supply p.d. | 串联电流相同，电压相加 | same current / p.d. sum |
| **Parallel circuit** | In parallel, the **p.d. across each branch is the same** and the **branch currents add** to give the total current. | 并联电压相同，电流相加 | same p.d. / currents add |
| **Parallel resistance** | The combined resistance is **less than either resistor** because there are **more paths** for the current. | 并联总电阻小于任一支路，因为通路更多 | less than either / more paths |
| **Potential divider** | The p.d. across each resistor is **proportional to its resistance**, so `R₁/R₂ = V₁/V₂`. | 电压按电阻比分配 | proportional to resistance |
| **Fuse and switch** | The fuse and switch are connected to the **live wire**, so the appliance is **isolated from the high potential** when switched off or when the fuse melts. | 保险丝/开关接火线，断开时用电器不带电 | live wire / isolated |
| **Earth wire** | The earth wire is connected to the **metal case** and provides a **low-resistance path to earth**, so a fault current is large and the fuse melts / the case stays at earth potential. | 地线把外壳接地，故障时大电流熔断保险丝/外壳保持地电势 | metal case / low-resistance path / earth |
| **Electromagnetic induction** | An e.m.f. is induced when a conductor **cuts magnetic field lines** or when the **magnetic flux through it changes**. | 切割磁感线或磁通变化时产生感应 e.m.f. | cuts field lines / flux changes |
| **Lenz's law** | The induced current **opposes the change** that causes it. | 感应电流阻碍引起它的变化 | opposes the change |
| **Motor effect** | A **current-carrying conductor in a magnetic field** experiences a **force**. | 通电导体在磁场中受力 | current-carrying / magnetic field / force |
| **Commutator** | The split-ring commutator **reverses the current in the coil every half-turn**, so the coil continues to rotate in the same direction. | 换向器每半圈改变线圈电流方向，使线圈持续同向转 | reverses current / every half-turn / same direction |
| **Transformer** | An **alternating current** in the primary produces a **changing magnetic flux** in the soft-iron core, which **induces an e.m.f.** in the secondary. | 原线圈交流 → 铁芯交变磁通 → 副线圈感应 e.m.f. | alternating / changing flux / induced e.m.f. |
| **High-voltage transmission** | For the same power, a higher voltage means a **smaller current**, so the heating loss `P = I²R` in the cables is **smaller**. | 同功率下高压小电流，电缆发热损耗小 | same power / smaller current / I²R |
| **Variable potential divider (action)** | The **sliding contact** divides the resistance track into two parts; moving it changes the ratio `R₁/R₂`, so the output p.d. changes continuously. | 滑动触点把滑轨分成两部分，移动触点改变 `R₁/R₂`，输出电压（p.d.）连续变化 | sliding contact / divides the track / ratio changes / V_out changes |

### 5.2 实验题模板（以测电阻为例）

**题目：** Describe an experiment to determine the resistance of a resistor.

**Model answer：**

1. Connect the **ammeter in series** with the resistor.
2. Connect the **voltmeter in parallel** across the resistor.
3. Use a **variable resistor** to change the current.
4. Record several pairs of **V and I**.
5. Calculate `R = V/I` for each pair and take an average, **or** plot a graph of V against I; the **gradient** is R.
6. Keep the current small / switch off between readings to **avoid heating**, because resistance changes with temperature.

**Mark scheme 关键词：**

| Mark | 得分点 |
|---|---|
| B1 | ammeter in series |
| B1 | voltmeter in parallel across resistor |
| B1 | variable resistor to obtain several readings |
| B1 | calculate `R = V/I` or use gradient of V–I graph |
| B1 | keep current small / avoid heating |

### 5.3 计算题书写模板

**Example:** Calculate the energy used by a 2.0 kW heater in 3.0 minutes.

```text
E = P t
  = 2000 W × (3.0 × 60) s
  = 3.6 × 10^5 J
```

**评分点：**

- 写公式：`E = Pt` → **M1**
- 单位换算：3.0 min = 180 s → **M1**
- 答案和单位：`3.6 × 10^5 J` → **A1**

> ⚠️ 只写答案不写过程，可能拿不到方法分；单位漏写可能被扣分。

### 5.4 IGCSE 不要这样写（高频扣分）

| ❌ 不要写 | ✅ 应该写 |
|---|---|
| “电被用完了” | “electrical energy is transferred to other forms” |
| “电压流过导线” | “current flows through the wire; p.d. is across the component” |
| “e.m.f. 是一种力” | “e.m.f. is work done per unit charge” |
| “摩擦产生了电荷” | “electrons are transferred; charge is conserved” |
| “变压器能改变直流电压” | “a transformer works only with alternating current” |
| “升压时电流也变大” | “step-up increases voltage and decreases current” |

### 5.5 Paper 4 自评清单

做完一道题，按下面顺序检查：

- [ ] 我回答了题目要求的 **command word** 吗？（state / describe / explain / calculate）
- [ ] 解释题有没有写出**物理原因**，而不是只写结果？
- [ ] 计算题有没有 **公式、代入、答案、单位**？
- [ ] 单位换算了吗？（min → s，kW → W，cm → m）
- [ ] 方向类题目有没有写清楚“from … to …”？
- [ ] 有没有把 **e.m.f. / p.d.**、**motor / generator**、**left hand / right hand** 搞混？
- [ ] 我的答案能不能直接对应 mark scheme 的得分点？

---

## Part 6: 关键词词汇表（Keyword Glossary）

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

| 关键词 | 定义 |
|---|---|
| **Magnetic pole**（磁极） | 磁铁上磁性最强的区域（N 极/S 极） |
| **Induced magnetism**（诱导磁性） | 磁性材料靠近磁铁后被磁化 |
| **Temporary magnet**（暂时磁铁） | 软铁制成，易磁化易退磁 |
| **Permanent magnet**（永久磁铁） | 钢制成，能长期保持磁性 |
| **Magnetic field**（磁场） | 磁极受到磁力的区域 |
| **Magnetic field line**（磁感线） | 表示磁场方向与强弱的假想线 |
| **Electric charge**（电荷） | 正电荷或负电荷；单位库仑（C） |
| **Electric field**（电场） | 电荷受到力的区域 |
| **Electric current**（电流） | 每秒通过某点的电荷量，`I = Q/t` |
| **Conventional current**（规定电流） | 从正极到负极的方向 |
| **e.m.f.**（电动势） | 电源对单位电荷沿完整回路所做的功 |
| **p.d.**（电势差） | 单位电荷通过元件时所做的功 |
| **Resistance**（电阻） | `R = V/I`，单位 Ω |
| **Ohmic conductor**（欧姆导体） | I–V 为过原点直线的导体 |
| **Series circuit**（串联） | 只有一条路径，电流处处相同 |
| **Parallel circuit**（并联） | 多条支路，各支路电压相同 |
| **Potential divider**（分压器） | 用串联电阻取部分电压 |
| **Thermistor**（热敏电阻） | NTC：温度升，电阻降 |
| **LDR**（光敏电阻） | 光照增强，电阻减小 |
| **Diode**（二极管） | 只允许电流单向通过 |
| **LED**（发光二极管） | 导通时发光的二极管 |
| **Relay**（继电器） | 用电磁铁控制的开关 |
| **Live / neutral / earth**（火线/中性线/地线） | 市电三根线，地线用于保护 |
| **Fuse**（保险丝） | 电流过大时熔断的保护元件 |
| **Double insulation**（双重绝缘） | 外壳绝缘，不需要接地 |
| **Electromagnetic induction**（电磁感应） | 导体切割磁感线或磁通变化产生 e.m.f. |
| **Lenz's law**（楞次定律） | 感应电流方向阻碍引起它的变化 |
| **a.c. generator**（交流发电机） | 用滑环输出交流电 |
| **d.c. motor**（直流电动机） | 用换向器保持转向 |
| **Transformer**（变压器） | 改变交流电压，`V_p/V_s = N_p/N_s` |
| **Electromagnet**（电磁铁） | 通电线圈 + 软铁芯；通电时有磁性，断电后失去磁性 |
| **Trip switch**（跳闸开关） | 电流过大时自动断开、可复位的保护开关 |
| **Brushes**（电刷） | 压在换向器/滑环上滑动接触，把旋转线圈接到外电路 |
| **Slip rings**（滑环） | 随线圈转动的连续圆环，把交流输出接到外电路 |
| **Motor effect**（电动机效应） | 通电导体在磁场中受力 |
| **Generator effect**（发电机效应） | 导体切割磁感线或磁通变化产生感应 e.m.f. |

---

## Part 7: 考前自检（Final Self-check）

| # | Can you…（英文自测句） | 中文 |
|---|---|---|
| 1 | explain pole forces, induced magnetism, and the difference between soft iron and steel? | 磁极间作用、诱导磁性、软铁/钢的区别能说清？ |
| 2 | state the direction of field lines, what their spacing means, and how to plot them? | 磁感线方向、疏密含义、如何用小磁针/铁屑描绘？ |
| 3 | explain charging by friction (electron transfer) and the electron model of conductors/insulators? | 摩擦起电的电子转移、导体/绝缘体的电子模型？ |
| 4 | describe electric field direction and the three field patterns? | 电场方向与三种电场图样（点电荷、导体球、平行板）？ |
| 5 | distinguish conventional current from electron flow, and connect the meters correctly? | 电流方向与电子流向、电流表/电压表接法？ |
| 6 | define e.m.f. and p.d. and use `E = W/Q` and `V = W/Q`? | e.m.f. 与 p.d. 的定义和 `E=W/Q`、`V=W/Q`？ |
| 7 | use `R = V/I`, describe the resistance experiment, and sketch I–V graphs for a resistor, filament lamp and diode? | `R=V/I`、测电阻实验、I–V 图像（电阻/灯丝/二极管）？ |
| 8 | apply the series/parallel rules and calculate a parallel resistance? | 串联/并联的电流、电压、电阻规律及并联电阻计算？ |
| 9 | describe the action of a variable potential divider and use `R₁/R₂ = V₁/V₂`? | 分压器的**作用**（滑动触点改变 R₁/R₂）与公式 `R₁/R₂=V₁/V₂`？ |
| 10 | explain live/neutral/earth, switch/fuse positions, double insulation and earthing? | 市电三线、开关/保险丝位置、双重绝缘与接地？ |
| 11 | explain electromagnetic induction, Lenz's law and when to use each hand rule? | 电磁感应条件、楞次定律、左右手定则分别用于什么？ |
| 12 | compare the a.c. generator with the d.c. motor, and use the transformer equations? | 交流发电机与直流电动机的结构区别、变压器公式与高压输电原理？ |
| 13 | calculate electrical power, energy in kWh and cost? | 电功率、kWh 电能与电费计算？ |
| 14 | describe the field around a straight wire and a solenoid, and use the right-hand grip rule? | 直导线/螺线管磁场与右手螺旋定则？ |
| 15 | use Fleming's left-hand rule to find the force on a current-carrying conductor? | 用左手定则判断通电导体受力方向？ |
| 16 | describe how the magnetic effect of a current is used in a relay and a loudspeaker? | 继电器、扬声器如何利用电流的磁效应？ |
| 17 | describe the action of the brushes and the split-ring commutator in a d.c. motor? | 直流电动机中电刷和换向器的作用？ |
| 18 | determine the direction of the force on a beam of charged particles in a magnetic field? | 判断磁场中带电粒子束的受力方向？ |

---

## 附录 A：4.2 电学量的底层原理（不考；第一遍跳过，第二遍再看）

> ⚠️ **再次强调：这里是帮助理解的拓展内容，不是 IGCSE 0625 的必答内容。** 考试请优先使用每节的考纲表述。

> 📌 **覆盖范围：本附录只覆盖 4.2.1–4.2.5。** 4.3 电路、4.4 安全、4.5 电磁效应**没有**对应的底层原理小节；与 4.5 的关联集中列在 **A.2 ⑧**，那是指向 Part 2 的交叉引用，不是另一节附录。

### A.1 电荷、电场与静电（4.2.1）（Charge, electric fields and static electricity）

**底层原理（Underlying principles — 理解用，不直接考）**

**① 电荷的本质与量子化 / The nature and quantisation of charge**
- Charge is an **intrinsic property** of matter, like mass. The force between charges is the **electromagnetic force**, one of the fundamental interactions.
- 电荷是物质的**内禀属性**（像质量）；电荷间的力是**电磁力**，属于基本相互作用。
- Charge is **quantised**: every charge is a whole-number multiple of the **elementary charge** `e = 1.60 × 10⁻¹⁹ C`, i.e. `Q = ±ne` (n = 1, 2, 3 …). You cannot have half an electron's charge on an object.
- 电荷是**量子化**的：任何电荷都是**基本电荷** `e = 1.60 × 10⁻¹⁹ C` 的整数倍，即 `Q = ±ne`（n = 1, 2, 3 …）；物体上不存在"半个电子"的电荷。
- Charge is **conserved**: it can be transferred, but the total charge of an isolated system never changes. Rubbing **separates** charge; it does not create it.
- 电荷**守恒**：电荷可以转移，但孤立系统的总电荷量不变。摩擦只是把电荷**分开**，不是"造出"电荷。
- 1 C is a very large charge: about `6.25 × 10¹⁸` electrons. Static charges in the lab are usually µC or smaller, yet their voltages can be thousands of volts.
- 1 C 是很大的电荷量：约 `6.25 × 10¹⁸` 个电子。实验室静电通常只有 µC 甚至更小，但电压可达上千伏。

**② 原子结构与摩擦起电 / Atomic structure and charging by friction**
- An atom has a small, dense **nucleus** (protons, charge +e; neutrons, neutral) surrounded by **electrons** (charge −e); a neutral atom has equal numbers of protons and electrons.
- 原子有很小很密的**原子核**（质子 +e、中子不带电），核外是**电子**（−e）；中性原子中质子数 = 电子数。
- A proton is about **1836 times** heavier than an electron and is bound in the nucleus by the strong force. Rubbing cannot remove protons, so **only electrons move**.
- 质子质量约为电子的 **1836 倍**，被强核力束缚在核内；摩擦无法移走质子，所以**只有电子转移**。
- Different materials hold their outer electrons with different strengths (**electron affinity**). In the **triboelectric series**, glass tends to lose electrons (become +) and polythene/plastic tends to gain them (become −).
- 不同材料束缚外层电子的能力（**电子亲和能**）不同。在**摩擦起电序列**中，玻璃易失电子（带 +），聚乙烯/塑料易得电子（带 −）。
- Friction does **work**: pressing and rubbing brings surfaces into close contact and supplies energy for electrons to transfer; humidity can conduct the charge away, so dry conditions work best.
- 摩擦**做功**：压紧并摩擦使表面紧密接触，给电子转移提供能量；潮湿空气会把电荷导走，所以干燥环境效果更好。
- ⚠️ 0625 only requires "electrons are transferred"; the triboelectric series and numerical values are not examined.
- ⚠️ 0625 只要求"电子转移"；摩擦起电序列和具体数值不考。

**③ 导体、绝缘体与自由电子 / Conductors, insulators and free electrons**
- In a metal, the outermost electrons are **delocalised** and can move through the whole lattice — these **free electrons** carry charge.
- 金属中最外层电子**离域**，可在整个晶格中移动——这些**自由电子**是载流子。
- In an insulator, electrons are **bound** to atoms/molecules; charge stays where it is placed. This is why friction charging uses insulators.
- 绝缘体中电子被**束缚**在原子/分子上，电荷留在原处。所以摩擦起电要用绝缘体。
- Ionic solutions (salt water, acids) conduct with **ions**; gases conduct only when ionised (spark/discharge).
- 离子溶液（盐水、酸）靠**离子**导电；气体只有被电离（火花/放电）时才导电。
- Extension: the **band model** — metals have overlapping conduction/valence bands; insulators have a wide band gap (several eV); semiconductors have a small gap (~1 eV), so heat/light can excite electrons into the conduction band (this explains the thermistor and LDR in 4.3).
- 扩展：**能带模型**——金属导带与价带重叠；绝缘体禁带很宽（几 eV）；半导体禁带较窄（约 1 eV），热/光可把电子激发到导带（可解释 4.3 的热敏电阻与 LDR）。
- ⚠️ The band model is beyond 0625; only the free-electron model is required.
- ⚠️ 能带模型超出 0625；只要求自由电子模型。

**④ 静电感应、极化与验电器 / Induction, polarisation and the electroscope**
- A charged rod near a neutral **conductor** pushes/pulls free electrons: the near side gets the opposite charge, the far side the same charge — **electrostatic induction**.
- 带电棒靠近中性**导体**时，自由电子被排斥/吸引：近端带异种电荷、远端带同种电荷——**静电感应**。
- Near a neutral **insulator**, each atom's electron cloud is slightly distorted — **polarisation**; the near side is attracted.
- 靠近中性**绝缘体**时，原子电子云轻微形变——**极化**；近端被吸引。
- This is why a charged balloon attracts neutral paper: **attraction alone does not prove opposite charge**.
- 所以带电气球能吸引中性纸屑：**单凭吸引不能证明带异种电荷**。
- **Electroscope**: metal disc/rod + thin gold leaf. If rod and leaf carry the **same sign**, they repel and the leaf diverges; more charge → larger angle.
- **验电器**：金属盘/杆 + 薄金箔。若杆与金箔带**同种电荷**，互相排斥、金箔张开；电荷越多，张角越大。
- Charging by **contact** gives the electroscope the **same** sign as the rod. Charging by **induction** (bring rod near → earth the disc → remove earth → remove rod) gives the **opposite** sign.
- **接触起电**：验电器与棒**同号**。**感应起电**（棒靠近 → 金属盘短暂接地 → 移开接地 → 移走棒）得到**异号**电荷。

**⑤ 电场、电场线与匀强电场 / Electric fields and field lines**
- The electric field transmits the force: a charge affects the space around it, and another charge in that space feels a force without touching.
- 电场传递力：电荷改变周围空间，另一个电荷在其中无需接触就受力。
- **Field strength** `E = F/Q` (N/C): force per unit positive charge; it is a **vector**, along the force on a **positive** charge.
- **电场强度** `E = F/Q`（N/C）：单位正电荷所受的力；是**矢量**，方向为正电荷受力方向。
- **Field-line rules / 电场线规则**:
  - tangent = field direction; spacing = strength (closer = stronger);
  - 切线 = 场方向；疏密 = 强弱（越密越强）；
  - they start on **positive** charge and end on **negative** charge (or infinity);
  - 从**正电荷**出发，终止于**负电荷**（或无穷远）；
  - they **never cross** (the field has only one direction at a point);
  - **永不相交**（任一点场方向唯一）；
  - they meet a conductor surface at **right angles**, and the field inside a conductor in electrostatic equilibrium is **zero** (this is why a metal box shields its interior — a **Faraday cage**).
  - 与导体表面**垂直**；静电平衡时导体内部场强为**零**（金属箱能屏蔽内部——**法拉第笼**）。
- **Point charge / charged sphere**: radial field; outside a uniformly charged conducting sphere the field is as if all charge were at the centre.
- **点电荷/带电导体球**：径向电场；均匀带电导体球外部的场等效于电荷集中在球心。
- **Parallel plates**: **uniform field** from the + plate to the − plate; `E = V/d` (extension; no calculation required in 0625).
- **平行板**：板间**匀强电场**，从正极板指向负极板；`E = V/d`（扩展，0625 不要求计算）。
- **Coulomb's law** (extension): `F = kQ₁Q₂/r²`, `k ≈ 9.0 × 10⁹ N·m²/C²`; double one charge → double force; double the distance → force /4. Not required in 0625.
- **库仑定律**（扩展）：`F = kQ₁Q₂/r²`，`k ≈ 9.0 × 10⁹ N·m²/C²`；一个电荷加倍 → 力加倍；距离加倍 → 力变为 1/4。0625 不要求。

**⑥ 静电的应用与危害 / Uses and dangers of static charge**
- **Lightning conductor**: a pointed earthed metal rod provides a safe path for charge to flow to the ground.
- **避雷针**：接地的尖金属棒，为电荷提供安全入地通道。
- **Earthing tankers/aircraft**: charge from friction is conducted to the ground before it can spark and ignite fuel.
- **油罐车/飞机接地**：摩擦产生的电荷在产生火花前导入大地，避免点燃燃油。
- **Electrostatic precipitator / paint spraying / photocopier**: charged particles are attracted to an oppositely charged surface.
- **静电除尘/喷涂/复印**：带电微粒被异种电荷表面吸引。
- **Dangers**: sparks can ignite flammable vapours and damage electronic components; a charged object can give a shock.
- **危害**：火花可点燃可燃蒸气、损坏电子元件；带电体可电击人体。
- **Reducing static**: earthing, higher humidity, antistatic materials.
- **减少静电**：接地、提高湿度、防静电材料。

### A.2 电与磁的统一：同一个电磁场（Electricity and magnetism: one interaction）

- "Electric field" and "magnetic field" are not two unrelated things: they are two parts of one **electromagnetic field**. Whether a field looks "electric" or "magnetic" depends on **relative motion**.
- "电场"和"磁场"不是两个无关的东西，而是同一个**电磁场**的两个部分。一个场看起来是"电"还是"磁"，取决于**相对运动**。

| 情况 (Situation) | 一句话解释 (One-line explanation) |
|---|---|
| **通电导线**<br>(Current-carrying wire) | 电荷在动 → 该有 E+B。导线整体**中性**，所以**外部**的 E 相互抵消、同向的 B 叠加 → 外部只剩磁场；但**导线内部**始终有沿导线的 E 场在推电子（`E = V/L`）。<br>*Charges moving → E + B expected. The wire is neutral, so **outside** the E fields cancel and the same-direction B fields add → net B only. **Inside** the wire an E field along it still drives the current (`E = V/L`).* |
| **永久磁铁**<br>(Permanent magnet) | 电子的**自旋**（加少量轨道运动）提供原子磁矩；**磁畴**在交换作用下取向一致 → 宏观 B。原子整体电中性 → 外部无净 E。<br>*Electron **spin** (plus some orbital motion) gives each atom a magnetic moment; **domains** align through exchange interaction → macroscopic B. Neutral atoms → no net E outside.* |
| **电磁波**<br>(Electromagnetic wave) | 只有**加速/振荡**的电荷才辐射 E+B。波一旦产生，E 与 B 互相激发，在真空中以 `c` 传播，**不需要介质**。<br>*Only **accelerating/oscillating** charges radiate E + B. Once produced, E and B sustain each other and travel through vacuum at `c` — **no medium needed**.* |
| **变化的 E → B**<br>(Changing E → B) | 变化的 E 等效于一股电流（**位移电流**），因此在没有电荷运动的地方也能产生 B。<br>*A changing E acts like a current (**displacement current**), so it produces B even where no charge is moving.* |
| **变化的 B → E**<br>(Changing B → E) | 变化的 B 在周围**感应出**一个 E 场（法拉第）。注意是"产生新的 E"，不是"让已有的 E 变化"。<br>*A changing B **induces** an E field around it (Faraday). A new E appears — the existing E does not merely change.* |
| **运动磁铁**<br>(Moving magnet) | 磁铁移动 → 它周围空间各点的 B 随时间变化（磁通变化）→ 导体中感应 E → 闭合回路才有电流。**相对运动**才重要。<br>*Moving the magnet makes B at each point change with time (changing flux) → induced E in the conductor → current only if the circuit is closed. Only **relative motion** matters.* |

| 核心规则 | 中文 | English |
|---|---|---|
| **静止电荷 → 电场** | 静止电荷只产生电场 | Stationary charge → electric field only |
| **运动电荷 → 电场 + 磁场** | 运动电荷（电流）同时产生电场和磁场 | Moving charge → electric field + magnetic field |
| **法拉第：B 变 → 感应 E** | 变化的磁场在周围**感应出**电场 | A changing B **induces** an E field around it |
| **只有在电磁波中 E ⊥ B ⊥ 传播方向** | 这是**电磁波**的特征，不是所有场的普遍规律 | In an **EM wave**, E ⊥ B ⊥ direction of travel — not a rule for every field |

**① 为什么"电荷在动"会出现磁场 / Why moving charge creates a magnetic field**
- A current **is** moving charge. Oersted (1820) found that a compass needle deflects near a current-carrying wire — current creates a magnetic field (4.5.3).
- 电流**就是**运动的电荷。奥斯特（1820）发现通电导线附近小磁针会偏转——电流产生磁场（4.5.3）。
- A single moving charge is the smallest "current element", so it too carries a magnetic field; a steady current is simply an enormous number of them drifting the same way.
- 单个运动电荷就是最小的"电流元"，所以它也伴随磁场；稳恒电流只是大量电荷同向漂移。
- In a **neutral wire**, the stationary positive ions and the drifting electrons produce **equal and opposite electric fields**, so the net **transverse** E is zero; a small **longitudinal** E field (`E = V/L`) remains to drive the current. The moving electrons produce B, and their B fields add → **net B only**.
- 在**中性导线**中，静止的正离子与漂移的电子产生**等大反向的电场**，净**横向** E 为零；但导线内部仍有纵向 E 场（`E = V/L`）驱动电流。只有运动的电子产生 B，且各电子的 B 叠加 → **只剩净 B**。
- Exam link: this is exactly why a current-carrying coil is an electromagnet (4.5.3).
- 考试联系：这正是通电线圈成为电磁铁的原因（4.5.3）。

**② 永久磁铁为什么也只有磁场 / Why a permanent magnet shows only a magnetic field**
- Atoms are electrically **neutral**, so the E fields of protons and electrons cancel. But electrons have **orbital motion** and **spin**, which act as tiny current loops and produce B.
- 原子整体**电中性**，质子与电子的 E 场抵消；但电子有**轨道运动**和**自旋**，相当于微小电流环，产生 B。
- In a ferromagnetic material (iron, steel, nickel, cobalt) the microscopic "current loops" line up in **domains**; when domains align, their B fields add to give a strong macroscopic field.
- 在铁磁材料（铁、钢、镍、钴）中，微观"电流环"在**磁畴**内整齐排列；磁畴取向一致时，B 场叠加成宏观强磁场。
- So a magnet is **ordered microscopic currents**, not a separate kind of "magnetic charge". No magnetic monopole has ever been found.
- 所以磁铁是**有序的微观电流**，不是另一种"磁荷"；至今没有发现磁单极子。
- Exam link: this is Ampère's idea — "magnetism is electricity in motion" (4.1, 4.5.3).
- 考试联系：这就是安培的思想——"磁就是运动的电"（4.1、4.5.3）。

**③ 电磁波：E 和 B 互相"接力" / EM waves: E and B hand off to each other**
- A **changing** E creates B, and a **changing** B creates E; the two regenerate each other and travel through vacuum — no medium is needed.
- **变化的** E 产生 B，**变化的** B 产生 E；两者互相再生，可在真空中传播——不需要介质。
- Like a flicked rope: the **disturbance** travels, not the rope itself; here the "rope" is the electromagnetic field.
- 像甩绳子：传播的是**扰动**，不是绳子本身；这里的"绳子"就是电磁场。
- The wave travels at the speed of light `c ≈ 3.0 × 10⁸ m/s`; light, radio waves, microwaves, infrared, UV, X-rays and gamma rays are all EM waves (3.3).
- 波以光速传播 `c ≈ 3.0 × 10⁸ m/s`；光、无线电波、微波、红外、紫外、X 射线、γ 射线都是电磁波（3.3）。
- E and B are **perpendicular** to each other and to the direction of travel (transverse wave).
- E 与 B **互相垂直**，且都垂直于传播方向（横波）。
- Nuance: strictly, it is **accelerating/oscillating** charges that radiate EM waves; a charge moving at constant velocity carries its field along without radiating.
- 细节：严格说，是**加速/振荡**的电荷才辐射电磁波；匀速运动的电荷只是带着它的场一起走，不辐射。

**④ 变化的电场产生磁场 / A changing electric field creates a magnetic field**
- Maxwell's addition: a changing E acts like an effective current (the "displacement current"), so it produces B even where no charges are moving.
- 麦克斯韦的补充：变化的 E 等效于一种电流（"位移电流"），所以即使没有电荷运动也能产生 B。
- This is the symmetry that makes self-sustaining EM waves possible: E changes → B appears → B changes → E appears → …
- 正是这个对称性使自持的电磁波成为可能：E 变 → 出现 B → B 变 → 出现 E → …
- Exam link: 0625 does not require this; it is the deeper reason behind 4.5.3 and 3.3.
- 考试联系：0625 不要求；这是 4.5.3 与 3.3 背后的更深原因。

**⑤ 变化的磁场产生电场（电磁感应）/ A changing magnetic field creates an electric field**
- Faraday: a changing B induces an **e.m.f.**, i.e. an induced E field that can drive a current in a conductor (4.5.1).
- 法拉第：变化的 B 感应出 **e.m.f.**，即感应电场，可在导体中驱动电流（4.5.1）。
- **Faraday's law** (qualitative): if B changes in a region, an induced E field appears around it; the induced effect always **opposes** the change (Lenz's law, 4.5.1).
- **法拉第定律**（定性）：某区域 B 变化，周围就出现感应 E；感应效果总是**阻碍**这个变化（楞次定律，4.5.1）。
- This is the principle of the generator, transformer, induction cooker and wireless charging (extension).
- 这是发电机、变压器、电磁炉、无线充电的原理（扩展）。

**⑥ 运动磁铁为什么在导体中"感"出电流 / Why a moving magnet induces a current**
- The magnetic field is "attached" to the magnet; moving the magnet moves its field. A conductor sitting in that moving field experiences a **changing** B → induced E → current (if the circuit is closed).
- 磁场"附着"在磁铁上；移动磁铁就移动它的场。处于该场中的导体经历**变化的** B → 感应 E → 产生电流（闭合回路时）。
- What matters is **relative motion**: "magnet moving towards coil" and "coil moving towards magnet" give the same induced current.
- 关键是**相对运动**："磁铁靠近线圈"与"线圈靠近磁铁"产生同样的感应电流。
- This is electromagnetic induction (4.5.1), the basis of the a.c. generator (4.5.2) and the transformer (4.5.6). The d.c. motor is based on the **motor effect** (4.5.4–4.5.5), not on induction.
- 这就是电磁感应（4.5.1），是交流发电机（4.5.2）和变压器（4.5.6）的基础；直流电动机的原理是**磁场对通电导体的力**（4.5.4–4.5.5），不是电磁感应。

**⑦ 更深的视角：E 和 B 是同一张"电磁场"的不同切面 / Deeper view: E and B are slices of one electromagnetic field**
- Special relativity shows that E and B **transform into each other** when the observer changes frame: a pure E field in one frame appears as E + B in another.
- 狭义相对论表明，换参考系时 E 与 B 会**相互转化**：一个参考系中的纯电场，在另一个参考系中会表现为 E+B。
- A charge at rest in your frame has only E; if it moves relative to you, you also measure B. "Electric" and "magnetic" are not absolute labels.
- 相对你静止的电荷只有 E；若它相对你运动，你也会测到 B。"电"与"磁"不是绝对的标签。
- 0625 does not require relativity; the point is conceptual: electricity and magnetism are one interaction — the **electromagnetic interaction**.
- 0625 不要求相对论；这里只是概念：电与磁是同一种相互作用——**电磁相互作用**。

**⑧ 与后面 4.5 的连接 / Links to 4.5**
- 4.2.1 electric field ← **stationary** charge; 4.2.2 current ← **moving** charge.
- 4.2.1 电场 ← **静止**电荷；4.2.2 电流 ← **运动**电荷。
- 4.5.1 electromagnetic induction ← changing B → E; 4.5.3 magnetic effect of a current ← moving charge → B.
- 4.5.1 电磁感应 ← B 变 → E；4.5.3 电流的磁效应 ← 电荷动 → B。
- 4.5.4 force on a conductor ← B acting on moving charges; 4.5.5 d.c. motor ← B force on current.
- 4.5.4 磁场对通电导体的力 ← B 作用于运动电荷；4.5.5 直流电动机 ← B 对电流的力。
- 4.5.6 transformer ← changing B → E (mutual induction).
- 4.5.6 变压器 ← B 变 → E（互感）。
- Memory line: **static charge gives E; moving charge gives E+B; changing E gives B; changing B gives E; E ⊥ B and they hand off → EM wave.**
- 记忆口诀：**静电荷给 E；动电荷给 E+B；E 变生 B；B 变生 E；E⊥B、互相接力 → 电磁波。**

### A.3 电流的微观图像（4.2.2）（Current at the microscopic level）

**底层原理（Underlying principles — 理解用，不直接考）**

**① 电流的定义与单位 / Definition and unit**
- `I = ΔQ/Δt`: the charge crossing a section of wire per second. 1 A = 1 C/s.
- `I = ΔQ/Δt`：每秒通过导线某一横截面的电荷量。1 A = 1 C/s。
- The **ampere is an SI base unit**; the coulomb is derived from it (1 C = 1 A·s).
- **安培是 SI 基本单位**；库仑由它导出（1 C = 1 A·s）。
- Current is **not used up**: in a series circuit the same current passes every point, because charge is conserved and cannot pile up.
- 电流**不会被消耗**：串联电路中处处电流相同，因为电荷守恒、不能堆积。

**② 载流子 / Charge carriers**
- Metals: **free electrons** (about 10²⁹ per m³).
- 金属：**自由电子**（约 10²⁹ 个/m³）。
- Electrolytes: **positive and negative ions**.
- 电解液：**正、负离子**。
- Semiconductors: **electrons and holes**.
- 半导体：**电子与空穴**。
- Gases/plasmas: **ions and electrons** (only when ionised).
- 气体/等离子体：**离子与电子**（被电离时）。
- ⚠️ 0625 only requires conduction in metals; the others are for understanding.
- ⚠️ 0625 只要求金属导电；其余仅供理解。

**③ 漂移速度与 `I = nAvq` / Drift velocity**
- Electrons move randomly at about **10⁶ m/s**, but in random directions → no net current.
- 电子以约 **10⁶ m/s** 做无规则热运动，但方向随机 → 没有净电流。
- When a p.d. is applied, the field gives all electrons a small **drift** along the wire; collisions with the lattice limit this drift to about **mm/s or less**.
- 加上电压后，电场使电子获得沿导线的微小**漂移**；与晶格碰撞使漂移速度只有 **mm/s 甚至更小**。
- Derivation (extension): in time `Δt`, the electrons in a volume `A v Δt` pass a section, so `Q = n A v Δt e` and `I = n A v e`, where n = free-electron density, A = area, v = drift speed, e = electron charge.
- 推导（扩展）：时间 `Δt` 内，体积 `A v Δt` 中的电子通过横截面，`Q = n A v Δt e`，故 `I = n A v e`（n 自由电子密度、A 截面积、v 漂移速度、e 电子电荷量）。
- Typical numbers (not required): copper `n ≈ 8.5 × 10²⁸ m⁻³`, 1 mm² wire at 1 A → `v ≈ 0.07 mm/s`.
- 典型数值（不要求）：铜 `n ≈ 8.5 × 10²⁸ m⁻³`，1 mm² 导线通 1 A → `v ≈ 0.07 mm/s`。
- **Why the lamp lights instantly**: the **electric field** (and the energy it carries) is set up at nearly the speed of light, so electrons everywhere start drifting almost together; the slow electrons do not have to travel from the switch to the lamp.
- **灯为什么瞬间亮**：**电场**（及其携带的能量）以接近光速建立，各处电子几乎同时开始漂移；并不需要慢速电子从开关跑到灯泡。
- **In a.c.** the drift reverses each half-cycle: at 50 Hz the electron displacement amplitude is only about a **micrometre**, and the net displacement over a cycle is almost zero.
- **交流电**中漂移方向每半周期反转：50 Hz 时电子位移振幅仅约**微米级**，一周期净位移几乎为零。

**④ 电流表与测量 / The ammeter**
- Must be **in series**, because the current to be measured must pass through it.
- 必须**串联**，因为待测电流必须流过它。
- Its resistance should be **low** so it does not change the current; a real ammeter is a galvanometer with a small **shunt** resistor in parallel (extension).
- 电阻应**很小**，以免改变电流；实际电流表是检流计并联小**分流电阻**（扩展）。
- Connected **in parallel**, it provides a low-resistance path across the supply → very large current → blown fuse or damaged meter.
- 若**并联**，会给电源提供低阻通路 → 电流过大 → 烧保险丝或损坏电表。
- Choose a range larger than the expected current; read analogue meters to half a division.
- 量程要大于待测电流；模拟表读数估读到半格。

**⑤ d.c. 与 a.c. / Direct and alternating current**
- d.c.: direction constant (cells, batteries, d.c. generators); a.c.: direction reverses periodically (mains supply).
- 直流：方向不变（电池、直流发电机）；交流：方向周期性反转（市电）。
- Mains in the UK is about **230 V, 50 Hz**; the current reverses 100 times per second (twice per cycle).
- 英国市电约 **230 V、50 Hz**；电流每秒反转 100 次（每周期两次）。
- `T = 1/f`: at 50 Hz the period is 0.02 s.
- `T = 1/f`：50 Hz 时周期 0.02 s。
- Extension: the quoted a.c. voltage is an **r.m.s.** value; the peak voltage is about 1.41 times larger (`V_peak = √2 V_rms`). Not required.
- 扩展：交流标称电压是**有效值（r.m.s.）**；峰值约为其 1.41 倍（`V_peak = √2 V_rms`）。不要求。

### A.4 电压、e.m.f. 与内阻（4.2.3）（Voltage, e.m.f. and internal resistance）

**底层原理（Underlying principles — 理解用，不直接考）**

**① 电压就是"每库仑的能量" / Voltage as energy per unit charge**
- 1 V = 1 J/C: a p.d. of 1 V means **1 J of energy is transferred per coulomb** of charge.
- 1 V = 1 J/C：电势差 1 V 表示**每库仑电荷转移 1 J 能量**。
- e.m.f. `= W_source/Q`: energy **given to** the charge by the source (chemical → electrical).
- e.m.f. `= W_source/Q`：电源**交给**电荷的能量（化学能 → 电能）。
- p.d. `V = W_component/Q`: energy **taken from** the charge by a component (electrical → other forms).
- p.d. `V = W_component/Q`：元件**从**电荷**取走**的能量（电能 → 其他形式）。
- Both have the same unit; the difference is **where** the energy transfer happens (source vs component).
- 两者单位相同；区别在于能量转移**发生在哪里**（电源 vs 元件）。

**② 电源如何产生 e.m.f. / How a source produces e.m.f.**
- **Chemical cell**: two different electrodes in an electrolyte; chemical reactions do work separating charge, so the terminals acquire a potential difference; ions migrate inside the cell to complete the circuit.
- **化学电池**：两种不同电极插入电解液；化学反应做功把电荷分开，两极间出现电势差；离子在电池内部迁移形成回路。
- **Generator**: electromagnetic induction (4.5) converts mechanical work into electrical energy.
- **发电机**：电磁感应（4.5）把机械功转为电能。
- **Solar cell**: light energy → electrical energy; **thermocouple**: a temperature difference produces an e.m.f.
- **太阳能电池**：光能 → 电能；**温差电偶**：温差产生 e.m.f.。
- Common idea: a **non-electrical** process does work per unit charge to **separate positive and negative charge**.
- 共同点：某种**非电过程**对单位电荷做功，把**正负电荷分开**。

**③ 为什么叫"电动势"却不是力 / Why "e.m.f." is not a force**
- The name is historical. e.m.f. is **energy per unit charge** (unit V), not a force (unit N).
- 这个名字是历史遗留。e.m.f. 是**每单位电荷的能量**（单位 V），不是力（单位 N）。
- Correct exam wording: "work done per unit charge", not "force on charge".
- 考试正确表述："每单位电荷所做的功"，不是"对电荷的力"。

**④ 内阻、端电压与短路 / Internal resistance, terminal p.d. and short circuit**
- A real cell has its own **internal resistance r**; current through it causes a p.d. drop `I r` inside the cell.
- 实际电源有**内阻 r**；电流通过时在电源内部产生电压降 `I r`。
- **Terminal p.d.**: `V = e.m.f. − I r` — the p.d. available to the external circuit is **less** than the e.m.f. when current flows (extension; 0625 does not require the equation).
- **端电压**：`V = e.m.f. − I r`——有电流时外电路得到的电压**小于** e.m.f.（扩展；0625 不要求该式）。
- Open circuit (I = 0): `V = e.m.f.`; this is why e.m.f. is measured with a **high-resistance voltmeter** and no other load.
- 开路（I = 0）：`V = e.m.f.`；所以测 e.m.f. 要用**高阻电压表**且不接其他负载。
- Larger current → larger `I r` → lower terminal p.d. Short circuit (R = 0): `I = e.m.f./r` may be very large, `V = 0`.
- 电流越大 → `I r` 越大 → 端电压越低。短路（R = 0）时 `I = e.m.f./r` 可能很大，`V = 0`。
- Energy view: `e.m.f. × I = I²R + I²r` — the source's power is shared between the external circuit and the internal resistance.
- 能量观点：`e.m.f. × I = I²R + I²r`——电源功率分配给外电路和内阻。

**⑤ 闭合回路中的能量守恒 / Energy conservation in a complete circuit**
- Around a complete circuit, the energy **gained per coulomb** from the source equals the energy **lost per coulomb** in all components (including the internal resistance).
- 沿完整回路，电源**每库仑给出的能量** = 所有元件（含内阻）**每库仑消耗的能量**。
- Therefore: sum of e.m.f.s = sum of p.d.s. This is the idea behind Kirchhoff's voltage law (extension).
- 因此：e.m.f. 之和 = p.d. 之和。这就是基尔霍夫电压定律的思想（扩展）。
- This also explains why p.d.s across series components add up to the supply p.d.
- 这也解释了串联各元件电压之和等于电源电压。

**⑥ 电压表为什么并联 / Why a voltmeter is connected in parallel**
- It measures the **p.d. across** a component, so it must be connected across that component.
- 它测的是元件**两端**的电压，所以必须跨接在元件两端。
- An **ideal** voltmeter has **infinite resistance**; a real one has very high resistance, so it draws almost no current and does not disturb the circuit.
- **理想**电压表内阻**无穷大**；实际电压表内阻很高，几乎不分流、不干扰电路。
- A real voltmeter is a galvanometer in series with a high **multiplier** resistor (extension).
- 实际电压表是检流计串联高阻**倍增电阻**（扩展）。
- If connected **in series**, its high resistance nearly stops the current and it reads almost the whole supply p.d. — the circuit does not work.
- 若**串联**，高内阻几乎阻断电流，读数接近电源电压——电路无法正常工作。

**⑦ 电池串联与并联 / Cells in series and parallel (extension)**
- Series (same direction): e.m.f.s **add**; internal resistances add; the same current passes through each cell.
- 串联（同向）：e.m.f. **相加**；内阻相加；每个电池通过相同电流。
- Parallel: the e.m.f. stays the **same**; the current is shared, so the battery lasts longer.
- 并联：e.m.f. **不变**；电流分担，电池更耐用。
- A reversed cell **subtracts** from the total e.m.f.
- 接反的电池会从总 e.m.f. 中**减去**。

### A.5 电阻与 I–V 图像（4.2.4）（Resistance and I–V graphs）

**底层原理（Underlying principles — 理解用，不直接考）**

**① `R = V/I` 是定义式 / Resistance is a definition**
- Resistance is **defined** as the ratio of p.d. to current; it is **not** a force.
- 电阻**定义**为电压与电流之比；它**不是**一种力。
- Unit: 1 Ω = 1 V/A.
- 单位：1 Ω = 1 V/A。
- For an **ohmic** conductor at constant temperature, R is constant, so `V ∝ I`.
- **欧姆**导体在温度不变时 R 恒定，所以 `V ∝ I`。
- R depends on the **material, length, cross-sectional area and temperature**; for a given component at constant temperature it does not depend on V or I.
- R 取决于**材料、长度、横截面积和温度**；对给定元件、温度不变时，R 与 V、I 的取值无关。
- Not all conductors obey Ohm's law: filament lamps and diodes are **non-ohmic**.
- 并非所有导体都遵守欧姆定律：灯丝和二极管是**非欧姆**元件。

**② 电阻的微观起源：碰撞 / Microscopic origin: collisions**
- In a metal, free electrons are accelerated by the field but constantly **collide** with lattice ions, impurities and lattice vibrations (phonons).
- 金属中自由电子被电场加速，但不断与晶格离子、杂质和晶格振动（声子）**碰撞**。
- Each collision randomises the electron's direction, so the **drift** speed stays small and the directed kinetic energy is converted into **internal energy** (the conductor heats up).
- 每次碰撞使电子方向随机化，**漂移**速度保持很小，定向动能转化为**内能**（导体发热）。
- The steady drift is a balance: field acceleration vs collision "drag" — like an object falling at terminal velocity.
- 稳定漂移是平衡：电场加速与碰撞"阻力"平衡——类似物体以收尾速度下落。
- Without collisions (e.g. in a **superconductor**), electrons would accelerate without resistance; resistance comes from the collisions.
- 没有碰撞（如**超导体**中）电子会无阻力加速；电阻来自碰撞。
- Extension: `R = ρ L / A`, where ρ is the **resistivity** of the material (unit Ω·m). A longer wire has more collisions; a thicker wire has more parallel paths, so R is smaller.
- 扩展：`R = ρ L / A`，ρ 为材料的**电阻率**（单位 Ω·m）。导线越长碰撞越多；越粗并联通路越多，R 越小。
- Extension: Drude model gives `ρ = m / (n e² τ)` (m electron mass, n carrier density, τ mean time between collisions). Not required.
- 扩展：Drude 模型给出 `ρ = m / (n e² τ)`（m 电子质量、n 载流子密度、τ 平均碰撞时间）。不要求。

**③ 温度对电阻的影响 / Temperature dependence**
- **Metals**: temperature ↑ → lattice vibrates more strongly → more collisions → resistivity and resistance **increase**.
- **金属**：温度 ↑ → 晶格振动更剧烈 → 碰撞增多 → 电阻率与电阻**增大**。
- **NTC thermistor** (semiconductor): temperature ↑ → many more charge carriers are released → resistance **decreases** (see 4.3).
- **NTC 热敏电阻**（半导体）：温度 ↑ → 载流子大量增加 → 电阻**减小**（见 4.3）。
- **Superconductors**: below a critical temperature, resistance suddenly becomes **zero**; used in MRI magnets and maglev trains (extension, beyond 0625).
- **超导体**：低于临界温度时电阻突然变为**零**；用于 MRI 磁体、磁悬浮列车（扩展，超出 0625）。

**④ I–V 图像：欧姆、灯丝与二极管 / I–V graphs: resistor, filament lamp and diode**
- **Ohmic resistor**: straight line through the origin; `R = V/I` is constant (the gradient of a V–I graph, or 1/gradient of an I–V graph).
- **欧姆电阻**：过原点直线；`R = V/I` 恒定（V–I 图的斜率，或 I–V 图斜率的倒数）。
- **Filament lamp**: as the current rises the filament gets hotter, R rises, so the I–V curve **bends** and is not a straight line — the lamp is **non-ohmic**.
- **灯丝灯泡**：电流增大 → 灯丝变热 → R 增大 → I–V 曲线**弯曲**、不是直线——灯泡是**非欧姆**元件。
- A hot tungsten filament can have a resistance about **10 times** its cold value. That is why a lamp may fail at the instant it is switched on (a large current surge while cold) (extension).
- 热的钨丝电阻可达冷态的约 **10 倍**。所以灯泡可能在开灯瞬间烧坏（冷态电阻小 → 电流冲击大）（扩展）。
- **Diode**: conducts in **forward** bias only after the p.d. exceeds a threshold (about 0.6–0.7 V for silicon; not required); in **reverse** bias the current is negligible; the I–V graph is far from a straight line.
- **二极管**：**正向**电压超过阈值（硅约 0.6–0.7 V；不要求记）才明显导通；**反向**电流几乎为零；I–V 图远非直线。
- Extension (p–n junction): the junction has a **depletion region** with a built-in barrier. Forward bias lowers the barrier and lets current flow; reverse bias widens it and blocks current. 0625 only requires the I–V shape, not the mechanism.
- 扩展（p–n 结）：结区有**耗尽层**和内建势垒。正向偏置降低势垒、允许电流；反向偏置加宽势垒、阻挡电流。0625 只要求 I–V 形状，不要求机制。
- For non-ohmic components, `R = V/I` at a point is the **static resistance**; the gradient of the V–I graph is **not** the resistance (extension).
- 对非欧姆元件，某点的 `R = V/I` 是**静态电阻**；V–I 图的斜率**不是**电阻（扩展）。

**⑤ 测电阻实验的细节 / Resistance experiment: the details**
- Connect the **ammeter in series** with the resistor and the **voltmeter in parallel** across it; the variable resistor changes the current so several pairs of readings can be taken.
- 电流表**串联**、电压表**并联**在电阻两端；可变电阻改变电流，从而取多组读数。
- Plot a graph of V against I: for an ohmic resistor it is a straight line through the origin, and its gradient is R. Alternatively calculate `R = V/I` for each pair and average.
- 作 V–I 图：欧姆电阻为过原点直线，斜率即 R；也可逐组算 `R = V/I` 再取平均。
- **Why several readings**: to reduce random error, check whether the component is ohmic, and detect heating effects.
- **为什么要多组读数**：减小随机误差、检验是否欧姆、发现发热影响。
- **Avoid heating**: keep the current small and switch off between readings; a hot resistor has a different resistance, especially a filament lamp.
- **避免发热**：电流要小，读数间隙断开；发热会改变电阻，灯丝尤其明显。
- Other errors: contact resistance at connections, meter resistance (the voltmeter draws a little current; the ammeter adds a little resistance), and reading errors (parallax).
- 其他误差：接触电阻、电表内阻影响（电压表分走少量电流，电流表串入少量电阻）、读数误差（视差）。
- The voltmeter must be **high resistance** and the ammeter **low resistance** so the meters disturb the circuit as little as possible.
- 电压表应**高阻**、电流表应**低阻**，使电表对电路影响尽量小。

**⑥ 电阻的串联与并联（预告 4.3）/ Series and parallel preview**
- **Series**: the same current passes both resistors and the p.d.s add → `R_total = R₁ + R₂ + …`.
- **串联**：电流相同、电压相加 → `R_total = R₁ + R₂ + …`。
- **Parallel**: the same p.d. is across both and the currents add → `1/R_total = 1/R₁ + 1/R₂ + …`; more paths make the total resistance **smaller** than either branch.
- **并联**：电压相同、电流相加 → `1/R_total = 1/R₁ + 1/R₂ + …`；通路更多，总电阻比任一支路都**小**。
- These rules follow from charge conservation and energy conservation, and are treated fully in 4.3.
- 这些规律来自电荷守恒与能量守恒，4.3 将完整讨论。

### A.6 电功率、电能与输电（4.2.5）（Power, energy and transmission）

**底层原理（Underlying principles — 理解用，不直接考）**

**① `P = IV` 从哪里来 / Where `P = IV` comes from**
- Power is the **rate of energy transfer**: `P = W / t`.
- 功率是**能量转移率**：`P = W / t`。
- Since `V = W / Q` and `I = Q / t`: `P = W/t = (W/Q)(Q/t) = V I`.
- 因为 `V = W / Q`、`I = Q / t`，所以 `P = W/t = (W/Q)(Q/t) = V I`。
- Units: `1 W = 1 J/s = 1 V·A`.
- 单位：`1 W = 1 J/s = 1 V·A`。
- `P = IV` is the definition of electrical power and is always valid; the other forms below need `V = IR`.
- `P = IV` 是电功率的定义式，总是成立；下面其他形式需要 `V = IR`。

**② 电功率的其他形式 / Other forms of electrical power**
- Using `V = I R`: `P = I² R`.
- 由 `V = I R`：`P = I² R`。
- Using `I = V / R`: `P = V² / R`.
- 由 `I = V / R`：`P = V² / R`。
- All three are equivalent for a resistor; choose the one whose quantities you know. For a fixed supply p.d. (e.g. mains), `P = V²/R` is convenient; for a fixed current (e.g. a series circuit), `P = I²R` is convenient.
- 对电阻三者等价；选已知量合适的式子。电源电压固定（如市电）用 `P = V²/R` 方便；电流固定（如串联）用 `P = I²R` 方便。

**③ 焦耳热：电能变成内能 / Joule heating**
- Every component with resistance converts some electrical energy into **internal energy** (heat): `E = I² R t`.
- 任何有电阻的元件都会把部分电能转为**内能**（热）：`E = I² R t`。
- In a **heater** or lamp filament this is the intended transfer; in cables and transmission lines it is **wasted** energy.
- 在**加热器**或灯丝中这是有意的能量转化；在电缆和输电线中则是**损耗**。
- This is why cables warm up, why a fuse melts, and why high-voltage transmission is used (4.5.6).
- 所以电缆会发热、保险丝会熔断，也是采用高压输电的原因（4.5.6）。

**④ 千瓦时与电费 / The kilowatt-hour and cost**
- `E = P t`; if P is in **kW** and t in **hours**, E is in **kWh**.
- `E = P t`；P 用 **kW**、t 用 **h**，E 的单位就是 **kWh**。
- `1 kWh = 1 kW × 1 h = 1000 W × 3600 s = 3.6 × 10⁶ J`.
- 1 kWh = 1 千瓦的电器工作 1 小时所消耗的电能 = 3.6 × 10⁶ J。
- A kWh meter measures the **energy used**, not the power; cost = number of kWh × price per kWh.
- 电表（kWh meter）测的是**电能**，不是功率；电费 = kWh 数 × 每 kWh 单价。
- Example: a 2 kW heater used for 3 h uses `2 × 3 = 6 kWh`; at ¥0.50 per kWh the cost is ¥3.00.
- 例：2 kW 加热器用 3 h，消耗 `2 × 3 = 6 kWh`；若 ¥0.50/kWh，费用为 ¥3.00。

**⑤ 功率与能量、额定值与保险丝 / Power vs energy, ratings and fuses**
- **Power** is a rate (W); **energy** is a total (J or kWh). They are not interchangeable.
- **功率**是速率（W）；**能量**是总量（J 或 kWh）。两者不能混用。
- A device's **power rating** is power at the stated supply p.d.; actual power depends on the supply (`P = V²/R` for a resistor).
- 用电器的**额定功率**是在规定电压下的功率；实际功率取决于电源（电阻用 `P = V²/R`）。
- Fuse rating: `I = P / V`; choose the next standard fuse rating **above** the normal current (see 4.4).
- 保险丝额定电流：`I = P / V`；选比正常工作电流**稍大**的标准规格（见 4.4）。
- Efficiency: `efficiency = useful energy output / total energy input × 100%`.
- 效率：`效率 = 有用能量输出 / 总能量输入 × 100%`。

**⑥ 高压输电（预告 4.5.6）/ High-voltage transmission preview**
- For the same transmitted power, a higher voltage means a **smaller current** (`P = IV`).
- 输送相同功率时，电压越高，电流越**小**（`P = IV`）。
- Lower current means much less heating loss in the cables, because `P_loss = I² R`.
- 电流越小，电缆发热损耗越小，因为 `P_loss = I² R`。
- This is why transformers step the voltage up for transmission and down again for domestic use.
- 所以变压器把电压升高输电、再降低供家庭使用。

**⑦ 测量电能 / Measuring energy**
- A **joulemeter** measures energy in joules directly; a **kWh meter** measures energy in kWh.
- **焦耳计（joulemeter）** 直接测焦耳；**电能表（kWh meter）** 测千瓦时。
- Energy transferred can also be calculated from power and time: `E = P t` (or `E = I V t`).
- 也可由功率和时间计算电能：`E = P t`（或 `E = I V t`）。

### A.7 覆盖范围与后续（What is covered）

| 小节 | 本附录是否覆盖 |
|---|---|
| 4.2.1 电荷 / 电场 | ✅ **A.1** |
| 4.2.2 电流 | ✅ **A.3** |
| 4.2.3 e.m.f. / p.d. | ✅ **A.4** |
| 4.2.4 电阻 / I–V 图像 | ✅ **A.5** |
| 4.2.5 功率 / 电能 | ✅ **A.6** |
| 4.3 电路、4.4 安全、4.5 电磁效应 | ❌ 未写——考试内容看 Part 2；与 4.5 的关联看 **A.2 ⑧** |

> 附录只做“为什么”，不做“怎么答”。考试答题仍然只用 Part 2 的 考纲表述。
