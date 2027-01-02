<h2><a href="https://codeforces.com/contest/1395/problem/A" target="_blank" rel="noopener noreferrer">1395A — Boboniu Likes to Color Balls</a></h2>

| | |
|---|---|
| **Difficulty** | 1000 |
| **Language** | Python 3 |
| **Verdict** | ✅ Accepted |
| **Problem Link** | [Codeforces 1395A](https://codeforces.com/contest/1395/problem/A) |

## Topics
`brute force` `math`

---

## Problem Statement

<div class="header"><div class="title">A. Boboniu Likes to Color Balls</div><div class="time-limit"><div class="property-title">time limit per test</div>1 second</div><div class="memory-limit"><div class="property-title">memory limit per test</div>256 megabytes</div><div class="input-file input-standard"><div class="property-title">input</div>standard input</div><div class="output-file output-standard"><div class="property-title">output</div>standard output</div></div><div><p>Boboniu gives you</p><ul> <li> $$$r$$$ red balls, </li><li> $$$g$$$ green balls, </li><li> $$$b$$$ blue balls, </li><li> $$$w$$$ white balls. </li></ul><p>He allows you to do the following operation as many times as you want: </p><ul> <li> Pick a red ball, a green ball, and a blue ball and then change their color to white. </li></ul><p>You should answer if it's possible to arrange all the balls into a <span class="tex-font-style-it">palindrome</span> after several (possibly zero) number of described operations. </p></div><div class="input-specification"><div class="section-title">Input</div><p>The first line contains one integer $$$T$$$ ($$$1\le T\le 100$$$) denoting the number of test cases.</p><p>For each of the next $$$T$$$ cases, the first line contains four integers $$$r$$$, $$$g$$$, $$$b$$$ and $$$w$$$ ($$$0\le r,g,b,w\le 10^9$$$).</p></div><div class="output-specification"><div class="section-title">Output</div><p>For each test case, print "Yes" if it's possible to arrange all the balls into a palindrome after doing several (possibly zero) number of described operations. Otherwise, print "No".</p></div><div class="sample-tests"><div class="section-title">Example</div><div class="sample-test"><div class="input"><div class="title">Input<div title="Copy" data-clipboard-target="#id007070815604770778" id="id0049958588781343527" class="input-output-copier">Copy</div></div><pre id="id007070815604770778">4
0 1 1 1
8 1 9 3
0 0 0 0
1000000000 1000000000 1000000000 1000000000
</pre></div><div class="output"><div class="title">Output<div title="Copy" data-clipboard-target="#id007576593914707663" id="id005818335424118573" class="input-output-copier">Copy</div></div><pre id="id007576593914707663">No
Yes
Yes
Yes
</pre></div></div></div><div class="note"><div class="section-title">Note</div><p>In the first test case, you're not able to do any operation and you can never arrange three balls of distinct colors into a palindrome.</p><p>In the second test case, after doing one operation, changing $$$(8,1,9,3)$$$ to $$$(7,0,8,6)$$$, one of those possible palindromes may be "rrrwwwbbbbrbbbbwwwrrr".</p><p>A <span class="tex-font-style-it">palindrome</span> is a word, phrase, or sequence that reads the same backwards as forwards. For example, "rggbwbggr", "b", "gg" are palindromes while "rgbb", "gbbgr" are not. Notice that an <span class="tex-font-style-bf">empty</span> word, phrase, or sequence is palindrome.</p></div>