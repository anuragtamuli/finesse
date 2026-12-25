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
laser l1 P=1 f=0 phase=0
space s1 l1.p1 m1.p1 L=1.0 nr=1.5
mirror m1 R=0.5 T=0.5 phi=180
""")

# creating a 'deep' copy of the base model.
# This is recommended as changes made to this model does not effect the base model. This 
# is a good practice as it helps in debugging and studying different aspects of your model.

baseDetectors = base.deepcopy() # base model

# Adding detectors to the model
baseDetectors.parse(
""" 
ad ad_t m1.p2.o l1.f # each mirror port has two parts -- going in(i) and out(o), and we need the ones going out
ad ad_r m1.p1.o l1.f
"""
)

# We run the model to test the outputs of the detector for the current configuration
sol = baseDetectors.run()

print("Amplitude of transmitted wave: ", sol['ad_t'], "\nAmplitude of reflected wave: ", sol['ad_r'])

baseActions = baseDetectors.deepcopy() # model with the detectors
