<!-- Received 2026-10-14 from Raman Talwar, stored verbatim. The readings and settlements are in
docs/decisions/2026-10-14-ops-spec-and-brief-adoption.md; the binding design is
docs/specs/2026-10-03-biogripper-grammar-design.md as revised on 2026-10-14. -->

## Project Goal

The high-level goal is to create modular, biologically inspired building blocks that can be used to develop different robot gripper and combined wrist-gripper morphologies specifically for cleaning in
difficult-to-reach spots. The project can be found under `~/projects/biogripper_grammar`.

Review the task’s **~/projects/biogripper-grammer/assets folder** for relevant examples and inspiration.

## Building-Block Design

The building blocks should be inspired by biological structures and mechanisms. Their actuation can be implemented using:

- Tendon-based actuation /  Integrated Dynamixel motors and/or a combination 

The building blocks should be designed as modular components that can be evaluated individually and combined into larger gripper or wrist-gripper systems.

## General Development Pipeline

The general development pipeline consists of three stages:
1. SEARCH BLOCKS (sec 1)
2. MODEL BLOCKS (sec2 - sec5)
3. SEARCH BLOCK COMPOSITIONS (sec6 - sec7)

### 1. Literature and Concept Search

Begin with a broad and diverse literature search. The search may include research from robotics, biology, biomechanics, soft robotics, compliant mechanisms, prosthetics, origami-inspired design, tendon-driven systems, and other relevant fields.

The purpose of this search is to:

- Identify promising biological principles and mechanisms
- Extract reusable building blocks
- Identify suitable actuation strategies
- Determine which abstractions are needed to convert biological mechanisms into manufacturable robotic components
- Discover possible compositions of individual building blocks

### 2. Building-Block Abstraction and Modelling

Translate the selected biological mechanisms into engineering abstractions.

Modelling a building block includes deciding:

- Which biological features are essential to preserve
- Which biological details can be simplified or removed
- How the mechanism can be translated into a functional robotic component
- How the component should be actuated
- How it can be made modular and composable
- How it can be manufactured using 3D printing
- Which dimensions, materials, tolerances, joints, compliant elements, and interfaces are required
- How it will connect to other building blocks, actuators, or the robot platform

The result of this stage should be a set of models that are ready for simulation and 3D printing.

### 3. Simulation and Optimization of Individual Building Blocks

Evaluate the individual building blocks in simulation before manufacturing them.

Keep **quality-diversity methods**, such as **MAP-Elites**, in mind. Determine appropriate:

- Design variables
- Search spaces
- Behaviour descriptors
- Fitness metrics
- Constraints
- Simulation tasks

Quality-diversity optimization can be used to discover a diverse collection of high-performing building-block designs rather than optimizing only a single design.

Think independently and critically about the most meaningful search spaces, behaviour descriptors, and fitness metrics for each building block.

### 4. 3D Printing

Prepare the selected building-block designs for 3D printing and manufacture them using the available Bambu Lab printers.

A Bambu Lab skill is available, and access to the printer camera will be provided. Use the camera to observe and monitor the printing process.

The printing stage should include:

- Preparing printable models
- Selecting suitable print orientations
- Choosing appropriate materials and print settings
- Monitoring the print through the printer camera
- Identifying print failures or quality issues
- Confirm print success by a human, request a confirmation through slack (see section 5)


### 5. Physical Inspection and Testing

After printing is complete, send a notification through slack so that we can remove the prints from the printer.

The printed components should then be:

- Inspected for print quality
- Checked for dimensional accuracy and defects

### 6. Search for Building-Block Compositions

Once useful individual building blocks have been identified and validated, search for different ways of combining them into complete gripper or wrist-gripper morphologies.

This composition search should investigate:

- Which building blocks work well together
- The number and arrangement of building blocks
- Mechanical and kinematic compatibility
- Actuator placement
- Tendon routing
- Dynamixel motor integration
- Interfaces between components
- Overall gripper geometry
- Wrist-gripper coordination
- Task-specific performance

Quality-diversity methods, should also be considered for this composition stage. The objective is to discover a diverse set of effective gripper and wrist-gripper morphologies.

### 7. Simulation of Complete Morphologies

Simulate the composed gripper or wrist-gripper designs on a robotic platform.

You may select the simulation environment that is most appropriate for the task. Possible examples include:

- Isaac Sim
- MuJoCo
- Genesis

The choice of simulation environment should be based on factors such as contact modelling, actuator support, tendon simulation, soft or compliant-body simulation, computational efficiency, and compatibility with quality-diversity search.

## Intended Robotic Platform

The final gripper or wrist-gripper system should be designed so that it can be mounted on a robotic arm.

The intended setup consists of:

- A simple beam-shaped or square moving platform
- A platform capable of moving vertically
- A UR5 or Kinova robotic arm mounted on the platform
- The developed biologically inspired gripper, or combined wrist-gripper system, mounted at the end of the robotic arm

The complete system should be evaluated in simulation using representative manipulation tasks.

## Overall Approach

The project should follow an iterative workflow:

1. Search broadly across diverse literature.
2. Extract biologically inspired mechanisms and reusable building blocks.
3. Define the abstractions needed to make the mechanisms robotic and 3D-printable.
4. Model and simulate individual building blocks.
5. Use quality-diversity methods to explore diverse, high-performing designs.
6. Manufacture promising designs using 3D printing.
7. Monitor the printing process through the Bambu Lab printer camera.
8. Notify us through slack when prints are ready for removal.
9. Physically inspect and test the printed building blocks.
10. Compare physical results with simulations and refine the designs.
11. Search for effective compositions of the validated building blocks.
12. Simulate and optimize complete gripper and wrist-gripper morphologies.
13. Integrate the most promising morphology with the robotic-arm platform.

## Key Principle

Do not focus only on finding a single optimal solution. The goal is to build a diverse library of functional, manufacturable, and composable biologically inspired building blocks. These components should support the development of multiple high-performing gripper and wrist-gripper morphologies for different manipulation tasks.
