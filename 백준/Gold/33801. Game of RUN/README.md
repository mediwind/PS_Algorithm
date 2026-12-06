# [Gold IV] Game of RUN - 33801 

[문제 링크](https://acmicpc.net/problem/33801) 

### 성능 요약

메모리: 133332 KB, 시간: 790 ms, 언어: Python 3, 점수: 100점

### 분류

조합론, 다이나믹 프로그래밍, 수학

### 제출 일자

2026년 12월 06일 20:46:33

### 문제 설명

<p>Game of RUN은 Game of Go(바둑)와 비슷하지만 2차원의 정사각형 격자 대신에 1차원 격자를 사용하는 2인용 게임이다.</p>

<p>Game of RUN의 규칙은 다음과 같다.</p>

<ul>
<li>두 플레이어가 번갈아서 흑돌 또는 백돌을 격자 위에 원하는 만큼 놓는다. $0$개를 놓는 것도 허용된다.</li>
<li>한 가지 색깔의 돌이 1칸 이상의 연속한 구간을 차지할 때 그 구간 전체를 그룹이라고 하자. 흑돌 3개가 연달아 놓여 있다면 그 중 흑돌 2개나 1개만을 포함하는 구간은 그룹이 아니다. 이때, 모든 그룹은 적어도 하나의 빈 칸과 이웃하고 있어야 한다. 예를 들어, 아래와 같은 경우들은 각각 흑돌의 그룹과 백돌의 그룹이 빈 칸과 이웃하고 있지 않으므로 올바른 게임 상태가 아니다.</li>
</ul>

<p style="text-align: center;"><img alt="" src="https://upload.acmicpc.net/89604c57-9fd5-4532-bbf8-15425c505721/-/preview/" style="height: 100px; width: 800px;"></p>

<p>길이 $n$인 게임판에서 가능한 모든 서로 다른 게임 상태의 수를 $1 000 000 007$로 나눈 나머지를 구하시오.</p>

### 입력 

 <p>첫 번째 줄에 테스트 케이스의 개수 $T$가 주어진다.</p>

<p>그다음 $T$줄에 걸쳐서 정수 $n$의 값이 한 줄에 하나씩 주어진다.</p>

### 출력 

 <p>각 테스트 케이스에 대해 문제의 정답을 한 줄에 출력한다.</p>

### 서브태스크

<div class="table-responsive"><table class="table table-bordered td-middle subtask-table" style="width: 100%;"><thead><tr><th style="width: 5%;">번호</th><th style="width: 5%;">배점</th><th style="width: 90%;">제한</th></tr></thead><tbody><tr data-subtask-id="1"><td>1</td><td>10</td><td class="subtask-body"><p>$T \le 3, n \le 3$</p>
</td></tr><tr data-subtask-id="2"><td>2</td><td>15</td><td class="subtask-body"><p>$T \le 10, n \le 10$</p>
</td></tr><tr data-subtask-id="3"><td>3</td><td>20</td><td class="subtask-body"><p>$T \le 17, n \le 17$</p>
</td></tr><tr data-subtask-id="4"><td>4</td><td>25</td><td class="subtask-body"><p>$T \le 1000, n \le 1000$</p>
</td></tr><tr data-subtask-id="5"><td>5</td><td>30</td><td class="subtask-body"><p>추가적인 제약 조건이 없다.</p>
</td></tr></tbody></table></div>

