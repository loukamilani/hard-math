# Most frequent subwords: Conjecture 5.7 of arXiv:2406.02971 is false

Status: not peer reviewed, prepared with assistance from Claude (Anthropic). The counterexamples were found by one pass by exhaustive search. A second pass verified them with its own program (`subword_check.py`), counting occurrences in two independent ways.

**Source.** W. Fang, "Maximal number of subword occurrences in a word", [arXiv:2406.02971](https://arxiv.org/abs/2406.02971) (v3, May 2025). Published in J. Exp. Math. 1(2) (2025) 218–238; presented at AofA 2024.

## The conjecture

A subword of $`w`$ is a scattered subsequence, and $`\mathrm{occ}(w,u)`$ is the number of position sets in $`w`$ that spell $`u`$. A most frequent subword of $`w`$ is a $`u`$, of any length, maximising $`\mathrm{occ}(w,u)`$. The paper ends with:

> **Conjecture 5.7.** For a given word $`w`$ of length at least 2, there is at least one most frequent subword of $`w`$ with length at most $`\lceil |w|/2\rceil`$.

The paper remarks that, if true, this would greatly speed up the computation of its subword entropy.

## Counterexamples

- **$`w = 0123012301`$ ($`n = 10`$, four letters).** The unique most frequent subword is $`012301`$, of length $`6 > 5`$, with 7 occurrences. To count them, place the letters 2 and 3 first:
  - at positions $`(3,4)`$: $`1\cdot 3`$ occurrences;
  - at $`(3,8)`$: $`1\cdot1`$;
  - at $`(7,8)`$: $`3\cdot1`$.

  Every subword of length at most 5 occurs at most 6 times.
- **$`w = 01010001110101`$ ($`n = 14`$, binary).** The unique most frequent subword is $`01001101`$, of length $`8 > 7`$, with 144 occurrences. The best subword of length at most 7 is $`010101`$, with 136. The maximum number of occurrences for subword lengths 0 to 14 is 1, 7, 31, 67, 111, 123, 136, 130, **144**, 72, 36, 18, 9, 3, 1.
- **A family.** For $`w_t = 0101\,0^{2t+1}1^{2t+1}\,0101`$ ($`n = 4t+10`$), some longer subword beats every subword of length at most $`\lceil n/2\rceil`$:
  - $`t = 1`$: $`n = 14`$, the word above;
  - $`t = 2`$: $`n = 18`$, 1600 against 1400;
  - $`t = 3`$: $`n = 22`$, 19,600 against 17,640.

  The first pass checked $`t \le 11`$ exactly ($`n \le 54`$). For $`t \ge 2`$ its data fit the closed forms $`4\binom{2t+2}{t+1}^2`$ for the maximum, attained by $`01\,0^{t+1}1^{t+1}\,01`$, against $`\binom{2t+2}{t+1}\binom{2t+4}{t+2}`$ for the best short subword, a ratio of $`(2t+4)/(2t+3)`$. The lower bound is provable, by Fang's supermultiplicativity lemma. The upper bound over all short subwords is not proved, so the family is not proved for all $`t`$.

These examples also refute the stronger version on the author's AofA slides, that every most frequent subword has length at most $`\lceil|w|/2\rceil`$.

## Small cases

An exhaustive search over all words up to relabelling of letters (`halflen.c`, first pass) found:

- no counterexample for $`n \le 9`$;
- two at $`n = 10`$, namely $`0123012301`$ and $`0101023232`$;
- none on three letters for $`n \le 11`$, and six at $`n = 12`$;
- none on two letters for $`n \le 13`$. At $`n = 14, 16, 18, 20`$ there are 2, 6, 17, 45 binary counterexamples (words starting with 0), and none for odd $`n \le 21`$.

So the smallest counterexample has length 10. In the binary case the conjecture holds for all odd lengths up to 21.

## Verification

`subword_check.py` enumerates all $`2^n`$ position subsets of each example and counts the resulting subwords. It then recounts the key occurrence numbers with the standard subsequence dynamic programme. The two agree. Output: `subword_check_output.txt`. The first pass's depth-first search over distinct subwords gives the same values.

## Prior work

The conjecture is still stated in arXiv v3, which carries the journal reference. The three citing papers (arXiv 2509.22619, 2507.03205, 2607.02578) do not address it. GitHub search and the author's repository found nothing, and the author's slides list it as open.
