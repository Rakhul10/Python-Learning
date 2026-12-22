a = 1
b= 2
print (a)
print (B)

# PS C:\Users\admin\Downloads\python_learning\Python-Learning\Python basics> python -m pylint pylint_testing.py -r y
# ************* Module pylint_testing
# pylint_testing.py:4:0: C0304: Final newline missing (missing-final-newline)
# pylint_testing.py:1:0: C0114: Missing module docstring (missing-module-docstring)
# pylint_testing.py:1:0: C0103: Constant name "a" doesn't conform to UPPER_CASE naming style (invalid-name)
# pylint_testing.py:2:0: C0103: Constant name "b" doesn't conform to UPPER_CASE naming style (invalid-name)
# pylint_testing.py:4:7: E0602: Undefined variable 'B' (undefined-variable)


# Report
# ======
# 4 statements analysed.

# Statistics by type
# ------------------

# +---------+-------+-----------+-----------+------------+---------+
# |type     |number |old number |difference |%documented |%badname |
# +=========+=======+===========+===========+============+=========+
# |module   |1      |1          |=          |0.00        |0.00     |
# +---------+-------+-----------+-----------+------------+---------+
# |class    |0      |NC         |NC         |0           |0        |
# +---------+-------+-----------+-----------+------------+---------+
# |method   |0      |NC         |NC         |0           |0        |
# +---------+-------+-----------+-----------+------------+---------+
# |function |0      |NC         |NC         |0           |0        |
# +---------+-------+-----------+-----------+------------+---------+



# 6 lines have been analyzed

# Raw metrics
# -----------

# +----------+-------+------+---------+-----------+
# |type      |number |%     |previous |difference |
# +==========+=======+======+=========+===========+
# |code      |5      |83.33 |5        |=          |
# +----------+-------+------+---------+-----------+
# |docstring |0      |0.00  |NC       |NC         |
# +----------+-------+------+---------+-----------+
# |comment   |0      |0.00  |NC       |NC         |
# +----------+-------+------+---------+-----------+
# |empty     |1      |16.67 |1        |=          |
# +----------+-------+------+---------+-----------+



# Duplication
# -----------

# +-------------------------+------+---------+-----------+
# |                         |now   |previous |difference |
# +=========================+======+=========+===========+
# |nb duplicated lines      |0     |0        |=          |
# +-------------------------+------+---------+-----------+
# |percent duplicated lines |0.000 |0.000    |=          |
# +-------------------------+------+---------+-----------+



# Messages by category
# --------------------

# +-----------+-------+---------+-----------+
# |type       |number |previous |difference |
# +===========+=======+=========+===========+
# |convention |4      |4        |=          |
# +-----------+-------+---------+-----------+
# |refactor   |0      |0        |=          |
# +-----------+-------+---------+-----------+
# |warning    |0      |0        |=          |
# +-----------+-------+---------+-----------+
# |error      |1      |1        |=          |
# +-----------+-------+---------+-----------+



# % errors / warnings by module
# -----------------------------

# +---------------+-------+--------+---------+-----------+
# |module         |error  |warning |refactor |convention |
# +===============+=======+========+=========+===========+
# |pylint_testing |100.00 |0.00    |0.00     |100.00     |
# +---------------+-------+--------+---------+-----------+



# Messages
# --------

# +-------------------------+------------+
# |message id               |occurrences |
# +=========================+============+
# |invalid-name             |2           |
# +-------------------------+------------+
# |undefined-variable       |1           |
# +-------------------------+------------+
# |missing-module-docstring |1           |
# +-------------------------+------------+
# |missing-final-newline    |1           |
# +-------------------------+------------+




# -----------------------------------------------------------------------------------------------------
# Your code has been rated at 0.00/10 (previous run: 0.00/10, +0.00) -- below fail-under threshold (10)