# Lab 09 · How noisy is POMM? Fit a line with NumPy

In Lab 07 you found that POMM moved −37.7 mm east and +10.5 mm north between 27 and 29 September 2004. Is that a big number? Daily GNSS positions wobble from day to day even when nothing happens. Today you will measure that wobble for POMM in the five years **before** the earthquake.

The station also moves steadily the whole time, because the Pacific and North American plates slide past each other. That steady motion is not noise. So we will fit a straight line through the positions, remove it, and measure the spread of what is left.

**This lab works differently from Labs 07 and 08.** There is no prepared code to read. You start from an almost empty file and write every line yourself, one short step at a time. Run the script after every step and compare what it prints with the checkpoint in this handout. If they match, go on. If they don't, fix that step before you add the next one.

You will use **NumPy**, the library that pandas is built on. A NumPy array is a column of numbers that you can do arithmetic on all at once.

## Before you start · 5 minutes

1. Copy `POMM.NA.tenv3` from your `Lab07/data/` folder into `Lab09/data/`. If you don't have it, download it again: [POMM.NA.tenv3](https://geodesy.unr.edu/gps_timeseries/IGS20/tenv3/NA/POMM.NA.tenv3). It is about 9,650 lines long. The `.gitignore` keeps it out of your repository.
2. Open a terminal **in the `Lab09` folder** and run the starter. It prints nothing yet. That's fine.

```bash
python pomm_noise.py
```

If you later see `FileNotFoundError: data/POMM.NA.tenv3`, your terminal is in the wrong folder. Run `pwd` to check where you are, then `cd` into `Lab09`.

## Look at the file first · 5 minutes

Open `data/POMM.NA.tenv3` in your editor. The first line names the columns. Every other line is one day. Count the columns of a data line, starting from 0:

| Column number | Header | What it holds |
|---:|---|---|
| 2 | `yyyy.yyyy` | The date as a decimal year, for example `2004.7392` for 27 September 2004 |
| 7 | `_e0(m)` | Whole metres of the east position |
| 8 | `__east(m)` | The rest of the east position, in metres |
| 10 | `_north(m)` | The rest of the north position, in metres |

The file has more than 9,000 lines and 23 columns. That does not make it harder to read: the code to read 9,000 lines is the same as the code to read 3.

**Predict.** Sketch on paper what east position against time looks like from 1999 to September 2004. In Lab 07 POMM moved west in the earthquake. Which way do you think it drifts in the years before?

## A. NumPy warm-up · 20 minutes

Open `numpy_warmup.py`. Write each part below the matching comment, then run `python numpy_warmup.py`. **Before you run each part, write down what you expect it to print.**

Start with `import numpy as np` at the top. Everyone writes `np`, so you will see it in every example online.

**W1. A list and an array.** Make a list `values = [1.0, 2.0, 3.0]` and print `values * 2`. Then make an array `a = np.array(values)` and print `a * 2`, `a * 1000` and `a + a`. What is different?

**W2. One number from many.** Print `len(a)`, `np.mean(a)` and `np.std(a)`. Check the standard deviation by hand. Subtract the mean from each value, square, average the squares, then take the square root.

**W3. Pick by position.** Print `a[0]`, `a[-1]` and `a[:2]`.

**W4. Pick with a mask.** Make `big = a > 1.5` and print it. Then print `a[big]` and `big.sum()`. What does `True` count as?

**W5. A table is a 2D array.** Type in this small table:

```python
table = np.array([
    [2004.1, 0.51, 1.08],
    [2004.2, 0.50, 1.09],
    [2004.3, 0.49, 1.10],
])
```

Print `table.shape`, `table[:, 0]` and `table[1, :]`. Inside the brackets, the first number picks rows and the second picks columns. A colon `:` means "all of them".

**W6. Fit a line.** Make `t = np.array([0.0, 1.0, 2.0])` and `x = np.array([1.0, 3.0, 5.0])`. These points lie exactly on x = 2t + 1. Run

```python
slope, intercept = np.polyfit(t, x, 1)
```

