# The eighteen questions

`/audit` asks all of them, and so does the review before `canonical`. Questions 1 to 8 are in [CLAUDE.md](../../CLAUDE.md#checking-your-own-work). Every question may be answered "unsure", with the reason: an honest "unsure" is worth more than a forced yes.

9. **Symbols**: is the notation that of the source and its tradition ($`Y^a`$ or $`Y_a`$; $`do(X=x)`$ or $`Y(x)`$), and is $`E[Y \mid A=a]`$ never written where $`E[Y \mid do(A=a)]`$ is meant?
10. **Paradigm**: does the page say from which tradition it speaks, and is that right? (Not for entity, pitfall, comparison, synthesis and diagram pages.)
11. **Estimand**: is it named (ATE, ATT, LATE, …), never only "the effect"? (Where the page is about an effect.)
12. **Silent assumptions**: are consistency, positivity, exchangeability and no interference listed where they matter, also when the source takes them for granted?
13. **Limitations**: are those of the source there, with their full force?
14. **Pitfalls**: does a method page link to the pitfalls that threaten the method?
15. **Direction**: is a protective effect shown as protective and a harmful one as harmful, with every sign right?
16. **Who said it**: is each idea given to the right people or school, as the source has it and not by habit?
17. **Time**: is "state of the art" in an older source not presented as today's?
18. **Versions**: are software and datasets named with their version or release?

If a question is "unsure" and the five questions in CLAUDE.md also apply to the claim, the stricter rule holds: hedge or leave out.

## How the questions are divided in the audit

| Round | Subject | Questions |
|---|---|---|
| 1 | source, numbers, symbols, direction | 1, 5, 9, 15 |
| 2 | knowledge from elsewhere, paradigm, estimand, who said it | 2, 10, 11, 16 |
| 3 | terms and common confusions | 3, 4 |
| 4 | negations and conditions, causal and associational words | 6, 7 |
| 5 | conflicts, silent assumptions, pitfalls | 8, 12, 14 |
| 6 | limitations, time, versions | 13, 17, 18 |

The division is fixed, so that nobody can leave out the questions on which a page is weak.

## How heavy is a finding

- **Critical**: a false fact or number, a reference or identifier that does not exist, a wrong paradigm or estimand, a view given to the wrong people, a negative claim that the source does not support.
- **Major**: it changes how a reader understands the page: a lost condition, a missing limitation, a term used against the dictionary.
- **Minor**: form, spelling, a missing recommended field.
- **Note**: worth knowing, not a fault.

A page passes an audit with no critical and no major finding.
