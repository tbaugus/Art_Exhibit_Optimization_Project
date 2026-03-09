# -*- coding: utf-8 -*-
"""
Case Study 2: The Exhibition — Question 3 (Rita's patron).

Assignment: An influential patron of Rita Losky's work who chairs the Museum
Board of Directors learns that Celeste requires at least 20 pieces in the exhibit.
He offers to pay the minimum amount required on top of Josh's $4 million to
ensure that exactly 20 pieces are displayed and that all of Rita's pieces are
displayed. How much does the patron have to pay? Which pieces are displayed?

This model minimizes total cost subject to: exactly 20 pieces, all of Rita's
pieces (x4–x7) included, and museum space limits. No budget cap; Josh's pieces
(x31–x34) not in objective. Patron pays (optimal cost − $4M) in $000.

Author: Tabitha Baugus
"""
from pulp import LpProblem, LpVariable, LpMinimize, LpStatus, value

# Problem: minimize cost so patron pays the minimum on top of Josh's $4M
prob = LpProblem("The Exhibition, Rita's style", LpMinimize)

# Binary decision variables: same 34 pieces (x01–x34)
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

# Objective: minimize total cost (costs in $000). x31–x34 not in objective. Patron pays (optimal − 4000) in $000.
prob += 300*x1 + 250*x2 + 125*x3 + 400*x4 + 500*x5 + 400*x6 + 550*x7 + 700*x8 + 575*x9 + \
150*x10 + 150*x11 + 650*x12 + 650*x13 + 200*x14 + 225*x15 + 850*x16 + 750*x17 + 400*x18 + \
175*x19 + 450*x20 + 500*x21 + 500*x22 + 500*x23 + 250*x24 + 350*x25 + 450*x26 + 400*x27 + \
400*x28 + 300*x29 + 300*x30

# ensure exactly 20 pieces are displayed
prob += x1+x2+x3+x4+x5+x6+x7+x8+x9+x10+x11+x12+x13+x14+x15+x16+x17+x18+x19+x20+x21+x22+x23+x24\
    +x25+x26+x27+x28+x29+x30+x31+x32+x33+x34 == 20

# ensure all of Rita's pieces displayed (Chaos Reigns, Who Has Control?, Domestication, Innocence = x4,x5,x6,x7)
prob += x4 + x5 + x6 + x7 == 4

# Museum space limits (floor space for 4 sculptures; wall space for 20 other)
prob += x1+x2+x3+x8+x19+x20 <= 4
prob += x4+x5+x6+x7+x9+x10+x11+x12+x13+x14+x15+x16+x17+x18+x21+x22+x23+x24+x25+x26+x27+x28+x29+x30+x31\
    +x32+x33+x34 <= 20

print(prob)

prob.solve()
print(LpStatus[prob.status])

for variable in prob.variables():
  print("{} = {}".format(variable.name, variable.varValue))

print("Optimal Function Value = {}".format(value(prob.objective)))
#sensitivity analysis
for name, c in prob.constraints.items():
    print("\n", name, ":", c, ", Slack=", c.slack, ", Shadow Price=", c.pi)
    
#reduced cost
for v in prob.variables():
    print("\n", v.name, "=", v.varValue, ", Reduced Cost=", v.dj)
