# Lab 09 · How noisy is POMM?
# Run from the Lab09 folder:  python pomm_noise.py
# Write each step under its comment. Run after every step.

# ---------------------------------------------------------------- In class

# Step 1. Import NumPy and Matplotlib. Read columns 2, 8 and 10 with np.loadtxt.
#         Print the shape and the first three rows.


# Step 2. Make year, east_mm and north_mm from the three columns.


# Step 3. Keep the days before the earthquake (year < 2004.742).
#         Make t and east. Print how many days, and the first and last year.


# Step 4. Plot east against t. Save results/east_raw.png.


# Step 5. Fit a straight line with np.polyfit. Print slope and intercept.


# Step 6. Make trend and residual. Plot the residual. Save results/east_residual.png.


# Step 7. Print the standard deviation of east and of residual.


# Step 8. Add assert checks for the slope and the residual standard deviation.


# ---------------------------------------------------------------- Homework

# H1. Write detrend(t, x) and test it on hand-worked examples.


# H2. Detrend the North component with your function. Save results/north_residual.png.


# H3. Divide the Lab 07 offsets by your standard deviations.


# H4. Read data/CRBT.NA.tenv3 and keep the days from 2005.0 onward. Detrend east and north
#     with your function. Plot both residuals. Save results/crbt_residual.png.
