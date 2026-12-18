# [Unrated] Untie - 29783 

[문제 링크](https://acmicpc.net/problem/29783) 

### 성능 요약

메모리: 13728 KB, 시간: 467 ms, 언어: Python 3, 점수: 29점

### 분류

분류 없음

### 제출 일자

2026년 12월 18일 22:15:14

### 문제 설명

<p>A group of people are sitting in a circle, playing a special version of rock, paper, scissors. In this game, each person chooses <a href="https://en.wikipedia.org/wiki/Rock_paper_scissors" target="_blank">rock, paper, or scissors</a> in secret and then everyone reveals their choice to everyone else. Each person then compares their selection to their two neighbors, and can win, lose, or tie against each of them independently. The only way to tie is when both people make the same choice.</p>

<p>You want to make it so that no game is a tie. For each player, you can let them keep their choice, or you can ask them to change to any of the other two options (you choose to which one). What is the minimum number of people you need to request a change from to ensure that there are no ties between neighbors after those changes are made?</p>

### 입력 

 <p>The first line of the input gives the number of test cases, $\mathbf{T}$. $\mathbf{T}$ lines follow. Each line represents a test case and contains a string $\mathbf{C}$. The $i$-th character of $\mathbf{C}$ represents the original choice of the $i$-th person in clockwise order using an uppercase <code>R</code> to mean rock, an uppercase <code>P</code> to mean paper, and an uppercase <code>S</code> to mean scissors.</p>

### 출력 

 <p>For each test case, output one line containing <code>Case #x: y</code>, where $x$ is the test case number (starting from 1) and $y$ is the minimum number of changes that are required such that no two neighbors end up with the same choice.</p>

### 서브태스크 1 (9점)

<ul>
<li>$3 \le$ the length of $\mathbf{C} \le 10$.</li>
</ul>

### 서브태스크 2 (20점)

<ul>
<li>$3 \le$ the length of $\mathbf{C} \le 1000$.</li>
</ul>

