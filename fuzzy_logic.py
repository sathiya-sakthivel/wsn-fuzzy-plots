import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

def fuzzy_cluster_selection(nodes):
    # Define fuzzy variables
    energy = ctrl.Antecedent(np.arange(0, 1.1, 0.1), 'energy')
    distance = ctrl.Antecedent(np.arange(0, 101, 5), 'distance')
    suitability = ctrl.Consequent(np.arange(0, 1.1, 0.1), 'suitability')

    # Membership functions
    energy['low'] = fuzz.trimf(energy.universe, [0, 0, 0.5])
    energy['medium'] = fuzz.trimf(energy.universe, [0.2, 0.5, 0.8])
    energy['high'] = fuzz.trimf(energy.universe, [0.5, 1, 1])

    distance['near'] = fuzz.trimf(distance.universe, [0, 0, 50])
    distance['medium'] = fuzz.trimf(distance.universe, [25, 50, 75])
    distance['far'] = fuzz.trimf(distance.universe, [50, 100, 100])

    suitability['low'] = fuzz.trimf(suitability.universe, [0, 0, 0.5])
    suitability['medium'] = fuzz.trimf(suitability.universe, [0.2, 0.5, 0.8])
    suitability['high'] = fuzz.trimf(suitability.universe, [0.5, 1, 1])

    # Rules
    rule1 = ctrl.Rule(energy['high'] & distance['near'], suitability['high'])
    rule2 = ctrl.Rule(energy['medium'] & distance['near'], suitability['medium'])
    rule3 = ctrl.Rule(energy['low'] & distance['far'], suitability['low'])
    rule4 = ctrl.Rule(energy['high'] & distance['far'], suitability['medium'])
    rule5 = ctrl.Rule(energy['medium'] & distance['medium'], suitability['medium'])

    # Control system
    suitability_ctrl = ctrl.ControlSystem([rule1, rule2, rule3, rule4, rule5])
    suitability_sim = ctrl.ControlSystemSimulation(suitability_ctrl)

    # Determine cluster heads
    cluster_heads = []
    for node in nodes:
        suitability_sim.input['energy'] = node['energy']
        suitability_sim.input['distance'] = node['distance']
        suitability_sim.compute()
        if suitability_sim.output['suitability'] > 0.6:
            cluster_heads.append(node['id'])

    return cluster_heads
