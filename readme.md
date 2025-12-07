# Quera Exercises – Solutions and Explanations

This file includes explanations and answers for 5 programming exercises from the site **Quera.org**.

---

## **Exercise 1: Freedom of expression Day in Barareh**

**Link:** [https://quera.org/problemset/10162](https://quera.org/problemset/10162)

**Description:**
In this exercise, two groups (Bala Barareh and Payin Barareh) curse each other k times. It must be determined which group will be k in the output stage.
If step **K** belongs to Bala Barareh print `Bala Barare`. Otherwise print `Payin Barare`.

**Solution:**

```python
k = int(input())
if k % 2 == 0:
    print("Bala Barare")
else:
    print("Payin Barare")
```

---

## **Exercise 2: Two points, line**

**Link:** [https://quera.org/problemset/3414](https://quera.org/problemset/3414)

**Description:**
In this exercise, by receiving four inputs, it must be determined whether x and y are in the same row and column. If they are in the same row, print `Horizontal`, if they are in the same column, print `Vertical`, and otherwise print `Try again`.

**Solution:**

```python
s = input()
ms = s.strip().split(" ")
x1 = int(ms[0])
x2 = int(ms[1])
y1 = int(ms[2])
y2 = int(ms[3])

if x1 == y1:
    print("Vertical")
elif x2 == y2:
    print("Horizontal")
else:
    print("Try again")
```

---

## **Exercise 3: Tonight's homework, Bagher**

**Link:** [https://quera.org/problemset/10230](https://quera.org/problemset/10230)

**Description:**
In this exercise, given three inputs that are the angles of a triangle, if they are integers and non-negative and their sum is 180, print `Yes`, otherwise print `No`.

**Solution:**

```python
s = input()
ms = s.strip().split(" ")
a = int(ms[0])
b = int(ms[1])
c = int(ms[2])

if a != 0 and b != 0 and c != 0 and (a + b + c) == 180:
    print("Yes")
else:
    print("No")
```

---

## **Exercise 4: Iceman**

**Link:** [https://quera.org/problemset/3429](https://quera.org/problemset/3429)

**Description:**
In this exercise, by receiving a number, it shows what the temperature of the water inside the samovar is.

* Above 100 → `Steam`
* Below 0 → `Ice`
* Otherwise → `Water`

**Solution:**

```python
t = int(input())
if t > 100:
    print("Steam")
elif t < 0:
    print("Ice")
else:
    print("Water")
```

---

## **Exercise 5: A simple question**

**Link:** [https://quera.org/problemset/2885](https://quera.org/problemset/2885)

**Description:**
In this exercise, an input number is given that must be print the same number of times as the sentence `"man khoshghlab hastam"` .

**Solution:**

```python
a = int(input())
for i in range(1, a + 1):
    print("man khoshghlab hastam")
```