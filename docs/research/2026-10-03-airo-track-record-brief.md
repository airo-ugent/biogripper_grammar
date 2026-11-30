# AIRO track record relevant to the grammar (brief, 2026-10-03)

Source: Clairo's professor-francis agent, answering from the group's publication cards.
Citekeys resolve in the Clairo knowledge base (`knowledge/profile/publications/`).

## Claims we can make

Bio-inspired and morphology-driven design
- Seahorse tail from muCT scans, modelled in MuJoCo and 3D-printed; longer hypaxial muscles
  give more distributed grasping and better force-to-torque transmission
  (marzougui2025exploring, J. R. Soc. Interface 2025).
- Evolutionary brain-body co-design: a shared (pleiotropic) genome beats separate encodings
  for evolved soft robots (marzougui2022comparative, GECCO Companion 2022). An analytic CPG
  rule improves MAP-Elites quality-diversity across brittle-star morphologies (pex2026stability,
  GECCO 2026). Seahorse-manipulator co-optimisation exists only as an abstract
  (marzougui2022evolutionary, SEB 2022).
- Elastic elements optimised in a calibrated MuJoCo model carried over to a physical arm and
  lowered actuator torque (marchal2024minimizing, IJARS 2024).
- Morphological computation and compliance: urbain2017morphological (Front. Neurorobot. 2017),
  urbain2021effect (Auton. Robots 2021), vandesompele2019body (Front. Neurorobot. 2019).
- A cable-driven continuum robot moved from sim to real with a MuJoCo tendon model
  (liu2025control, CRAS 2025); tracking error 6.31 degrees.
- Digital fabrication: a fully digitally produced hexapod with elastic legs and a rope-driven
  tail (terryn2016innovative, CLAWAR 2016); a modular kit novices assembled into new robots
  (vandevelde2016diy, IEEE RAM 2017).

Agentic AI and LLMs
- LLM-generated prompts were the best prompting strategy for diffusion-textured synthetic
  training data (lips2025evaluating, CVPRW 2025). Contrastive fine-tuning adapts a 3D
  foundation model to text-to-3D retrieval (wiedler2024adapting, 2024).
- Submitted, unpublished: ICRA 2027, "Generalizing Manipulation Skills with a Local Coding
  Agent": a local Qwen3.8-27B writes code to drive a UR3e over a service that handles
  kinematics, safety and vision. 30/45 trials generalised, 3.4 to 67.5 min per trial, 3.18M
  tokens. About operating a robot, not designing hardware.

Tactile sensing and Halberd
- Halberd: open-source drop-in sensor readout coupling for Robotiq grippers
  (proesmans2023seamless, RoboTac 2023). v1 takes I2C, SPI, analog and UART. v2 and the
  FIDEX version are closed.
- Modalities published: magnetic Hall taxels with in-situ calibration (vandenstockt2024automatic,
  ViTac 2024, R^2 0.83; liu2025gentle, IEEE Access 2025); infrared optoelectronic
  (proesmans2023augmenting; proesmans2023unfoldir, RA-L 2023); piezoresistive textile
  (proesmans2022modular, Sensors 2022); self-mixing laser (proesmans2025selfmixing, ICRA 2025);
  microphone (proesmans2025insearch, ICRA WS 2025); instrumented objects
  (proesmans2026instrumentation, ICRA 2026); wrist F/T (liu2024compliant, RA-L 2024).

Teaching and theses
- IRM course (taught): kinematics, planning, grasping, sim-to-real, UR3e practicals.
- 2025-2026 theses (unpublished): Seppe Nijs, brittle-star-inspired soft gripper; two further
  industrial-engineering gripper theses; Lucas Coene, multimodal fingertip; Arnaud Wouters,
  modular sensor PCB; Arend Pissens, worm robot.

Task domains with real track record
- Cloth, the strongest: competition-winning system (degusseme2025insights, IJARS 2025) and
  tactile unfolding (proesmans2023unfoldir, over 85% coverage, 5 textiles x 20 trials).
- Gentle grasping of unknown fragile objects: 20 objects x 15 trials, about 86 to 88% success
  (liu2025gentle). The natural first benchmark for printed fingertips.
- Kitchen: food cutting (liu2025oneshot, RA-L 2025); soft-body insertion, 83.45% real vs
  49.49% baseline (liu2024compliant). Glassware and pouring, 93.6% over 500 pours on 20
  unseen glasses (adriaens2025spill, RA-L 2025).
- Liquid dispensing with an instrumented object, wetlab-adjacent (proesmans2025instrumentation).

## Gaps: claims we cannot make
- No published gripper design, soft or rigid; grippers exist only in theses.
- No published agentic or LLM-driven hardware design, text-to-CAD or generative morphology.
- Tendon-driven grippers: none published. Tensegrity: a 2013 poster only.
- No published work on 3D-printing processes or materials; the knowledge base records no
  Bambu H2S. No mechanical engineer hired; FabLab 2.0 (P11) opens in 2027.
- No plant-inspired structures; plant work is sensing and navigation.
- Wetlab rests on rejected proposals (P06, MIRRA) plus one instrumentation case.
- No published results on the RM75 hand, the FANUC CRX (loan ends 2027-01-25) or the DG-2F.
- Novelty risk: BioBRICKS (P10) reviewers called modularity plus bio-inspiration "not novel".
  The agentic design loop and measured sim-to-real evidence have to carry the novelty.
