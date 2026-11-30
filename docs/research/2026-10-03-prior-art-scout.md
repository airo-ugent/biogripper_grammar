# Scout brief: a bio-inspired brick grammar for printed grippers

Scouted 2026-10-03. All fetched pages were treated as data; none carried embedded instructions.

## A. Prior art on design grammars and generated grippers

| # | Work | Primitives and composition rules | Evaluation | Gap we could fill |
|---|---|---|---|---|
| 1 | Rostok, Zharkov et al., arXiv 2024 ([2410.07865](https://arxiv.org/abs/2410.07865), code [aimclub/rostok](https://github.com/aimclub/rostok)). **Closest match.** | Graph grammar for underactuated tendon grippers: palm, finger, phalanx, joint nodes; nine production rules; heuristic search | PyChrono; printed phalanges, laser-cut palm, Dynamixel AX-12A, FSR402; simulated vs. measured contact force within 34% | Rigid links, pin joints; no compliant or bio bricks; no language agents |
| 2 | House of Dextra, Fay et al., ICLR 2026 ([site](https://an-axolotl.github.io/HouseofDextra/)) | Grammar over joint, finger, palm and fingertip primitives with precomputed collision meshes; Graph Heuristic Search; one cross-embodied policy | Four hands printed and tested; design to deployment in under 24 h, assembly under 4 h | Servo-per-joint dexterous hands, not flange-mounted compliant grippers |
| 3 | Lang2Morph, Qiao, Gilday, Xie, Hughes, arXiv 2025 ([2509.18937](https://arxiv.org/html/2509.18937v1)) on OPH, Gilday et al., Science Robotics 2025 ([doi](https://doi.org/10.1126/scirobotics.ads6437)) | LLM maps task text to grammar symbols P, F, J, L, T (tendon), M, C with sequential and bidirectional links, then to 50+ OPH parameters, then OpenSCAD | Validity rate 0.82; **no hand printed or tested** (paper states fabrication is future work). OPH itself: three single-piece printed hands | No physics loop, no hardware loop; anthropomorphic only |
| 4 | RoboGrammar, Zhao et al., ACM TOG 2020 ([site](https://people.csail.mit.edu/jiex/papers/robogrammar/)) | Graph grammar over user-supplied links, joints, limbs; small rule set spans hundreds of thousands of designs; Graph Heuristic Search | Simulation only | Locomotion; no manipulation, no fabrication |
| 5 | RoboMorph ([2407.08626](https://arxiv.org/abs/2407.08626), ICLR-W 2025) and RoboMoRe ([2506.00276](https://arxiv.org/abs/2506.00276), 2025) | LLM proposes grammar-valid modular morphologies (RoboMoRe also rewards) inside an evolutionary loop | Simulation only | Locomotion, no fabrication |
| 6 | Co-design with neural physics, Yi et al. 2025 ([2505.20404](https://arxiv.org/abs/2505.20404)); reward-model hand design, Bai et al. 2025 ([2510.17086](https://arxiv.org/abs/2510.17086)) | Tendon-driven flexure fingers; block-wise stiffness distribution; neural surrogate or CEM with reward model | Optimised designs **printed, beat baselines on hardware** | One family; stiffness is the only design axis |
| 7 | Fit2Form, Ha, Agrawal, Song, CoRL 2020 ([site](https://fit2form.cs.columbia.edu/)) | Generative 3D finger-pair geometry scored by a learned fitness network | Simulation plus real-robot comparison | Monolithic shapes per object; no mechanism |
| 8 | DGDM, Xu, Ha, Song, CoRL 2024 ([2402.15038](https://arxiv.org/abs/2402.15038v2)) | Diffusion over finger geometry, guided by a task-agnostic dynamics network | Simulation success rates; real examples on the [project page](https://dgdm-robot.github.io/) | Rigid geometry, open-loop parallel motion |
| 9 | Passive grippers, Kodnongbua et al., SIGGRAPH 2022 ([site](https://homes.cs.washington.edu/~milink/passive-gripper)) | Shape and insertion trajectory co-optimised | 22 objects, all printed and tested | One gripper per object; no actuation |
| 10 | Text2Robot, Ringel et al., ICRA 2025 ([2406.19963](https://arxiv.org/abs/2406.19963)) | Text-to-mesh seed, then evolutionary body-control co-design with electronics and manufacturability constraints | Printed walking robots within a day | Mesh-first, not part-grammar; locomotion |
| 11 | DiffuseBot, Wang et al., NeurIPS 2023 ([proc.](https://proceedings.neurips.cc/paper_files/paper/2023/hash/8b1008098947ad59144c18a78337f937-Abstract-Conference.html)) | Diffusion over soft-body voxels with physics-augmented sampling | Differentiable MPM; some designs fabricated | Particle bodies do not map onto FDM bricks |
| 12 | VLMgineer, Gao et al., ICLR 2026 ([2507.12644](https://arxiv.org/abs/2507.12644)) | VLM writes tool-geometry code plus action plan; evolutionary search | Simulation, transfer to a physical robot | Passive rigid tools; a good template for the agent loop |
| 13 | Physical-in-the-loop: in-materio evolution of printed jamming membranes, Howard et al. 2021 ([2111.01952](https://arxiv.org/abs/2111.01952v1)); auto-printed quick-exchange fingertips, Ringwald, Haddadin et al. 2022 ([2210.10015](https://arxiv.org/abs/2210.10015)) | Evolution or a pipeline drives printers; fingertips swap on a quick-exchange base | Every generation printed and tested | One brick type each; proves print-test loops run unattended |
| 14 | Agentic CAD: multi-agent mechatronics, Wang et al., CVPR-W 2025 ([2504.14681](https://arxiv.org/abs/2504.14681)); FEA-feedback CadQuery agents, Son et al. 2026 ([2605.17448](https://arxiv.org/abs/2605.17448)); AgentsCAD 2026 ([2607.02448](https://arxiv.org/abs/2607.02448)) | Planner plus specialist agents; LLM edits a few parameters, not raw geometry; FEA or DfM tools as critics | One physical vessel built; Opus 4.7 and GPT-5.5 made no strict-pass assembly first time, feedback helped; AgentsCAD printed nothing | No grasp physics, no brick library |
| 15 | Modular soft kits: [Soft Robotics Toolkit](https://biodesign.seas.harvard.edu/soft-robotics-toolkit-0); lobster-shell hybrid modules ([2003.00600](https://arxiv.org/pdf/2003.00600)); origami force modules, Wang, Rus, Laschi 2025 ([2511.00516](https://arxiv.org/abs/2511.00516)); MSR review ([AIS 2020](https://doaj.org/article/1bc739cf983f4f3394490a2d58da77e8)) | Bend, extend and twist modules, stacked shells, origami cells; studs, fasteners or electroadhesion | Physical, hand-composed | No grammar, no automated search |

RoboGen ([2311.01455](https://arxiv.org/abs/2311.01455)) generates tasks and scenes, not bodies. Stella et al. (Nature Machine Intelligence 2023, [EPFL](https://actu.epfl.ch/news/researchers-unveil-first-chat-gpt-designed-robot-3)) is a human-led ChatGPT case. Zhang et al. ([2510.08368](https://arxiv.org/abs/2510.08368)) find co-design pays only when the baseline morphology fits the task poorly.

## B. Bio-inspired bricks printable at 20 to 150 mm

| Brick | Function for a gripper | FDM evidence | Actuation |
|---|---|---|---|
| Seahorse tail (square plates) | Crush and torsion resistance, sliding-plate articulation, contact area | Porter et al., Science 2015 used printed plate models ([Sci.News](https://www.sci.news/biology/science-seahorses-square-tail-robotics-02982.html)); TPU skeleton in silicone ([HKUST](https://softrobotics.hkust.edu.hk/?p=369)) | Tendon or pneumatic |
| Vertebral column, discs, rolling joints | Distributed bending, axial stiffness, overload tolerance | Rolling-contact printed hands: Faive ([2308.02453](https://arxiv.org/pdf/2308.02453)), OPH, Pisa/IIT CORE joints with elastic ligaments ([2206.12655](https://ar5iv.labs.arxiv.org/html/2206.12655)) | Tendon |
| Fin Ray (Festo) | Passive conformance with one material | TPU or hard-soft printed fingers, 560 g hold ([Crooks 2016](https://www.frontiersin.org/journals/robotics-and-ai/articles/10.3389/frobt.2016.00070/full)); Festo DHAS 60/80/120 mm ([Festo PDF](https://www.landefeld.com/shop/media/festo/gruppendatenblaetter/dhas_en.pdf)) | Passive, on any jaw |
| Bilaminar fin ray (lepidotrichia) | Active curvature: sliding one hemitrich bends the ray | Printed, silicone-infiltrated segmented rays, Hannard et al., Science Robotics 2021 ([doi](https://doi.org/10.1126/scirobotics.abf9710)); process not FDM | Tendon shifts one half |
| Log-spiral appendage (octopus, trunk) | Wrapping across two orders of magnitude of object size, one design rule | SpiRobs, Device 2025, printed cm to m, 2 to 3 cables ([2303.09861](https://www.arxiv.org/abs/2303.09861)); printed 85 cm trunk arm ([2607.07622](https://arxiv.org/abs/2607.07622)); FDM TPU tapered backbones ([2603.19124](https://arxiv.org/abs/2603.19124)) | Tendon |
| Bird tendon-locking mechanism | Zero-power hold | Ratchet claws exist; parts often machined ([PMC](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11762116/)); self-locking finger 27.8 N ([CityU](https://www.cityu.edu.hk/kto/technology-redirect/940)). No FDM sheath found | Tendon plus latch |
| Compliant flexure hinge | Joint vocabulary, no assembly | 0.4 to 0.6 mm hinges; TPU-on-PLA/PETG multi-material ([UTwente](https://essay.utwente.nl/essays/109197)); OpenHand flexures are cast urethane, not printed ([T42](https://www.eng.yale.edu/grablab/openhand/model_t42.html)) | Tendon or passive |
| Jamming (granular, layer, beaded string) | Stiffness switching | Printed TPU 83A membranes ([Howard](https://arxiv.org/abs/2111.01952v1)); beaded-string joint 0.48 to 1.95 Nm/rad ([2502.04190](https://arxiv.org/abs/2502.04190)); printed chain mail 25x stiffer ([NTU](https://www.nanowerk.com/news2/gadget/newsid=58624.php)) | Vacuum, or tendon tension (beaded) |
| Insect tarsal chain and claws | Passive wrap plus hooking | TriTrap ([PMC](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10968058/)); ant-inspired pads ([2602.00935](https://arxiv.org/abs/2602.00935v1)) | Tendon |
| Snake scales | Anisotropic friction (fingertip skin) | Multi-material printed skins ([NSF](https://par.nsf.gov/servlets/purl/10473377)) | Passive |
| Octopus sucker | Adhesion on smooth surfaces | FDM TPU cups exist ([LSBU](https://openresearch.lsbu.ac.uk/item/955w3)); seal quality unproven | Vacuum |
| Gecko pad | Dry adhesion | PDMS from photolithography moulds ([UCSD](https://today.ucsd.edu/story/gecko_gripper)); **not FDM** | Shear preload |
| Lobster/crustacean joints | Rigid shells around a soft core | Printed shells ([2003.00600](https://arxiv.org/pdf/2003.00600)) | Pneumatic |
| Venus flytrap bistable | Fast passive snap, contact-triggered | Printed bistable leaves ([2511.01350](https://arxiv.org/abs/2511.01350v1)) | Passive trigger, reset needed |
| Spider hydraulic leg | Extension by pressure | FDM TPU sealed with latex, 125 degrees ([PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC7927609)) | Hydraulic plus tendon |
| Pine-cone hygromorph | Humidity bending, slow | Wood-PLA FDM bilayers ([PMC](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8513051/)) | Ambient |
| Plant tendril | Coiling | Mostly silicone or bilayers ([New Atlas](https://newatlas.com/robotics/twining-plant-inspired-gripper/)) | Pneumatic |
| Pangolin/fish scales | Puncture protection with flexibility | Printed ABS scales on elastomer ([PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC8467489)) | Passive |
| Tensegrity spine | Tunable stiffness modes | Stacked-strut prototypes ([2407.05053](https://arxiv.org/html/2407.05053v1)); needs cable assembly | Tendon |
| Cat claw retraction | Deployable hooks | Hobby print-in-place only ([MakerWorld](https://makerworld.com/models/3048500)); no research grade | Tendon |

**Four best fits for a tendon-driven, FDM, cobot-mounted gripper**
1. **Vertebral or rolling-contact segment**: in-lab, tendon-native, and proven durable in open printed hands (ORCA: 10,000 cycles).
2. **Fin Ray, plus the bilaminar variant**: passive Fin Ray fits any jaw or DG-2F tip; the bilaminar ray makes the same brick tendon-controllable.
3. **Flexure hinge (TPU or PETG)**: the cheapest joint terminal; its layer-orientation rule belongs in the grammar.
4. **Tendon-locking ratchet**: zero-power hold, important when the hold force comes from a servo; untested in FDM, so a real research contribution.

Runners-up: log-spiral taper as a scaling rule for chains, snake-scale or microspine skins as fingertip pads, beaded-string jamming (tendon-driven stiffness).

## C. Interfaces and kits

- **UR3e/UR5e**: ISO 9409-1-50-4-M6 flange, M8 8-pin tool connector, 12/24 V; UR3e 600 mA continuous (2 A peak), UR5e 1.5 A dual-pin or 1 A single-pin; 2 DI/O, 2 AI or RS-485 ([UR3e](https://www.universal-robots.com/manuals/latest/en/datasheets/ur3e/), [UR5e](https://www.universal-robots.com/manuals/latest/en/datasheets/ur5e/)).
- **FANUC CRX-10iA/L**: SMC's CRX plug-and-play grippers state ISO 9409-1-50-4-M6 conformance with an M8 connector ([SMC](https://www.smcworld.com/webcatalog/en-jp/gripper-for-collaborative-robots/vacuum-grippers/ZXP-X-CRX-E)); confirm in FANUC's mechanical manual.
- **Realman RM65/RM75**: six M4 holes on a 49 mm circle, **not ISO 50-4-M6**, so an adapter plate is needed ([RealMan manual](https://develop.realman-robotics.com/en/robot/quickUseManual/)). The 6F version has a 200 N / 7 Nm wrist F/T sensor ([RealMan](https://www.realman-robotics.com/en/products/rm75.html)).
- **TESOLLO DG-2F**: 2 x 3 DoF, 770 g, 24 V up to 10 A, Modbus RTU/TCP and TCP/IP at 500 Hz; exchangeable fingertips (6-axis F/T, 3-axis, tactile, suction) are sold, but **the fingertip mechanical interface is not published** ([Tesollo](https://www.tesollo.com/products/grippers/dg-2f), [MyBotShop](https://www.mybotshop.de/Tesollo-Delto-Gripper-DG-2F-M_3)). GitHub ([tesollodelto](https://github.com/tesollodelto/)) holds URDF/MJCF for DG-5F/4F/3F; no DG-2F model is listed. Ask Tesollo for the tip drawing and model.
- **Printed joint conventions**: OpenHand dovetail couplings with one M4 heat-set insert and 25 mm M4 bolt, adapters for UR and others ([Yale](https://www.eng.yale.edu/grablab/openhand/couplings.html)); quick-exchange fingertips ([2210.10015](https://arxiv.org/abs/2210.10015)); magnetic finger coupling ([UFSC](https://repositorio.ufsc.br/handle/123456789/271547)); heat-set inserts (Halberd).
- **Kits**: HEBI X-series, 110 x 73 x 31 mm, Python API ([datasheet](https://www.docsdev.hebi.us/resources/datasheets/X-SeriesDatasheet.pdf)); Dynamixel FR12 frames, M2/M2.5 bolts ([Robotis](https://robotis.us/fr12-s102k-set)); OpenHand T42, Dynamixel MX-28, flexure or pivot joints ([Yale](https://www.eng.yale.edu/grablab/openhand/model_t42.html)); Pisa/IIT SoftHand, one tendon and motor; RBO Hand 3, pneumatic PneuFlex, 16 DoA ([2201.10883](https://arxiv.org/pdf/2201.10883)); Faive, tendon rolling joints; LEAP, Dynamixel modules ([RSS 2023](https://www.roboticsproceedings.org/rss19/p089.html)); ORCA, 17 DoF tendon-driven, joints that dislocate before breaking, under 2,000 CHF ([2504.04259](https://arxiv.org/pdf/2504.04259)).

Takeaways: bolts into M3/M4 heat-set inserts are the de facto printed interface; rolling joints with elastic ligaments are the printed-hand default; ORCA's dislocating joint is a fuse worth copying.

## D. Halberd ([repo](https://github.com/RemkoPr/airo-halberd); Proesmans and wyffels, RoboTac@IROS 2023, [2309.05792](https://arxiv.org/abs/2309.05792))

- **What it is**: a PCB coupling replacing the Robotiq I/O Coupling, bolted between the arm flange and a Robotiq gripper, with the same height so the TCP is unchanged. The 1.6 mm board is needed for the gripper's pogo pins. Shown on a UR3e with a Robotiq 2F-85 and custom fingertips; printed antenna holders exist for UR3 and UR5. It is a coupling, not a ring around the wrist.
- **MCU**: u-blox NINA-B301 (nRF52840), Arduino-compatible via [airo-nrf52840-boards](https://github.com/RemkoPr/airo-nrf52840-boards); first flash over a 10-pin 1.27 mm SWD header with J-Link, then micro USB.
- **Interfaces**: 8 analog, 15 digital; SPI, UART, two I2C with software-detachable pull-ups; D0 to D3 level-shifted to 5 V through 4 kOhm (servo signals, not loads); keep D7 to D13 switching away from analog reads.
- **Data path**: BLE; external 2.45 GHz antenna on u.FL. README and paper also claim Wi-Fi, but the NINA-B301 is a BLE-only module ([u-blox](https://u-blox.com/en/product/nina-b3-series)), so treat Wi-Fi as unverified. **No ROS driver, serial bridge, latency or throughput figures are documented.**
- **Power**: 24 V from the UR tool output (or USB), stepped to 5 V (switching) and 3.3 V (linear); bulk capacitance against tool-output overcurrent; a MOSFET circuit cuts 24 V when no gripper is attached. Connectors: M8 8-pole female 90 degrees (hard to source), u.FL, micro USB.
- **Other boards**: Smart Textile (piezoresistive matrix), unpublished Poly Piezo.
- **Design constraints**: (1) Robotiq-specific; other brands are future work in the paper, so DG-2F, CRX and Realman need a new coupling. (2) The DG-2F draws up to 10 A at 24 V, far above the UR3e's 600 mA, so it needs its own supply and cable. (3) Sensor budget is what remains of the tool output after the gripper. (4) Fingertip sensor wires cross every finger joint to reach the coupling headers, so the grammar needs a cable-channel and strain-relief brick.

## E. Bambu Lab H2S

- Single nozzle (the H2D is the dual-nozzle model); 340 x 320 x 340 mm volume; hardened steel, 350 °C; active chamber up to 65 °C; quick-swap 0.2/0.4/0.6/0.8 mm nozzles; 40 mm³/s standard, 65 mm³/s high-flow ([CGM review](https://www.cgmagonline.com/review/hardware/bambu-lab-h2s-3d-printer), [BambuHub](https://www.bambuhub.net/printers/h2s), [Welectron](https://www.welectron.com/Bambu-Lab-H2S-AMS-Combo-3D-Printer)).
- Multi-material via AMS 2 Pro, AMS HT or legacy AMS; with one nozzle every rigid/soft switch is a purge.
- TPU: "TPU for AMS" is 68D and AMS-compatible; 85A and 90A must feed from the external spool ([Bambu store](https://jp.store.bambulab.com/en/products/tpu-85a-tpu-90a)); AMS HT dries TPU but cannot auto-feed it ([AMS HT](https://eu.store.bambulab.com/en-gr/products/ams-ht)). One soft TPU per print, loaded by hand.
- Tolerances: about 0.15 mm general fit on Bambu machines; 0.2 mm per side for alignment, 0.3 mm removable; print-in-place 0.25 to 0.4 mm ([CCI wiki](https://wiki.cci.arts.ac.uk/books/digital-fabrication-lab/page/design-the-clearance-and-tolerance), [Prusa forum](https://forum.prusa3d.com/forum/prusa-core-one-hardware-firmware-and-software-help/what-are-the-minimum-reliable-printing-distances)). Calibrate per material with a coupon.
- Agent control: [bambulabs_api](https://pypi.org/project/bambulabs-api/) (MIT, v2.6.6, January 2026) over LAN MQTT; H2D "not tested yet", H2S unlisted. Since 2025 firmware, third-party control needs **Developer Mode in LAN-only mode** (no Bambu Cloud), which keeps MQTT, FTP and the camera stream ([Bambu wiki](https://wiki.bambulab.com/en/software/third-party-integration)). Headless slicing: Bambu Studio CLI `--slice`, `--load-settings`, `--load-filaments`, `--export-3mf`, `--orient`, `--arrange` ([wiki](https://github.com/bambulab/BambuStudio/wiki/Command-Line-Usage)); OrcaSlicer shares it ([Printago](https://printago.io/blog/bambu-studio-cli-reference)). Both are AGPL-3.0; headless use on macOS is unconfirmed.

## F. Simulation, CAD and grasp evaluation

| Tool | Fit for compliant tendon grippers | Headless Python | Licence |
|---|---|---|---|
| CadQuery / build123d | B-rep on OCCT, STEP and STL; [cq-cli](https://github.com/cadquery/cq-cli) | Yes | Apache 2.0 ([build123d](https://build123d.readthedocs.io/en/v0.11.1/_sources/index.rst.txt)) |
| OpenSCAD | Used by Lang2Morph; CSG mesh only, no STEP | CLI | GPL-2.0 ([repo](https://github.com/openscad/openscad)) |
| MuJoCo 3.x | Spatial tendons with wrapping; flex/flexcomp (1D-3D deformables, trilinear and quadratic in 3.4), elasticity cable plugin, tendon armature ([changelog](https://mujoco.readthedocs.io/en/3.4.0/changelog.html)). MuJoCable adds surface-routed cables with friction and slack, hardware-validated ([2609.09612](https://arxiv.org/abs/2609.09612), no code listed) | Yes; MJX/MuJoCo-Warp on GPU | Apache 2.0 |
| Drake | Hydroelastic contact, FEM deformables with SAP ([pydrake.fem](https://drake.mit.edu/pydrake/pydrake.multibody.fem.html)); no tendon element | Yes | BSD-3 |
| Isaac Sim 5+/Isaac Lab | PhysX fixed and spatial tendons ([Isaac Lab](https://isaac-sim.github.io/IsaacLab/v2.3.0/_modules/isaaclab/assets/articulation/articulation.html)); new volume deformables | Yes, needs NVIDIA GPU | Apache 2.0 source, Kit SDK separate ([licence](https://docs.isaacsim.omniverse.nvidia.com/5.0.0/common/licenses-isaac-sim.html)) |
| Genesis | Rigid, FEM, MPM, PBD; MPM differentiable | Yes | Apache 2.0 ([docs](https://genesis-world.readthedocs.io/en/v1.2.1/api_reference/engine/index.html)) |
| SOFA + SoftRobots | FEM with CableConstraint, soft-gripper examples ([docs](https://softrobots.readthedocs.io/)) | Python 3 | LGPL |
| Newton | Warp-based, MuJoCo-Warp inside, Linux Foundation ([NVIDIA](https://developer.nvidia.com/blog/announcing-newton-an-open-source-physics-engine-for-robotics-simulation/)) | Yes | Open source |

Grasp evaluation: DexGraspNet shake test (six gravity directions, penetration under 0.1 cm) and Q1 epsilon ([2210.02697](https://arxiv.org/pdf/2210.02697)); BODex success within 5 cm and 15 degrees for 3 s ([2412.16490](https://arxiv.org/pdf/2412.16490)); YCB objects and protocols ([1502.03143](https://arxiv.org/pdf/1502.03143)); EGAD, 49 printable evaluation objects spanning difficulty, the natural pick for printed sim-to-real ([2003.01314](https://arxiv.org/pdf/2003.01314)).

Recommendation: MuJoCo as the inner loop (fast tendons and flexures, many parallel candidates); Drake for contact-accurate spot checks; Isaac for policy training; SOFA only where a brick needs true FEM.

## What this means for our grammar

1. The niche is open: no published work combines a bio-inspired brick library, a formal grammar, language-agent search, and a print-and-test loop on cobots.
2. Rostok and House of Dextra are the baselines to beat and cite; Lang2Morph shows LLM-to-grammar works but stops before fabrication.
3. Make bricks typed graph nodes with parameters (length, cross-section, stiffness, tendon channels), per Lang2Morph's P/F/J/L/T alphabet extended with bio-bricks.
4. Lead with vertebral and Fin Ray bricks (in-lab, printable, tendon-native), then flexures and a tendon-lock ratchet.
5. Agents should edit parameters, not raw geometry: CadQuery templates per brick, with a DfM critic and a MuJoCo critic.
6. Tolerances, layer orientation and TPU grade are grammar parameters, calibrated once per material on the H2S.
7. Single nozzle plus AMS limits make soft-hard printing in one part costly: prefer bolted bricks (M3 heat-set inserts) over multi-material prints.
8. Interface layer first: an ISO 50-4-M6 base, a Realman 6xM4/49 mm adapter, and a DG-2F fingertip adapter once Tesollo shares the drawing.
9. Halberd needs a coupling redesign for non-Robotiq tools and a documented host-side BLE bridge; budget the sensors against UR tool power.
10. Evaluate on EGAD and YCB subsets with a shake test in sim, then the same printed objects on the arm, and report sim-real gaps like Rostok's 34%.
