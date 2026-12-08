# Picking Numbers

Source: [HackerRank – Picking Numbers](https://www.hackerrank.com/challenges/picking-numbers/problem)

## Problem

Given an array of integers, find the longest subarray where the absolute difference between any two elements is less than or equal to `1`.

### Example

```
a = [1, 1, 2, 2, 4, 4, 5, 5, 5]
```

There are two subarrays meeting the criterion: `[1, 1, 2, 2]` and `[4, 4, 5, 5, 5]`. The maximum length subarray has `5` elements.

## Function Description

Complete the `pickingNumbers` function in `picking_numbers/__main__.py`.

`pickingNumbers` has the following parameter(s):

- `int a[n]`: an array of integers

### Returns

- `int`: the length of the longest subarray that meets the criterion

## Input Format

The first line contains a single integer `n`, the size of the array `a`.
The second line contains `n` space-separated integers, each an `a[i]`.

## Constraints

- `2 <= n <= 100`
- `0 < a[i] < 100`
- The answer will be `>= 2`.

## Sample Input 0

```
6
4 6 5 3 3 1
```

## Sample Output 0

```
3
```

### Explanation 0

We choose the following multiset of integers from the array: `{4, 3, 3}`. Each pair in the multiset has an absolute difference `<= 1` (i.e., `|4 - 3| = 1` and `|3 - 3| = 0`), so we print the number of chosen integers, `3`, as our answer.

## Sample Input 1

```
6
1 2 2 3 1 2
```

## Sample Output 1

```
5
```

### Explanation 1

We choose the following multiset of integers from the array: `{1, 2, 2, 1, 2}`. Each pair in the multiset has an absolute difference `<= 1` (i.e., `|1 - 2| = 1`, `|1 - 1| = 0`, and `|2 - 2| = 0`), so we print the number of chosen integers, `5`, as our answer.

## Hints

Stuck? Open one hint at a time. Try for a while before opening the next.

<details>
<summary>Hint 1</summary>

Read the samples again carefully. In Sample 1, which positions in the array do the chosen numbers come from? Are they all next to each other?

</details>

<details>
<summary>Hint 2</summary>

The word "subarray" is a bit misleading here. Does the order of the numbers in the array actually matter for the answer?

</details>

<details>
<summary>Hint 3</summary>

If every pair you pick can differ by at most 1, how many *different* values can end up in your group?

</details>

<details>
<summary>Hint 4</summary>

Imagine you knew how many times each number appears in the array. Could you work out the answer from just that?

</details>

## Running

Requires Python 3.12+ and [uv](https://docs.astral.sh/uv/).

```sh
echo "6
4 6 5 3 3 1" | uv run python -m picking_numbers
```

The answer is printed to stdout. If `OUTPUT_PATH` is set, as it is on HackerRank, the answer is written to that file instead.

## Testing

Tests live in `tests/test_picking_numbers.py` and use Python's built-in `unittest`, so nothing extra needs installing.

```sh
uv run python -m unittest -v
```

Most of the tests will fail until `pickingNumbers` is implemented. Your solution should not change the list it is given.
