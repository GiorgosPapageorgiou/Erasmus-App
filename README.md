# Erasmus Assignment Tool

Assigns Erasmus students to partner universities — optimally, and in seconds.

Built for a university Erasmus office that was doing this by hand in spreadsheets. Used to produce a real assignment round.

> **Status — delivered, not maintained.**
> Built over three months, March to June 2024, then handed over to the Erasmus office. The code here is the version as delivered; I no longer maintain it.

---

## The problem

Every year the Erasmus office has to place students into partner universities. It sounds simple until you write down the constraints:

- Each university has a **fixed number of spots**.
- Each student ranks their **top 3** universities.
- Students are ranked by an **academic performance score** — better students should get better outcomes.
- Some students apply **as a pair** and must be sent to the *same* university, or neither goes.

Done by hand, this takes days, is hard to justify to a student who asks *"why didn't I get my first choice?"*, and there is no way to know whether a better arrangement existed.

## The approach

I built two models and made them compete on the same data.

**1. Priority model — the baseline.** A greedy pass over students: walk down each student's preference list, take the first university that still has a free spot. This is essentially what the manual process does. Fast, simple, and *locally* sensible.

**2. ILP model — the real answer.** Formulate the whole thing as an Integer Linear Program (Pyomo + GLPK) and let a solver find the *provably optimal* assignment across all students at once.

## The result

Same students, same universities, same number of spots:

| Model | Satisfaction score |
| --- | --- |
| Priority (greedy — mirrors the manual process) | 81.30 |
| **ILP (exact optimisation)** | **91.52** |

**81.30 → 91.52 on the satisfaction score — a 12.6% improvement.** No extra spots, no extra budget. Purely from solving the problem properly instead of one student at a time.

That gap is the whole point of the project: the greedy approach makes each individual choice look good while quietly making the cohort worse off.

### How the score is defined

A student's contribution is their academic performance, weighted by how good a match they got:

```
score = Σ  0.5 × performance(student) × weight(rank)

weight:  1st choice → 3     2nd choice → 2     3rd choice → 1     unassigned → 0
```

So a student with a performance score of 7.25 placed in their 2nd choice contributes `0.5 × 7.25 × 2 = 7.25`.

Both models are scored with the identical function, so the comparison is apples to apples.

## The ILP, briefly

For engineers — the model lives in [`ILP_model/src/ILP_model.py`](ILP_model/src/ILP_model.py).

**Decision variable** — `x[s, u] ∈ {0, 1}`: student `s` goes to university `u`.

**Objective** — maximise the satisfaction score above.

**Constraints**
| | |
| --- | --- |
| One placement per student | `Σ_u x[s,u] ≤ 1` — a student gets at most one university (some may go unplaced) |
| University capacity | `Σ_s x[s,u] ≤ capacity(u)` |
| Pairs travel together | `x[s₁,u] = x[s₂,u]` for every university — both go, or neither does |

Pairs get one extra bit of handling before the solve: the pair inherits the **lower** performance score of the two and the preference list of the **higher**-performing member. Otherwise a strong student could be dragged down, or a weak one could ride along into a place they didn't earn.

## Data & privacy

This ran on **real student records** — names, registration numbers, grades. None of it is in this repository, and none of it ever will be:

- `.gitignore` excludes every student and pairs data file.
- Only **empty templates** (`TEMPLATE_*.xls[x]`) and the public university lists are committed.
- No screenshots of actual runs are included, because every real run shows real student data on screen.

If you want to try it, fill in the templates in [`data/`](data/) with your own rows.

## Running it

The office staff are not engineers, so the entry point is a desktop app, not a terminal.

**Requirements:** Python 3, `pandas`, `pyomo`, and the [GLPK](https://www.gnu.org/software/glpk/) solver on your `PATH`.

```bash
pip install pandas pyomo openpyxl xlrd
```

**Then just double-click `run.bat`** (or `python new_main_ui.py`). Pick a Students file, a Universities file, a Pairs file, choose a model, and read the result.

![The assignment tool](screenshots-images/options.png)

The three files have to belong to the same dataset — `students_2.xls` goes with `universities_2.xlsx` and `pairs_2.xlsx`. The app checks this and complains if they don't match.

<details>
<summary>Running a model directly from the command line</summary>

Both solvers take three <em>filenames</em> (not paths) — they're resolved against the matching folder under <code>data/</code>.

```bash
# ILP model
cd ILP_model/src
python ILP_solver.py universities_1.xlsx students_1.xls pairs_1.xlsx

# Priority model
cd Priority_model/src/main/python
python main.py universities_1.xlsx students_1.xls pairs_1.xlsx
```

Output (illustrative — real runs print real student IDs):

```
82001 is assigned to UNIVERSITY OF AMSTERDAM.   Preference: 1.
82002 is assigned to KU LEUVEN.                 Preference: 2.
82003 is not assigned to a university...
-------------------------------------------
Optimal solution :  91.52
-------------------------------------------
```
</details>

## Excel format

Three files, one per folder under `data/`:

| File | Columns |
| --- | --- |
| **Students** | Registration number, performance score, and one column per university holding `1`, `2` or `3` — that student's ranking of it |
| **Universities** | University name, number of available spots |
| **Pairs** | `pair_1`, `pair_2` — the two registration numbers that must be placed together |

Templates for all three are in [`data/`](data/). Copy one, fill it in, save it under a new name.

## Stack

Python · Pyomo · GLPK · pandas · Tkinter