and print both. The `1` asks for a straight line, which is a polynomial of degree 1. The time goes first and the value goes second.

**Checkpoint:** `a * 2` gives `[2. 4. 6.]`, but `values * 2` gives a list of six items. `np.std(a)` is `0.816…`. W6 prints values very close to `2.0` and `1.0`.

## B. Read the long record · 15 minutes

Now open `pomm_noise.py`. Each numbered comment is one step. Write your code under it and run after every step.

**Step 1. Read three columns.** Import NumPy and Matplotlib (`import matplotlib.pyplot as plt`). Then read the file:

```python
data = np.loadtxt("data/POMM.NA.tenv3", skiprows=1, usecols=(2, 8, 10))
```

`skiprows=1` skips the header line. `usecols` picks the decimal year, east and north columns, and ignores the other 20. Print `data.shape` and the first three rows (`data[:3]`).

**Checkpoint:** shape `(9654, 3)` for the course snapshot. A newer download will have more rows. The first row starts with `1999.6386`.

**Why can we skip column 7?** For POMM, the whole metres of east are `1946` on every line. Check this in one line: load only `usecols=7` and print `np.unique(...)` of it. A value that never changes does not affect the spread, so we can leave it out.

**Step 2. Name the columns and convert to millimetres.** Use what you practised in W5. Make `year` from column 0 of `data`. Make `east_mm` from column 1 multiplied by 1000, and `north_mm` from column 2 multiplied by 1000. Each is one line, and each converts all 9,654 values at once.

**Step 3. Keep only the days before the earthquake.** The earthquake day, 28 September 2004, is `2004.742` in the year column. Make a mask `before = year < 2004.742`, the same way as in W4. Print `before.sum()`. Then make `t = year[before]` and `east = east_mm[before]`. Print the first and last value of `t`.

  **Checkpoint:** 1815 days. `t` runs from `1999.6386` to `2004.7392` (27 September 2004). If you get 1816, you used `<=` and included the earthquake day.

## C. Plot the raw positions · 10 minutes

**Step 4.** Plot `east` against `t` with small dots:

```python
plt.plot(t, east, ".", markersize=2)
```

Add an x label, a y label (with units) and a title. Save it with `plt.savefig("results/east_raw.png")` and then call `plt.close()`. Open the PNG.

Compare it with your sketch. Which way is POMM drifting? Lay a ruler on the screen and roughly estimate the drift in mm per year. Write it in your notes.

## D. Fit and remove the line · 20 minutes

**Step 5. Fit.** Use `np.polyfit` the same way as in W6, with `t` and `east`. Print the slope and the intercept.

**Checkpoint:** slope −23.817 mm/yr. Compare it with your ruler estimate. Is the sign right? The intercept is a strange-looking number. Ask yourself what year it is the position for.

**Step 6. Remove the line.** Make `trend = slope * t + intercept`. This is one line, but it calculates the trend for all 1815 days. Then make `residual = east - trend`. Plot `residual` against `t` the same way as in step 4. Add a horizontal line at zero with `plt.axhline(0, color="black")` and save it as `results/east_residual.png`.

Look at the residual plot carefully. Is what's left just random scatter? Write down two things you notice.

## E. Measure the spread · 10 minutes

**Step 7.** Print `np.std(east)` and `np.std(residual)`.

**Checkpoint:** raw east 35.239 mm. Detrended east **5.501 mm**.

Why is the first number so much bigger? Which one describes how much POMM wobbles from day to day?

**Step 8. Let the program check itself.** Add two `assert` lines. You used these in Lab 04. One checks that the slope is within 0.01 of −23.817. The other checks that the residual standard deviation is within 0.01 of 5.501. Use `abs(...) < 0.01` in each. Then print `"East checks passed."` If you change something later and break the calculation, the script will stop and tell you.

**Discuss before you leave.** The earthquake moved POMM −37.7 mm east. How many times larger is that than 5.5 mm? Would you believe a 5 mm "offset"? What about 15 mm?

## Homework · 60–90 minutes

