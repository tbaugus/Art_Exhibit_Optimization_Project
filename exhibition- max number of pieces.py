# -*- coding: utf-8 -*-
"""
Case Study 2: The Exhibition — Question 1 (Maximize number of pieces).

San Francisco Museum of Modern Art curation. Josh Riggs funds the exhibit
($4M budget); Celeste McKenzie represents museum interests. This BIP selects
which pieces to display so as to maximize the number of pieces, subject to
budget, art-preference, and space constraints.

Assumptions (see report): Display/insurance costs not in budget; Josh's
own pieces (x31–x34) are informational only and not charged to this budget;
artist gender assumed from names.

Author: Tabitha Baugus
"""
from pulp import LpProblem, LpVariable, LpMaximize, LpStatus, value

# big-M for indicator constraints (consistent across exhibition models)
M = 1000000

# ---------------------------------------------------------------------------
# Problem: maximize number of pieces displayed (binary: include or exclude each)
# ---------------------------------------------------------------------------
prob = LpProblem("The Exhibition, Max pieces", LpMaximize)

# Binary decision variables: x_i = 1 if piece i is displayed, 0 otherwise.
# Naming: x01–x34 map to assignment piece list (e.g. x01=Perfection, x34=Dreams).
x1 = LpVariable('x01_Perfection', cat = "Binary")
x2 = LpVariable('x02_Burden', cat = "Binary")
x3 = LpVariable('x03_Equalizer', cat = "Binary")
x4 = LpVariable('x04_Chaos', cat = "Binary")
x5 = LpVariable('x05_Control', cat = "Binary")
x6 = LpVariable('x06_Domestication', cat = "Binary")
x7 = LpVariable('x07_Innocence', cat = "Binary")
x8 = LpVariable('x08_Aging_Earth', cat = "Binary")
x9 = LpVariable('x09_Wasted', cat = "Binary")
x10 = LpVariable('x10_Void', cat = "Binary")
x11 = LpVariable('x11_Sun', cat = "Binary")
x12 = LpVariable('x12_Beyond', cat = "Binary")
x13 = LpVariable('x13_Pioneers', cat = "Binary")
x14 = LpVariable('x14_Serenity', cat = "Binary")
x15 = LpVariable('x15_Calm', cat = "Binary")
x16 = LpVariable('x16_Storefront', cat = "Binary")
x17 = LpVariable('x17_Harley', cat = "Binary")
x18 = LpVariable('x18_Consumerism', cat = "Binary")
x19 = LpVariable('x19_Reflection', cat = "Binary")
x20 = LpVariable('x20_Trojan', cat = "Binary")
x21 = LpVariable('x21_Rick', cat = "Binary")
x22 = LpVariable('x22_Rick2', cat = "Binary")
x23 = LpVariable('x23_Rick3', cat = "Binary")
x24 = LpVariable('x24_Wisdom', cat = "Binary")
x25 = LpVariable('x25_Superior', cat = "Binary")
x26 = LpVariable('x26_Living', cat = "Binary")
x27 = LpVariable('x27_Violin', cat = "Binary")
x28 = LpVariable('x28_Fruit_Bowl', cat = "Binary")
x29 = LpVariable('x29_Namesake', cat = "Binary")
x30 = LpVariable('x30_Narcissism', cat = "Binary")
x31 = LpVariable('x31_Glitters', cat = "Binary")
x32 = LpVariable('x32_Rock', cat = "Binary")
x33 = LpVariable('x33_Winding_Road', cat = "Binary")
x34 = LpVariable('x34_Dreams', cat = "Binary")
# Auxiliary binaries for "at least one wire sculpture" and "at least one computer drawing"
# (used in linking constraint: include wire sculpture iff include computer drawing)
y1 = LpVariable('1+ wire sculpture', cat = "Binary")
y2 = LpVariable('1+ computer drawing', cat = "Binary")

# Objective: maximize total number of pieces displayed
prob += x1+x2+x3+x4+x5+x6+x7+x8+x9+x10+x11+x12+x13+x14+x15+x16+x17+x18+x19+x20+x21+x22\
    +x23+x24+x25+x26+x27+x28+x29+x30+x31+x32+x33+x34, "Z"


# =============================================================================
# Constraints (Josh's and Celeste's requirements + museum space)
# =============================================================================
# Budget: Josh's $4M. Costs in $000 (e.g. 300 = $300,000). x31–x34 (Josh's pieces) not in budget.
prob += 300*x1 + 250*x2 + 125*x3 + 400*x4 + 500*x5 + 400*x6 + 550*x7 + 700*x8 + 575*x9 + \
150*x10 + 150*x11 + 650*x12 + 650*x13 + 200*x14 + 225*x15 + 850*x16 + 750*x17 + 400*x18 + \
175*x19 + 450*x20 + 500*x21 + 500*x22 + 500*x23 + 250*x24 + 350*x25 + 450*x26 + 400*x27 + \
400*x28 + 300*x29 + 300*x30 <= 4000

