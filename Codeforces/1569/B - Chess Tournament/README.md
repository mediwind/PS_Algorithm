<h2><a href="https://codeforces.com/contest/1569/problem/B" target="_blank" rel="noopener noreferrer">1569B — Chess Tournament</a></h2>

| | |
|---|---|
| **Difficulty** | 1000 |
| **Language** | Python 3 |
| **Verdict** | ✅ Accepted |
| **Problem Link** | [Codeforces 1569B](https://codeforces.com/contest/1569/problem/B) |

## Topics
`constructive algorithms`

---

## Problem Statement

<div class="header"><div class="title">B. Chess Tournament</div><div class="time-limit"><div class="property-title">time limit per test</div>2 seconds</div><div class="memory-limit"><div class="property-title">memory limit per test</div>256 megabytes</div><div class="input-file input-standard"><div class="property-title">input</div>standard input</div><div class="output-file output-standard"><div class="property-title">output</div>standard output</div></div><div><p>A chess tournament will be held soon, where $$$n$$$ chess players will take part. Every participant will play one game against every other participant. Each game ends in either a win for one player and a loss for another player, or a draw for both players.</p><p>Each of the players has their own expectations about the tournament, they can be one of two types:</p><ol> <li> a player wants not to lose any game (i. e. finish the tournament with <span class="tex-font-style-bf">zero losses</span>); </li><li> a player wants to win at least one game. </li></ol><p>You have to determine if there exists an outcome for all the matches such that all the players meet their expectations. If there are several possible outcomes, print any of them. If there are none, report that it's impossible.</p></div><div class="input-specification"><div class="section-title">Input</div><p>The first line contains a single integer $$$t$$$ ($$$1 \le t \le 200$$$) — the number of test cases.</p><p>The first line of each test case contains one integer $$$n$$$ ($$$2 \le n \le 50$$$) — the number of chess players.</p><p>The second line contains the string $$$s$$$ ($$$|s| = n$$$; $$$s_i \in \{1, 2\}$$$). If $$$s_i = 1$$$, then the $$$i$$$-th player has expectations of the first type, otherwise of the second type.</p></div><div class="output-specification"><div class="section-title">Output</div><p>For each test case, print the answer in the following format:</p><p>In the first line, print <span class="tex-font-style-tt">NO</span> if it is impossible to meet the expectations of all players.</p><p>Otherwise, print <span class="tex-font-style-tt">YES</span>, and the matrix of size $$$n \times n$$$ in the next $$$n$$$ lines.</p><p>The matrix element in the $$$i$$$-th row and $$$j$$$-th column should be equal to:</p><ul> <li> <span class="tex-font-style-tt">+</span>, if the $$$i$$$-th player won in a game against the $$$j$$$-th player; </li><li> <span class="tex-font-style-tt">-</span>, if the $$$i$$$-th player lost in a game against the $$$j$$$-th player; </li><li> <span class="tex-font-style-tt">=</span>, if the $$$i$$$-th and $$$j$$$-th players' game resulted in a draw; </li><li> <span class="tex-font-style-tt">X</span>, if $$$i = j$$$. </li></ul></div><div class="sample-tests"><div class="section-title">Example</div><div class="sample-test"><div class="input"><div class="title">Input<div title="Copy" data-clipboard-target="#id006055398226344302" id="id005270329728230356" class="input-output-copier">Copy</div></div><pre id="id006055398226344302">3
3
111
2
21
4
2122
</pre></div><div class="output"><div class="title">Output<div title="Copy" data-clipboard-target="#id00713570785451713" id="id0016712637147462184" class="input-output-copier">Copy</div></div><pre id="id00713570785451713">YES
X==
=X=
==X
NO
YES
X--+
+X++
+-X-
--+X
</pre></div></div></div>