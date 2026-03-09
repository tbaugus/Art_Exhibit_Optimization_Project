# -*- coding: utf-8 -*-
"""
Case Study 2: The Exhibition — Question 2 (Minimize cost with ≥20 pieces).

Same setting as Question 1; Celeste requires at least 20 pieces for public interest.
Budget constraint is lifted. We minimize total cost of selected pieces while
satisfying the same art-preference and space constraints, plus a minimum
piece count of 20.

Assumptions: Same as Q1 (display/insurance not in cost; Josh's pieces x31–x34
informational / no cost in objective).

Author: Tabitha Baugus
"""
from pulp import LpProblem, LpVariable, LpMinimize, LpStatus, value

# big-M for indicator constraints (consistent across exhibition models)
M = 1000000

# ---------------------------------------------------------------------------
# Problem: minimize cost of displayed pieces, with ≥20 pieces and same art/space rules
# ---------------------------------------------------------------------------
prob = LpProblem("The Exhibition, Min. Cost", LpMinimize)

# Binary decision variables: same 34 pieces as Q1 (x01–x34); same auxiliary y1, y2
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
#auxillary variables
y1 = LpVariable('1+ wire sculpture', cat = "Binary")
y2 = LpVariable('1+ computer drawing', cat = "Binary")

# Objective: minimize total cost (costs in $000). x31–x34 (Josh's pieces) not in objective.
prob += 300*x1 + 250*x2 + 125*x3 + 400*x4 + 500*x5 + 400*x6 + 550*x7 + 700*x8 + 575*x9 + \
150*x10 + 150*x11 + 650*x12 + 650*x13 + 200*x14 + 225*x15 + 850*x16 + 750*x17 + 400*x18 + \
175*x19 + 450*x20 + 500*x21 + 500*x22 + 500*x23 + 250*x24 + 350*x25 + 450*x26 + 400*x27 + \
400*x28 + 300*x29 + 300*x30

# Celeste's requirement: at least 20 pieces in the exhibit
prob += x1+x2+x3+x4+x5+x6+x7+x8+x9+x10+x11+x12+x13+x14+x15+x16+x17+x18+x19+x20+x21+x22+x23+x24\
    +x25+x26+x27+x28+x29+x30+x31+x32+x33+x34 >= 20

# --- Same art-preference and space constraints as Question 1 ---
#include one collage
prob += x9+x18+x29+x30==1

#include one wire mesh sculpture if a computer generated drawing and vice versa
prob += x1+x2+x3 + M*(1-y1) >= 0
prob += x1+x2+x3 - M*(y1) <= 0

prob += x4+x5 + M*(1-y2) >= 0 
prob += x4+x5 - M*(y2) <= 0

prob += y1 - y2 == 0 

# At least one of each painting type (assignment: photo-realistic, cubist, expressionist, watercolor, oil)
# Photo-realistic (Storefront, HarleyRick)
prob += x16+x17+x21>=1
# Cubist (Rick II, Study of a Violin, Study of a Fruit Bowl)
prob += x22+x27+x28>=1
# Expressionist (Rick III)
prob += x23==1
# Watercolor (Serenity, Calm, Glitters, Rock, Winding Road, Dreams)
# Redundant due to Josh and Candy constraints in report
prob += x14+x15+x31+x32+x33+x34>=1
# Oil (Void, Sun, Beyond, Pioneers, Living Land)
prob += x10+x11+x12+x13+x26>=1

#twice number of paintings than other art forms
#paintings
z1 = x16+x17+x21+x22+x27+x28+x23+x14+x15+x31+x32+x33+x34+x10+x11+x12+x13+x26
#other forms
z2 = x1+x2+x3+x4+x5+x6+x7+x8+x9+x18+x19+x20+x24+x25+x29+x30
prob += (z1/2) - z2 == 0
                                                                                      

#all of josh's paintings
prob += x31+x32+x33+x34==4

#both of candy's paintings
prob += x14+x15==2

#at least one from david
prob += x16+x17>=1
#at least one from rick
prob += x21+x22+x23>=1
#equal number for david and rick
prob += x16+x17==x21+x22+x23

#one or less from ziggy
prob += x29+x30<=1

#1 female created per 2 male created art pieces
#female artists
z3 = x4+x5+x6+x7+x14+x15+x18+x19+x20+x27+x28
#male artists
z4 = x1+x2+x3+x8+x9+x10+x11+x12+x13+x16+x17+x21+x22+x23+x24+x25+x26+x29+x30+x31+x32+x33+x34
prob += 2*z3 - z4 >= 0

#environmentalism- (norm marson)
prob += x8+x9>=1

#native (bear canton)
prob += x24+x25+x26>=1

#science
prob += x4+x5+x12+x13>=1

# If "Narcissism" (x30) is displayed, "Reflection" (x19) must also be displayed
prob += x30 <= x19
 
#space constraints
#space for 4 sculptures
prob += x1+x2+x3+x8+x19+x20<=4

#space for 20 other art types
prob += x4+x5+x6+x7+x9+x10+x11+x12+x13+x14+x15+x16+x17+x18+x21+x22+x23+x24+x25+x26+x27+x28+x29+x30+x31\
    +x32+x33+x34<=20

# ---------------------------------------------------------------------------
# Solve and report (min cost, solution, sensitivity)
# ---------------------------------------------------------------------------
print(prob)

prob.solve()
print(LpStatus[prob.status])

for variable in prob.variables():
  print("{} = {}".format(variable.name, variable.varValue))

print("Optimal Function Value = {}".format(value(prob.objective)))
# Sensitivity: slack (e.g. C1 = pieces count; negative slack = exceeding minimum); shadow price
for name, c in prob.constraints.items():
    print("\n", name, ":", c, ", Slack=", c.slack, ", Shadow Price=", c.pi)
#reduced cost, both are zero, so both are profitable
for v in prob.variables():
    print("\n", v.name, "=", v.varValue, ", Reduced Cost=", v.dj)


