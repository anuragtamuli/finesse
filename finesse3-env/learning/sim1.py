import finesse, matplotlib.pyplot as plt
from finesse.analysis.actions import Xaxis
finesse.init_plotting()

# ... model definition here ...
# Model
# --------------------------------------------------------------
# Creating the basic Finesse model object
base = finesse.Model() 

# Building an optical layout into the model
base.parse(""" 
l LI P=125
s s0 LI.p1 eom1.p1 L=0.1
mod eom1 f=6e6 midx=0.2
s s1 eom1.p2 PRM.p1 L=0.1

# Power recycling mirror
m PRM T=0.03 L=37.5u phi=90
s prc PRM.p2 bs1.p1 L=53

# Central beamsplitter
bs bs1 R=0.5 T=0.5 phi=0 alpha=45

# X-arm
s sx bs1.p3 ITMX.p1 L=4.5
m ITMX T=0.014 L=37.5u phi=89.997
s Lx ITMX.p2 ETMX.p1 L=3995
m ETMX T=0.01 L=37.5u phi=89.997

# Y-arm
s sy bs1.p2 ITMY.p1 L=4.45
m ITMY T=0.014 L=37.5u phi=3m
s Ly ITMY.p2 ETMY.p1 L=3995
m ETMY T=0.01 L=37.5u phi=3m

# Signal recycling mirror
s src bs1.p4 SRM.p1 L=50.525
m SRM T=0.2 L=37.5u phi=-90

""") 

# sol = model.run(Xaxis(model.l1.P, 'lin', 0, 1, 10))

# creating a 'deep' copy of the base model.
# This is recommended as changes made to this model does not effect the base model. This 
# is a good practice as it helps in debugging and studying different aspects of your model.

base2 = base.deepcopy()

# Adding detectors to the model
base2.parse(
""" 
# photodiodes (DC)
pd b1 ETMX.p2.o 
pd b2 ETMY.p2.o
# amplitude detector measuring the amplitude of light at a given frequency
ad b4ad PRM.p1.i f=eom1.f 
"""
)

# We run the model to test the outputs of the detector for the current configuration
sol = base2.run()
print(f"Power transmitted through the end mirrors, ETMX: {sol['b1']:.4} W, ETMY: {sol['b2']:.4} W")
print(f"Complex amplitude of one RF field component entering the interferometer:  {sol['b4ad']:.4}")
