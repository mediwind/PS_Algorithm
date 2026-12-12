# [Gold IV] Homework Help - 32794 

[문제 링크](https://acmicpc.net/problem/32794) 

### 성능 요약

메모리: 6376 KB, 시간: 83 ms, 언어: Python 3

### 분류

애드 혹, 다이나믹 프로그래밍

### 제출 일자

2026년 12월 12일 23:46:00

### 문제 설명

<p>Alice was recently given a homework assignment to write a program that would output the number of inversions in any subarray of a given permutation. She happily turned it in and got full marks on her assignment. The next week, their homework assignment was to find the length of the longest increasing subsequences in the same array. Unfortunately, Alice had already thrown away the paper that contained the permutation she needed.</p>

<p>Luckily, this permutation was stored in the program she wrote. Unfortunately, she is now only able to query for the number of inversions in the subarrays of the permutation. As class is close to starting, she asks you for help to solve this problem in a timely manner. </p>

<p>A sequence $a$ is a subsequence of an array $b$ if it is possible to delete some (possibly zero) elements from $b$ to get $a$. A sequence is increasing if every element is strictly greater than all preceding ones, and the LLIS of an array is the length of the longest increasing subsequence.</p>

### 입력 

 Empty

### 출력 

 Empty

### 인터랙션

<p>This is an interactive problem.</p>

<p>Interaction starts by reading a single integer $n$ ($1 \le n \le 10^3$), the length of the permutation $p$.</p>

<p>You are then able to make at most $n$ queries of the form <code>? l r</code> where $1 \le l \le r \le n$. Each query should be on a single line. After each query, read in a single integer, the number of inversions in the subarray $[l, r]$. An inversion is a pair of integers $(x, y)$ where $l \le x &lt; y \le r$ and $p_x &gt; p_y$.</p>

<p>When you have determined the LLIS, output the answer in the form: <code>! ans</code> on a single line, where <code>ans</code> is the LLIS. After outputting the answer, your program should exit. If you attempt to read a response after outputting an answer, you will receive an arbitrary verdict.</p>

<p>Do not forget to flush the output after each query you output.</p>

<p>The interactor is not adaptive: When the interaction begins, the permutation $p$ is already determined. It is guaranteed that each integer from $1$ to $n$ appears exactly once.</p>

<p>If the interactor receives any invalid or unexpected input, the interactor will output $-1$ and then immediately terminate. Your program should cleanly exit in order to receive a Wrong Answer verdict, otherwise the verdict that it receives may be an arbitrary verdict indicating that your submission is incorrect.</p>

<p>If your program terminates before outputting the answer, your submission will receive an arbitrary verdict indicating that your submission is incorrect.</p>

<p>You are provided with a command-line tool for local testing. The tool has comments at the top to explain its use.</p>

### 첨부

<ul>
<li><a href="https://upload.acmicpc.net/7e2262d6-1c6f-4dad-a830-dbeb60d8940a/">testing_tool.py</a> ​​​​​​​</li>
</ul>