# --- Art preference constraints ---
# Exactly one collage (Wasted, Consumerism, Namesake, or Narcissism)
prob += x9+x18+x29+x30 == 1

# Include wire sculpture iff include computer drawing (y1, y2 link via big-M)
prob += x1+x2+x3 + M*(1-y1) >= 0
prob += x1+x2+x3 - M*(y1) <= 0

prob += x4+x5 + M*(1-y2) >= 0 
prob += x4+x5 - M*(y2) <= 0

prob += y1 - y2 == 0

# At least one of each painting type (assignment: photo-realistic, cubist, expressionist, watercolor, oil)
# Photo-realistic (Storefront, HarleyRick)
prob += x16+x17+x21 >= 1
# Cubist (Rick II, Study of a Violin, Study of a Fruit Bowl)
prob += x22+x27+x28 >= 1
# Expressionist (Rick III)
prob += x23 == 1
# Watercolor (Serenity, Calm, Glitters, Rock, Winding Road, Dreams)
# Redundant due to Josh and Candy constraints in report
prob += x14+x15+x31+x32+x33+x34 >= 1
# Oil (Void, Sun, Beyond, Pioneers, Living Land)
prob += x10+x11+x12+x13+x26 >= 1

# Twice as many paintings as other art forms (paintings = 2 * other)
z1 = x16+x17+x21+x22+x27+x28+x23+x14+x15+x31+x32+x33+x34+x10+x11+x12+x13+x26  # paintings
z2 = x1+x2+x3+x4+x5+x6+x7+x8+x9+x18+x19+x20+x24+x25+x29+x30  # other forms
prob += (z1/2) - z2 == 0
                                                                                      

# Artist-specific: all of Josh's paintings (x31–x34); both of Candy's (x14, x15)
prob += x31+x32+x33+x34 == 4
prob += x14+x15 == 2
# At least one from David (x16, x17); at least one from Rick (x21, x22, x23); equal count David = Rick
prob += x16+x17 >= 1
prob += x21+x22+x23 >= 1
prob += x16+x17 == x21+x22+x23
# At most one from Ziggy (x29, x30)
prob += x29+x30 <= 1

# Diversity: at least 1 female-created piece per 2 male-created (gender from names)
z3 = x4+x5+x6+x7+x14+x15+x18+x19+x20+x27+x28   # female
z4 = x1+x2+x3+x8+x9+x10+x11+x12+x13+x16+x17+x21+x22+x23+x24+x25+x26+x29+x30+x31+x32+x33+x34  # male
prob += 2*z3 - z4 >= 0

# Celeste's thematic requirements (assignment):
# Environmentalism: include either one or both of "Aging Earth" (x8) and "Wasted Resources" (x9)
prob += x8+x9 >= 1
# Native American rights: at least one piece by Bear Canton (Wisdom, Superior Powers, Living Land = x24,x25,x26)
prob += x24+x25+x26 >= 1
# Science: at least one of "Chaos Reigns," "Who Has Control," "Beyond," "Pioneers" (x4,x5,x12,x13)
prob += x4+x5+x12+x13 >= 1
# If "Narcissism" (x30) is displayed, "Reflection" (x19) must also be displayed
prob += x30 <= x19

# Museum space: 4 sculpture slots; 20 slots for other art types
prob += x1+x2+x3+x8+x19+x20 <= 4
prob += x4+x5+x6+x7+x9+x10+x11+x12+x13+x14+x15+x16+x17+x18+x21+x22+x23+x24+x25+x26+x27\
    +x28+x29+x30+x31+x32+x33+x34 <= 20

# ---------------------------------------------------------------------------
# Solve and report (optimal number of pieces, solution, slack, shadow price, reduced cost)
# ---------------------------------------------------------------------------
print(prob)

prob.solve()
print(LpStatus[prob.status])

for variable in prob.variables():
  print("{} = {}".format(variable.name, variable.varValue))

print("Optimal Function Value = {}".format(value(prob.objective)))

# Sensitivity: slack (e.g. budget slack = $25k; space slack = unused slots); shadow price
for name, c in prob.constraints.items():
    print("\n", name, ":", c, ", Slack=", c.slack, ", Shadow Price=", c.pi)

#reduced cost
for v in prob.variables():
    print("\n", v.name, "=", v.varValue, ", Reduced Cost=", v.dj)





