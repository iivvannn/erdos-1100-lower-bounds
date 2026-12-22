# Erdős Problem #1100 (iii): new lower bounds for g(9), g(10), g(11) and g(13)

**Iván Fuentes** · 22 December 2026 · computer-found witnesses, checked by exact integer arithmetic

## Statement

For a positive integer $n$ with divisors $1=d_1<d_2<\dots<d_{\tau(n)}=n$, let $\tau_\perp(n)$ be the number of indices $i$ with $\gcd(d_i,d_{i+1})=1$. Part (iii) of [Erdős Problem #1100](https://www.erdosproblems.com/1100) asks for the growth of

$$g(k)=\max\{\tau_\perp(n) : n \text{ squarefree},\ \omega(n)=k\}.$$

Any squarefree $n$ with $k$ prime factors is a witness for $g(k)\ge\tau_\perp(n)$.

## What is claimed

| $k$ | new lower bound | previous best we found | witness $n=p_1\cdots p_k$ |
|---:|---:|---:|---|
| 9  | $g(9)\ge 101$  | 97 | 37 · 109 · 673 · 1171 · 2677 · 5743 · 8783 · 11117 · 13931 |
| 10 | $g(10)\ge 164$ | 154 | 73 · 157 · 1361 · 2683 · 3301 · 5179 · 8123 · 14173 · 25733 · 37337 |
| 11 | $g(11)\ge 247$ | 244 | 199 · 38501 · 551843 · 27628493 · 211592299 · 537108223 · 965539559 · 1520238737 · 1932775747229 · 6551343734119 · 2331257879880397849 |
| 13 | $g(13)\ge 634$ | 598 | 631 · 403289 · 10090369 · 1278396191 · 14297653859 · 48056761309 · 88179255809 · 119530943069 · 159416555047 · 22291101447434707858603 · 26197891592991006126101 · 3849301989731626810790293933329257 · 669852464183957833315290597632379500353952231 |

Each line is a finite statement: the listed numbers are distinct primes, and when the $2^k$ divisors of their product are sorted, exactly the stated number of consecutive pairs are coprime.

## What is not claimed

- Nothing about the exact values of $g(9)$, $g(10)$, $g(11)$, $g(13)$. These are lower bounds only.
- Nothing for $k=12$ or $k\ge14$: we did not search there long enough to beat the published values (see below).
- Nothing about the asymptotic growth of $g(k)$, which stays open.
- No new method. The witnesses come from a randomized local search; how they were found plays no role in checking them.

## Previous work (checked 22 December 2026)

- **Exact values.** $g(1),\dots,g(7)=1,2,4,7,13,22,38$ ([farilyaz, solved-conjectures PR 1324](https://github.com/1337isnot1337/solved-conjectures/pull/1324); [farilyaz/MathProofs](https://github.com/farilyaz/MathProofs/tree/main/conjectures/erdos-1100)) and $g(8)=62$ ([Foundation-0/math0, studies/erdos_1100_1095](https://github.com/Foundation-0/math0/tree/main/studies/erdos_1100_1095)).
- **Previous lower bounds at these sizes.** $k=9$: 97, from the witness `7 47 127 541 1103 1571 1949 2179 5230403` listed by farilyaz (it improved an earlier 96). $k=10$: no explicit witness is listed there, but farilyaz's structured family with multiples $B=(1,2,4)$ (`STRUCTURED.md`: weights $bR$ for $b\in B$ and $2R-3\cdot2^i$, $R=2^{k-3}$) gives 154 at $k=10$ and 244 at $k=11$; we evaluated it ourselves (`compare_families.py`), since its table starts at $k=13$. The same family gives 96 at $k=9$. Other constructions give less: 142 and 223 at $k=10,11$ from the five-coordinate family of Foundation-0/math0 (`fibonacci.md`), 117 and 186 from Yi Yu's $2F_k+k-3$ ([Zenodo 24730631](https://doi.org/10.5281/zenodo.24730631)).
- **$k=13$.** The $B=(1,2,4)$ family gives 598 (farilyaz's table) and farilyaz lists an explicit witness with 597; Foundation-0/math0's family gives 587.
- **Not improved here.** At $k=12$ the $B=(1,2,4)$ family gives 382 and farilyaz lists an explicit witness with 405. Our best at $k=12$ was 382. For $k\ge14$ the families in farilyaz's `STRUCTURED.md` table (938 at $k=14$ and more) stand; we did not search there.
- **Asymptotics.** $(\sqrt2+o(1))^k<g(k)$ (Erdős–Simonovits, announced in [Er81h]), $g(k)\le 3(3\cdot2^{-2/3})^k$ (Erdős–Tenenbaum 1989), and golden-ratio lower bounds $g(k)\gg\varphi^k$ by several authors (Chevyrev–Searles–Slinko 2013 via flippable pairs; M. Ross, Zenodo 2026; Yi Yu, Zenodo 2026).

We searched erdosproblemaday.com (submissions and report for #1100), Zenodo, GitHub code and repositories, the openai/math repository, the plasma-ai/erdos wiki, Foundation-0/math0 and 1337isnot1337/solved-conjectures. arXiv's search interface and erdosproblems.com could not be read from our environment. "Previous best" means the best we found in those sources, not a proof that nothing better exists.

## How to check (seconds, standard tools only)

```sh
python3 -I verify.py        # Python 3, standard library only
node verify_node.mjs        # Node.js, BigInt; written separately, shares no code with verify.py
```

Both read `witnesses.json`, where the primes are stored as decimal strings so that no JSON reader rounds them. Each one proves every claimed prime: by a strong probable-prime test to the first 13 (Python) or 12 (JavaScript) prime bases where that test is known to be deterministic ($<3.3\cdot10^{24}$, resp. $<3.18\cdot10^{23}$), and above that (two primes of the $k=13$ witness) by Pocklington's criterion with a certificate $(q,a)$ stored in `witnesses.json`: $q$ is a prime below that bound with $q\mid p-1$ and $q^2>p$, $a^{p-1}\equiv1$ and $\gcd(a^{(p-1)/q}-1,p)=1$. Then each one checks that the primes are distinct, forms all $2^k$ divisors as exact integers, sorts them, and counts adjacent pairs with gcd 1.

`verify.py` also runs controls before the witnesses: it must reproduce the known values $\tau_\perp(30)=4$, $\tau_\perp(210)=7$, $\tau_\perp(14630)=13$ and $\tau_\perp(4405245)=22$ (the first four also by brute-force divisor listing), and it must reject a composite factor, a repeated prime, a wrong count and a corrupted Pocklington certificate. Changing any count in `witnesses.json` makes both checkers fail.

`python3 -I compare_families.py` recomputes the values of the published families at $k=9,\dots,13$ (96, 154, 244, 382, 598 for $B=(1,2,4)$).

Expected output of `verify.py`:

```
k =  9: n = 66466092773249746558385579489 has 101 coprime consecutive divisor pairs  => g(9) >= 101
k = 10: n = 79140871041243648870808745061799123 has 164 coprime consecutive divisor pairs  => g(10) >= 164
k = 11: n = 575232634984915899986698156166980714644759398448334212527309394662074772691346242800208776828044909 has 247 coprime consecutive divisor pairs  => g(11) >= 247
k = 13: n = 5706590876096836849146663456355976717653068959021814616524691289596441405248668235922447728969083903471965642263796117039355613983148439739279743097486089961518273021335105926658502068460345654208312917 has 634 coprime consecutive divisor pairs  => g(13) >= 634
PASS
```

## How the witnesses were found (not needed for checking)

`search/hp.cpp` runs simulated annealing over sets of $k$ primes below a bound, scoring each set by sorting subset sums of $\log p$ (doubles). `search/sw.cpp` does the same over positive integer weights, changing one weight at a time to values just above or below differences of subset sums of the others. `search/w2p.py` turns an integer weight vector into primes $p_i\approx e^{s w_i}$ and keeps the result only if the exact count matches. The $k=9$ and $k=10$ witnesses came from `hp.cpp` (prime bounds 30000 and 40000). The $k=11$ witness came from `sw.cpp` started at the $B=(1,2,4)$ family weights (score 244), which reached 247 with the integer weights `1045667 2922753 4188713 2801853 2093927 2048969 1990883 1898623 1696995 1309411 524513`; `w2p2.py` (rounding with smallest prime near $10^{2.3}$) gave the primes in the table. The $k=13$ witness also came from `sw.cpp` started at the $B=(1,2,4)$ family (598), reaching 634 with weights `16783085 33540125 67119769 134207941 100553854 66909787 33165719 32770173 31980925 30404627 27265145 20969533 8383135`; `w2p3.py` rounded them to primes with smallest prime near $10^{2.8}$, building the two largest primes as $2tq+1$ so that they come with Pocklington certificates.

## Use of AI

Claude Opus 5.5 (Anthropic), running as Claude Code, chose the problem, searched the literature, wrote the search programs and both checkers, found the witnesses, and drafted this note. Iván Fuentes directed the work and set the verification requirements. He did not check the computations himself.