Keep working in `pomm_noise.py`, below step 8.

### H1. Turn steps 5 and 6 into a function and test it · 20–25 minutes

Write a function `detrend(t, x)` that fits a line and returns three things: `slope, intercept, residual`. It needs about four lines.

Before you use it on real data, test it on numbers you can work out by hand. Write the expected answers in your notes **before** you run the tests.

1. `t = [0, 1, 2]` and `x = [1, 3, 5]`. The points lie exactly on a line. What should the slope, the intercept and every residual be? Write `assert` lines for all three. For the residuals, `np.all(np.abs(residual) < 1e-9)` checks every value at once.
2. `t = [0, 1, 2]` and `x = [1, 4, 5]`. Only the middle point has moved up. The slope is still 2 and the intercept is 4/3. Work out the three residuals and their standard deviation by hand. Then assert that the function's `np.std(residual)` matches to 0.0001.
3. Call `detrend(t, east)` and assert that its residual standard deviation equals the one from step 7. Now you know the function agrees with the code you already checked.

Remember to make the test inputs NumPy arrays, for example `np.array([0.0, 1.0, 2.0])`.

### H2. Do north with your function · 10–15 minutes

Make `north = north_mm[before]`, call `detrend`, and print the slope, the raw standard deviation and the detrended standard deviation. Save the north residual plot as `results/north_residual.png`.

**Checkpoint:** north slope +28.993 mm/yr, detrended standard deviation 3.988 mm.

East is negative and north is positive. Which direction is POMM drifting on a map? Compare it with the direction of the Pacific plate relative to North America.

### H3. Is the earthquake offset bigger than the noise? · 10 minutes

Divide the Lab 07 offsets (37.706 mm east, 10.535 mm north) by your detrended standard deviations from steps 7 and H2. Record both ratios. Which component of the earthquake offset do you trust more, and why?

### H4. A second station: CRBT after 2005 · 20 minutes

POMM is one station. CRBT is another GNSS station in the same part of California. Its record starts in 2001 and contains a large jump at the end of 2003, caused by an earthquake, so one straight line does not fit the whole record. Here you use only the days from 1 January 2005 onward, and ask how well one straight line describes more than twenty years.

**Predict.** Before you run anything, write down whether the detrended spread of CRBT after 2005 will be larger or smaller than POMM's 5.5 mm east, and whether the slope will have the same signs as POMM.

1. **Inspect the CRBT file.** It is the same kind of file as POMM, with the same 23 columns, so the same `usecols` work. The `.gitignore` keeps it out of your repository.
2. **Read it.** Read columns 2, 8 and 10 as in step 1. Make `year_c`, `east_c_mm` and `north_c_mm`, in millimetres, as in step 2. Print the shape. **Checkpoint:** `(9069, 3)` for the course snapshot, and the first row starts with `2001.7002`.
3. **Keep the days from 2005 onward.** Make a mask `after = year_c >= 2005.0`. Print `after.sum()`. Make `tc`, `east_c` and `north_c` from the days where the mask is true. Print the first and last value of `tc`. **Checkpoint:** 7939 days, from `2005.0130` to `2026.8693` (14 November 2026).
4. **Detrend both components** with your `detrend` function from H1. For east and for north, print the slope, the standard deviation before detrending and the standard deviation after.
5. **Plot the residuals.** Plot `east_c` and `north_c` residuals against `tc` in one figure, with small dots, and give each a `label="east"` or `label="north"`. Add `plt.axhline(0, color="black")`, an x label, a y label with units, a title and `plt.legend()`. Save it as `results/crbt_residual.png`, then call `plt.close()`.
6. **Let the program check itself.** Add `assert` lines as in step 8: the two slopes and the two detrended standard deviations must be within 0.01 of the checkpoint values below. Then print `"CRBT checks passed."`

| | Slope (mm/yr) | Standard deviation before (mm) | Standard deviation after (mm) |
|---|---:|---:|---:|
| East | −26.878 | 168.827 | 2.486 |
| North | +34.763 | 218.347 | 2.842 |

