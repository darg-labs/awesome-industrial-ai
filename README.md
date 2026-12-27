<p align="center"><img src="assets/banner.svg" alt="awesome-industrial-ai: Open AI tools for factories, process plants and machines. Parts ride a conveyor past an inspection camera, a defective part is diverted, and a vibration trace shows a spike." width="100%"></p>

# Awesome Industrial AI

**A curated list of open tools, models, datasets, benchmarks and papers for applying AI on factory floors, in process plants, in robot cells and to industrial equipment.**

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re) [![Links](https://github.com/darg-labs/awesome-industrial-ai/actions/workflows/links.yml/badge.svg)](https://github.com/darg-labs/awesome-industrial-ai/actions/workflows/links.yml)

[Start here](#start-here) · [Contents](#contents) · [Disclosure](#disclosure) · [Contributing](#contributing) · [Suggest an entry](https://github.com/darg-labs/awesome-industrial-ai/issues/new?template=new-entry.yml) · [Discussions](https://github.com/orgs/darg-labs/discussions) · [Data (CSV)](data/corpus.csv)

**Part of the Darg Labs physical-AI corpus.** The other six lists: [Robot foundation models](https://github.com/darg-labs/awesome-robot-foundation-models) · [Robot learning environments](https://github.com/darg-labs/awesome-robot-learning-environments) · [Robot safety](https://github.com/darg-labs/awesome-robot-safety) · [Spatial agent simulation](https://github.com/darg-labs/awesome-spatial-agent-simulation) · [Edge robot perception](https://github.com/darg-labs/awesome-edge-robot-perception) · [Warehouse simulation](https://github.com/darg-labs/awesome-warehouse-simulation).

Industrial AI covers a wide range of problems that share a few traits: data arrives from sensors, cameras and controllers rather than from users, labelled failures are rare, and mistakes cost scrap, downtime or safety. **Visual inspection** models learn what a good part looks like and flag anything that differs. **Predictive maintenance** and prognostics turn vibration, current and process signals into fault diagnoses and remaining-useful-life estimates, and **time-series foundation models** now offer zero-shot forecasting for plant signals. **Process control** couples models with optimisers and reinforcement learning, which needs simulators and benchmark environments to be tested safely. None of this works without **industrial connectivity** (OPC UA, MQTT and Sparkplug, PLC protocols), **digital twins and plant simulation**, and **scheduling** solvers for the shop floor. Putting robots into these plants brings its own toolchain: **robot descriptions** exported from CAD, **cell simulation and virtual commissioning**, **fleet interoperability** standards for mobile robots and AGVs, **behaviour and skill frameworks**, and the **requirements, hazard analysis and testing** work that functional-safety standards expect. This list collects open projects in each of these areas, plus datasets, benchmarks, process-mining tools, early open work on language models and agents for industrial operations, and the papers behind them.

Entries are ordered alphabetically within each section. Licences are noted where they restrict commercial use or are not OSI-approved, and many industrial datasets are non-commercial or need registration, which is stated in the entry. Entries marked "(maintained by the list authors)" are disclosed in [Disclosure](#disclosure).

**Legend.** Notes in brackets at the end of an entry:

| Note | Meaning |
|---|---|
| *(maintained by the list authors)* | A Darg Labs project or list; see [Disclosure](#disclosure). |
| *non-commercial* | The code, weights or data may not be used commercially. Check the terms before use. |
| *no licence file* | The repository has no licence file, so reuse rights are unclear; ask the authors. |
| *GPL, LGPL, MPL, EPL* | Copyleft licences: changes, or in the GPL's case derived works, must be shared under the same licence. |
| *registration, gated* | The download needs an account or acceptance of terms. |

## Start here

1. Explore [ros2_control](https://github.com/ros-controls/ros2_control) and [MoveIt 2](https://github.com/moveit/moveit2) to distinguish robot control from motion planning.
2. Use [asyncua](https://github.com/FreeOpcUa/opcua-asyncio) to examine how an OPC UA client can read data from a cell.
3. Compare [Anomalib](https://github.com/open-edge-platform/anomalib) with the annotated images in [MVTec AD](https://www.mvtec.com/company/research/datasets/mvtec-ad) to understand visual anomaly evaluation, noting the dataset’s non-commercial terms.
4. Pair [sktime](https://github.com/sktime/sktime) with the simulated engine data in [C-MAPSS](https://data.nasa.gov/dataset/cmapss-jet-engine-simulated-data) to explore time-series prognostics.
5. Examine [OR-Tools](https://github.com/google/or-tools) to see how scheduling constraints can be expressed in a job-shop model.
6. Read the [STPA Handbook](https://psas.mit.edu/get_file.php?name=STPA_handbook.pdf) to understand how hazard analysis considers unsafe control actions.

## Contents

- [Start here](#start-here)
- [Visual inspection and anomaly detection](#visual-inspection-and-anomaly-detection)
- [Inspection datasets](#inspection-datasets)
- [Predictive maintenance and time-series anomaly detection](#predictive-maintenance-and-time-series-anomaly-detection)
- [Condition-monitoring and prognostics datasets](#condition-monitoring-and-prognostics-datasets)
- [Time-series foundation models and forecasting](#time-series-foundation-models-and-forecasting)
- [Process control and optimisation](#process-control-and-optimisation)
- [Industrial connectivity and data plumbing](#industrial-connectivity-and-data-plumbing)
- [ROS-Industrial and robot integration](#ros-industrial-and-robot-integration)
- [Robot description, CAD and asset interchange](#robot-description-cad-and-asset-interchange)
- [Robot cell simulation and virtual commissioning](#robot-cell-simulation-and-virtual-commissioning)
- [Digital twins and plant simulation](#digital-twins-and-plant-simulation)
- [Fleet management and interoperability](#fleet-management-and-interoperability)
- [Logistics and intralogistics](#logistics-and-intralogistics)
- [Manufacturing scheduling and planning](#manufacturing-scheduling-and-planning)
- [Process mining](#process-mining)
- [Robot skills, behaviours and agents](#robot-skills-behaviours-and-agents)
- [Robot software packaging and reproducible builds](#robot-software-packaging-and-reproducible-builds)
- [Requirements and traceability](#requirements-and-traceability)
- [Hazard analysis and functional safety](#hazard-analysis-and-functional-safety)
- [Robot software testing and CI](#robot-software-testing-and-ci)
- [Language models and agents for industrial operations](#language-models-and-agents-for-industrial-operations)
- [Benchmarks](#benchmarks)
- [Papers](#papers)
- [Related lists](#related-lists)

## Visual inspection and anomaly detection

*Models and libraries that learn what a good part looks like and flag defects.*

- [AdaCLIP](https://github.com/caoyunkang/AdaCLIP) - Zero-shot anomaly detection that adapts CLIP with hybrid learnable prompts trained on auxiliary industrial and medical data.
- [Anomalib](https://github.com/open-edge-platform/anomalib) - Library of visual anomaly detection algorithms, including PatchCore, PaDiM and EfficientAD, with training, benchmarking and OpenVINO export for deployment.
- [AnomalyCLIP](https://github.com/zqhang/AnomalyCLIP) - Object-agnostic prompt learning on CLIP for zero-shot anomaly detection and segmentation on industrial and medical images.
- [DRAEM](https://github.com/VitjanZ/DRAEM) - Reconstruction and discriminative sub-networks trained on synthetic defects for surface anomaly detection and localisation.
- [Geti](https://github.com/open-edge-platform/geti) - Self-hosted platform for annotating images, training computer-vision models, including anomaly detection, and exporting them for local inference.
- [M3DM](https://github.com/nomewang/M3DM) - Multimodal anomaly detection that fuses RGB and 3D point-cloud features, evaluated on MVTec 3D-AD.
- [PatchCore](https://github.com/amazon-science/patchcore-inspection) - Reference implementation of PatchCore, which detects and localises anomalies by comparing patch features with a coreset memory bank of normal samples.
- [RD4AD](https://github.com/hq-deng/RD4AD) - Reverse knowledge distillation from a one-class embedding for unsupervised anomaly detection and localisation.
- [UniAD](https://github.com/zhiyuanyou/UniAD) - Transformer-based model that detects anomalies across many object classes with a single network.
- [VT-ADL](https://github.com/pankajmishra000/VT-ADL) - Vision-transformer network for image anomaly detection and localisation, released with the BTAD industrial dataset (dataset under CC BY-SA 4.0).

## Inspection datasets

*Image datasets of industrial parts and surfaces with defect annotations.*

- [ELPV](https://github.com/zae-bayern/elpv-dataset) - 2,624 electroluminescence images of functional and defective solar cells from photovoltaic modules, labelled with defect probabilities and cell type (CC BY-NC-SA 4.0, non-commercial).
- [KolektorSDD](https://www.vicos.si/resources/kolektorsdd/) - Surface-defect dataset of electrical commutator images with annotations of cracks, the predecessor of KolektorSDD2 (CC BY-NC-SA 4.0, non-commercial).
- [KolektorSDD2](https://www.vicos.si/resources/kolektorsdd2/) - Surface-defect dataset of more than 3,000 images of production items with pixel-level defect annotations (CC BY-NC-SA 4.0, non-commercial).
- [MPDD](https://github.com/stepanje/MPDD) - Metal Parts Defect Detection dataset of six kinds of metal parts photographed under varying conditions, with pixel-level annotations (CC BY-NC-SA 4.0, non-commercial).
- [MVTec 3D-AD](https://www.mvtec.com/company/research/datasets/mvtec-3d-ad) - High-resolution 3D scans with RGB images of ten object categories for unsupervised 3D anomaly detection (CC BY-NC-SA 4.0, non-commercial).
- [MVTec AD](https://www.mvtec.com/company/research/datasets/mvtec-ad) - Benchmark of more than 5,000 high-resolution images of 15 object and texture categories with pixel-precise defect annotations (CC BY-NC-SA 4.0, non-commercial).
- [MVTec AD 2](https://www.mvtec.com/company/research/datasets/mvtec-ad-2) - Follow-up to MVTec AD with harder scenarios such as transparent and reflective objects and changing lighting (CC BY-NC-SA 4.0, non-commercial).
- [MVTec LOCO AD](https://www.mvtec.com/company/research/datasets/mvtec-loco) - Dataset for detecting logical anomalies, such as missing or misplaced components, alongside structural defects (CC BY-NC-SA 4.0, non-commercial).
- [Real-IAD](https://realiad4ad.github.io/Real-IAD/) - Multi-view dataset of 30 object categories, each sample photographed from five viewpoints, for industrial anomaly detection (CC BY-NC-SA 4.0, non-commercial; download is gated behind accepting terms on Hugging Face).
- [Severstal: Steel Defect Detection](https://www.kaggle.com/c/severstal-steel-defect-detection) - Competition dataset of steel-sheet images with segmentation masks for four defect classes (Kaggle account and competition rules apply).
- [VisA](https://github.com/amazon-science/spot-diff) - Visual Anomaly dataset of 10,821 images across 12 object subsets, 1,200 of them anomalous, with pixel-level masks (CC BY 4.0).
- [VISION Datasets](https://huggingface.co/datasets/VISION-Workshop/VISION-Datasets) - Collection of 14 industrial inspection datasets with instance-segmentation masks for defects, released for the VISION workshop challenge (CC BY-NC 4.0, non-commercial).

## Predictive maintenance and time-series anomaly detection

*Libraries for fault diagnosis, remaining-useful-life estimation and anomaly detection on sensor signals.*

- [DeepOD](https://github.com/xuhongzuo/DeepOD) - PyTorch library of deep-learning outlier detection models for tabular and time-series data.
- [Orion](https://github.com/sintel-dev/Orion) - Library of unsupervised time-series anomaly detection pipelines with tooling to benchmark them on labelled signals.
- [ProgPy](https://github.com/nasa/progpy) - NASA framework for prognostics with physics-based and data-driven degradation models, state estimation and remaining-useful-life prediction (NASA Open Source Agreement).
- [PyOD](https://github.com/yzhao062/pyod) - Python library of outlier and anomaly detection algorithms behind a common scikit-learn style interface.
- [PyPOTS](https://github.com/WenjieDu/PyPOTS) - Python toolkit for imputation, forecasting, classification and anomaly detection on time series with missing values.
- [River](https://github.com/online-ml/river) - Python library for online machine learning on data streams, including drift detection and streaming anomaly detection.
- [RUL Datasets](https://github.com/tilman151/rul-datasets) - PyTorch Lightning data modules for remaining-useful-life benchmarks, including C-MAPSS, N-C-MAPSS, FEMTO and XJTU-SY (no licence file).
- [sktime](https://github.com/sktime/sktime) - Unified Python interface for time-series forecasting, classification, regression, clustering and anomaly detection.
- [STUMPY](https://github.com/stumpy-dev/stumpy) - Library for computing matrix profiles to find motifs, discords and anomalies in time series.
- [Time-Series-Library](https://github.com/thuml/Time-Series-Library) - Library of deep time-series models with shared benchmarks for forecasting, imputation, classification and anomaly detection.
- [tsfresh](https://github.com/blue-yonder/tsfresh) - Automatic extraction and statistical selection of time-series features, often applied to sensor data for condition monitoring.

## Condition-monitoring and prognostics datasets

*Fault and run-to-failure datasets from bearings, engines and other equipment.*

- [AI4I 2020 Predictive Maintenance Dataset](https://archive.ics.uci.edu/dataset/601/ai4i+2020+predictive+maintenance+dataset) - Synthetic dataset of 10,000 milling-machine records with process readings and five failure modes (CC BY 4.0).
- [C-MAPSS](https://data.nasa.gov/dataset/cmapss-jet-engine-simulated-data) - NASA simulated run-to-failure data for turbofan engines, a standard benchmark for remaining-useful-life estimation (licence not specified).
- [Condition Monitoring of Hydraulic Systems](https://archive.ics.uci.edu/dataset/447/condition+monitoring+of+hydraulic+systems) - Sensor readings from a hydraulic test rig labelled with the condition of its cooler, valve, pump and accumulator (CC BY 4.0).
- [CWRU Bearing Data Center](https://engineering.case.edu/bearingdatacenter) - Vibration recordings from ball bearings with seeded faults of several sizes and locations under different motor loads.
- [DCASE 2024 Task 2](https://dcase.community/challenge2024/task-first-shot-unsupervised-anomalous-sound-detection-for-machine-condition-monitoring) - Challenge on first-shot unsupervised anomalous sound detection for machine condition monitoring, with links to its development and evaluation data.
- [DCASE 2025 Task 2](https://dcase.community/challenge2025/task-first-shot-unsupervised-anomalous-sound-detection-for-machine-condition-monitoring) - 2025 edition of the challenge on first-shot unsupervised anomalous sound detection for machine condition monitoring, with links to its data.
- [MetroPT-3](https://archive.ics.uci.edu/dataset/791/metropt+3+dataset) - Analogue and digital sensor readings from the air production unit of a metro train compressor, with documented failures (CC BY 4.0).
- [MIMII](https://zenodo.org/records/3384388) - Sound recordings of normal and anomalous operation of industrial valves, pumps, fans and slide rails (CC BY-SA 4.0).
- [MIMII DUE](https://zenodo.org/records/4740355) - Sound recordings of normal and anomalous fans, gearboxes, pumps, slide rails and valves under domain shifts in operating and environmental conditions (CC BY-NC-SA 4.0, non-commercial).
- [Paderborn Bearing Data Center](https://mb.uni-paderborn.de/en/kat/research/bearing-datacenter) - Motor-current and vibration measurements of bearings with artificial and accelerated-lifetime damage (CC BY-NC 4.0, non-commercial).
- [PHM Society Data Repository](https://data.phmsociety.org/) - Datasets from the PHM Society's annual data challenges on fault diagnosis and prognostics; terms vary by dataset.
- [SCANIA Component X](https://arxiv.org/abs/2401.15199) - Paper describing a dataset of multivariate operational readouts, repair records and vehicle specifications for an anonymised engine component across a fleet of Scania trucks; the data is hosted by the Swedish National Data Service (CC BY 4.0).
- [SECOM](https://archive.ics.uci.edu/dataset/179/secom) - Semiconductor manufacturing process data with 591 sensor features and pass or fail yield labels (CC BY 4.0).
- [SKAB](https://github.com/waico/SKAB) - Skoltech Anomaly Benchmark of labelled multivariate sensor data from a water-circulation test rig, with evaluation code (GPL-3.0).
- [XJTU-SY Bearing Datasets](https://biaowang.tech/xjtu-sy-bearing-datasets/) - Run-to-failure vibration data from accelerated degradation tests of rolling-element bearings under three operating conditions (licence not specified).

## Time-series foundation models and forecasting

*Pre-trained forecasting models and libraries for plant and sensor time series.*

- [AutoGluon](https://github.com/autogluon/autogluon) - AutoML library whose time-series module ensembles statistical, deep-learning and pretrained forecasting models, including Chronos.
- [Chronos](https://github.com/amazon-science/chronos-forecasting) - Pretrained time-series forecasting models from Amazon, including Chronos-Bolt and Chronos-2, with code and weights under Apache-2.0.
- [Darts](https://github.com/unit8co/darts) - Python library for forecasting and anomaly detection on time series, with classical, machine-learning and deep-learning models behind one interface.
- [Granite Time Series](https://github.com/ibm-granite/granite-tsfm) - Tooling and notebooks for IBM's compact pretrained time-series models, including TinyTimeMixers (Apache-2.0).
- [Lag-Llama](https://github.com/time-series-foundation-models/lag-llama) - Decoder-only foundation model for probabilistic univariate forecasting that uses lagged values as features (Apache-2.0).
- [Moirai (uni2ts)](https://github.com/SalesforceAIResearch/uni2ts) - Library for training and running the Moirai universal forecasting models; the code is Apache-2.0 but the released Moirai weights are CC BY-NC 4.0 (non-commercial).
- [MOMENT](https://github.com/moment-timeseries-foundation-model/moment) - Family of open time-series foundation models for forecasting, classification, anomaly detection and imputation (MIT).
- [NeuralForecast](https://github.com/Nixtla/neuralforecast) - Collection of neural forecasting models, such as NHITS, TFT and PatchTST, with a common fit and predict interface.
- [Sundial](https://github.com/thuml/Sundial) - Generative time-series foundation models for zero-shot probabilistic forecasting (Apache-2.0).
- [Time-MoE](https://github.com/Time-MoE/Time-MoE) - Mixture-of-experts time-series foundation models for forecasting (Apache-2.0).
- [TimesFM](https://github.com/google-research/timesfm) - Pretrained decoder-only forecasting model from Google Research; code and weights up to version 2.5 are Apache-2.0, while TimesFM 3.0 weights are non-commercial.
- [TiRex](https://github.com/NX-AI/tirex) - xLSTM-based pretrained model for zero-shot forecasting (NXAI Community Licence, source-available, with extra commercial terms for large organisations).
- [Toto](https://github.com/DataDog/toto) - Time-series foundation model trained for observability metrics, with evaluation code for the BOOM benchmark (Apache-2.0).

## Process control and optimisation

*Control toolboxes, optimisers, process simulators and reinforcement-learning environments for running plants and buildings.*

- [acados](https://github.com/acados/acados) - Solvers for nonlinear optimal control and model predictive control designed for embedded use.
- [BOPTEST](https://github.com/ibpsa/project1-boptest) - Building Optimization Performance Test framework of containerised building emulators and key performance indicators for benchmarking HVAC control.
- [CasADi](https://github.com/casadi/casadi) - Symbolic framework for numerical optimisation with automatic differentiation, widely used to build model predictive controllers (LGPL-3.0).
- [CityLearn](https://github.com/citylearn-project/CityLearn) - Gymnasium environment for demand response and energy coordination across buildings with batteries, photovoltaics and heat pumps.
- [do-mpc](https://github.com/do-mpc/do-mpc) - Python toolbox for robust model predictive control and moving horizon estimation, built on CasADi (LGPL-3.0).
- [gym-electric-motor](https://github.com/upb-lea/gym-electric-motor) - Gymnasium environments that simulate electric motors, power converters and loads for training and testing motor controllers.
- [IDAES](https://github.com/IDAES/idaes-pse) - Process systems engineering framework for equation-oriented modelling and optimisation of chemical and energy processes, built on Pyomo.
- [NeuroMANCER](https://github.com/pnnl/neuromancer) - PyTorch framework for differentiable predictive control, physics-informed system identification and parametric constrained optimisation.
- [PC-Gym](https://github.com/MaximilianB2/pc-gym) - Reinforcement-learning environments for chemical process control, such as reactors, extraction columns and a cement precalciner, with constraints and disturbances.
- [pyTEP](https://github.com/ccreinartz11/pytep) - Python simulation interface for the Tennessee Eastman chemical process for setting up scenarios, changing operating conditions and recording data.
- [python-control](https://github.com/python-control/python-control) - Python library for analysing and designing feedback control systems with state-space and frequency-domain tools.
- [Sinergym](https://github.com/ugr-sail/sinergym) - Gymnasium environments for building energy and HVAC control that wrap EnergyPlus simulations.
- [Tennessee Eastman process code](https://github.com/camaramm/tennessee-eastman-profBraatz) - Fortran code for open- and closed-loop simulation of the Tennessee Eastman process, with the training and test data files widely used in fault-detection research.

## Industrial connectivity and data plumbing

*Protocol stacks, brokers and platforms that move data between machines and AI systems.*

- [ADS](https://github.com/Beckhoff/ADS) - Beckhoff's C++ library for the ADS protocol, used to read and write variables on TwinCAT PLCs.
- [Apache PLC4X](https://github.com/apache/plc4x) - Libraries in several languages for reading and writing PLC data over protocols such as Siemens S7, Modbus, OPC UA, Beckhoff ADS and EtherNet/IP.
- [Apache StreamPipes](https://github.com/apache/streampipes) - Self-service platform for connecting, processing and exploring industrial IoT data streams.
- [asyncua](https://github.com/FreeOpcUa/opcua-asyncio) - Python OPC UA client and server library built on asyncio, with a synchronous wrapper (LGPL-3.0).
- [benthos-umh](https://github.com/united-manufacturing-hub/benthos-umh) - Stream-processing engine based on Benthos with industrial inputs and outputs such as OPC UA, Modbus, Siemens S7, EtherNet/IP and Sparkplug.
- [Eclipse 4diac FORTE](https://github.com/eclipse-4diac/4diac-forte) - Portable runtime for IEC 61499 distributed control applications on small embedded devices.
- [Eclipse Milo](https://github.com/eclipse-milo/milo) - Java implementation of OPC UA client and server stacks (EPL-2.0).
- [Eclipse Mosquitto](https://github.com/eclipse-mosquitto/mosquitto) - Lightweight MQTT broker implementing MQTT 5.0, 3.1.1 and 3.1, with command-line clients.
- [Eclipse Paho MQTT Python](https://github.com/eclipse-paho/paho.mqtt.python) - MQTT client library for Python (EPL-2.0 or EDL-1.0).
- [Eclipse Sparkplug](https://github.com/eclipse-sparkplug/sparkplug) - Specification and compatibility kit for Sparkplug, which defines MQTT topic namespaces, payloads and session state for industrial data.
- [Eclipse Tahu](https://github.com/eclipse-tahu/tahu) - Reference implementations of Sparkplug clients and payload encoding in several languages.
- [EtherCAT Driver ROS 2](https://github.com/ICube-Robotics/ethercat_driver_ros2) - ros2_control hardware interface for EtherCAT modules such as servo drives and I/O terminals, built on the IgH EtherCAT master.
- [FUXA](https://github.com/frangoteam/FUXA) - Web-based SCADA and HMI software with drivers for Modbus, OPC UA, Siemens S7, MQTT and other protocols.
- [libplctag](https://github.com/libplctag/libplctag) - C library for reading and writing tags on Allen-Bradley and Modbus PLCs over Ethernet, with bindings for other languages (MPL-2.0).
- [MTConnect C++ Agent](https://github.com/mtconnect/cppagent) - Reference agent for MTConnect, the standard for collecting data from machine tools and other manufacturing equipment.
- [MTConnect.NET](https://github.com/TrakHound/MTConnect.NET) - .NET library for building MTConnect agents, adapters and clients, with pre-built agent applications.
- [Neuron](https://github.com/emqx/neuron) - Industrial IoT connectivity server that collects data over industrial protocols and publishes it over MQTT (LGPL-3.0).
- [node-opcua](https://github.com/node-opcua/node-opcua) - OPC UA client and server stack for Node.js, written in TypeScript.
- [Node-RED](https://github.com/node-red/node-red) - Flow-based low-code tool for event-driven applications, often used with community nodes for OPC UA, Modbus and MQTT.
- [OPC UA .NET Standard](https://github.com/OPCFoundation/UA-.NETStandard) - OPC Foundation reference implementation of the OPC UA stack for .NET, with client and server samples.
- [OPC UA Nodesets](https://github.com/OPCFoundation/UA-Nodeset) - OPC Foundation repository of companion-specification information models in NodeSet XML, including OPC UA for Robotics and for Machine Tools.
- [open62541](https://github.com/open62541/open62541) - Portable C implementation of OPC UA (IEC 62541) clients and servers (MPL-2.0).
- [OpenPLC Runtime](https://github.com/Autonomy-Logic/openplc-runtime) - Open PLC runtime, version 4, that executes IEC 61131-3 programs built with the OpenPLC Editor (GPL-3.0).
- [pyads](https://github.com/stlehmann/pyads) - Python wrapper for the Beckhoff TwinCAT ADS library.
- [PyModbus](https://github.com/pymodbus-dev/pymodbus) - Modbus client, server and simulator implemented in Python.
- [python-snap7](https://github.com/gijzelaerr/python-snap7) - Python library for communicating with Siemens S7 PLCs.
- [rosbridge_suite](https://github.com/RobotWebTools/rosbridge_suite) - JSON-over-WebSocket bridge to ROS topics, services and parameters, often used to link HMIs, web tools and non-ROS systems to robots.
- [United Manufacturing Hub](https://github.com/united-manufacturing-hub/united-manufacturing-hub) - Edge and Kubernetes deployments for ingesting, contextualising and storing factory data in a unified namespace.
- [Zenoh plugin for ROS 2](https://github.com/eclipse-zenoh/zenoh-plugin-ros2dds) - Bridge that carries ROS 2 DDS traffic over Zenoh, for connecting robots across networks and to plant or cloud systems (EPL-2.0 or Apache-2.0).

## ROS-Industrial and robot integration

*ROS 2 drivers, control frameworks, and motion- and tool-path planning for industrial robots.*

- [ABB ROS 2](https://github.com/PickNikRobotics/abb_ros2) - ros2_control hardware interface and MoveIt configurations for ABB robots, using the Externally Guided Motion and Robot Web Services interfaces.
- [FANUC ROS 2 Driver](https://github.com/FANUC-CORPORATION/fanuc_driver) - FANUC's ROS 2 driver for its robot controllers, with ros2_control integration.
- [KUKA drivers](https://github.com/kroshu/kuka_drivers) - ROS 2 drivers for KUKA robots on KSS and iiQKA controllers, combining community drivers with KUKA's officially supported packages.
- [MotoROS2](https://github.com/Yaskawa-Global/motoros2) - ROS 2 node that runs on Yaskawa Motoman robot controllers, built on micro-ROS.
- [MoveIt 2](https://github.com/moveit/moveit2) - Motion-planning framework for ROS 2 manipulators, with kinematics, collision checking, trajectory processing and planning-scene tools.
- [Noether](https://github.com/ros-industrial/noether) - ROS-Industrial library that segments surface meshes and generates tool paths for processes such as painting, sanding and inspection.
- [REACH](https://github.com/ros-industrial/reach_ros2) - ROS 2 packages for REACH, a ROS-Industrial tool that evaluates and visualises how well a robot can reach a set of target poses in a work cell.
- [ros2_canopen](https://github.com/ros-industrial/ros2_canopen) - ROS-Industrial CANopen driver framework for ROS 2, including CiA 402 motor drives and ros2_control integration.
- [ros2_control](https://github.com/ros-controls/ros2_control) - Hardware abstraction and controller management framework for ROS 2.
- [Tesseract](https://github.com/tesseract-robotics/tesseract) - Motion-planning environment from the ROS-Industrial community with collision checking, kinematics and planners such as TrajOpt and OMPL.
- [Universal Robots ROS 2 Driver](https://github.com/UniversalRobots/Universal_Robots_ROS2_Driver) - ROS 2 driver for Universal Robots CB3 and e-Series arms.

## Robot description, CAD and asset interchange

*CAD-to-robot exporters, robot description formats (URDF, SDFormat, MJCF, OpenUSD), validators and converters between them.*

- [ACDC4Robot](https://github.com/ACDC4Robot/Fusion360) - Fusion 360 add-in that exports a robot CAD assembly to URDF, SDFormat and MJCF descriptions.
- [CROSS](https://github.com/galou/freecad.cross) - FreeCAD workbench for building robot description packages in URDF or xacro from CAD models (LGPL-2.1).
- [gz-usd](https://github.com/gazebosim/gz-usd) - Command-line tools from the Gazebo project that convert between SDFormat and OpenUSD files.
- [MJCF XML reference](https://mujoco.readthedocs.io/en/stable/XMLreference.html) - Reference for MJCF, the XML model format of the MuJoCo simulator, covering bodies, joints, actuators, sensors and assets.
- [MuJoCo Menagerie](https://github.com/google-deepmind/mujoco_menagerie) - Collection of MJCF models of robot arms, grippers, mobile manipulators and humanoids for MuJoCo (licences vary by model).
- [onshape-to-robot](https://github.com/Rhoban/onshape-to-robot) - Converter that exports an Onshape CAD assembly through the Onshape API to URDF, SDFormat or MJCF.
- [OpenUSD](https://github.com/PixarAnimationStudios/OpenUSD) - Universal Scene Description libraries and tools for composing 3D scenes and assets, used as the asset format of Isaac Sim and other simulators (Tomorrow Open Source Technology Licence, a modified Apache-2.0).
- [Phobos](https://github.com/dfki-ric/phobos) - Blender add-on and command-line tool for building, editing and exporting robot models as URDF, SDFormat and SMURF.
- [SDFormat](https://github.com/gazebosim/sdformat) - Specification and C++ parser for the Simulation Description Format, which describes robots, sensors and whole worlds for Gazebo.
- [SolidWorks to URDF Exporter](https://github.com/ros/solidworks_urdf_exporter) - SolidWorks add-in that exports parts and assemblies as a URDF package with meshes.
- [URDF XML specification](https://wiki.ros.org/urdf/XML) - ROS reference for the elements of the Unified Robot Description Format, including links, joints, transmissions and sensors.
- [urdf-usd-converter](https://github.com/newton-physics/urdf-usd-converter) - Converter from URDF robot descriptions to OpenUSD assets, from the Newton physics project.
- [urdf2mjcf](https://github.com/kscalelabs/urdf2mjcf) - Python tool that converts URDF robot descriptions to MJCF for MuJoCo.
- [urdfdom](https://github.com/ros/urdfdom) - C++ URDF parser with the `check_urdf` and `urdf_to_graphviz` command-line tools for validating and inspecting robot descriptions.
- [worldir](https://github.com/darg-labs/worldir) - Command-line compiler that reads STEP assemblies into a typed engineering IR of parts, holes and shafts, fits and fastener stacks, and derives screw-by-screw assembly operations and robot-cell requirements, with a read-only MCP server for agents (maintained by the list authors).
- [xacro](https://github.com/ros/xacro) - XML macro language and processor for writing shorter, parameterised URDF files.

## Robot cell simulation and virtual commissioning

*Simulators, simulated hardware interfaces and PLC engineering tools for designing robot cells and testing control code before it reaches the floor.*

- [Drake](https://github.com/RobotLocomotion/drake) - Toolbox for modelling, simulating and optimising robots, with multibody dynamics, contact, motion planning and control design.
- [Eclipse 4diac IDE](https://github.com/eclipse-4diac/4diac-ide) - Engineering tool for designing, deploying and monitoring IEC 61499 distributed control applications, used with the 4diac FORTE runtime (EPL-2.0).
- [Gazebo](https://github.com/gazebosim/gz-sim) - Robot simulator with physics, sensors and rendering, integrated with ROS 2 and described in SDFormat.
- [gz_ros2_control](https://github.com/ros-controls/gz_ros2_control) - ros2_control plugin for Gazebo that runs the same controllers against a simulated robot as against the hardware.
- [Isaac Sim](https://github.com/isaac-sim/IsaacSim) - NVIDIA robot simulator built on OpenUSD with GPU physics, sensor simulation and ROS 2 bridges (Apache-2.0; building or running it needs NVIDIA components under separate terms).
- [MuJoCo](https://github.com/google-deepmind/mujoco) - Physics engine for articulated bodies with contact, used for robot simulation, control and learning, with MJCF as its model format.
- [mujoco_ros2_control](https://github.com/ros-controls/mujoco_ros2_control) - ros2_control hardware interface and sensor plugins for running ROS 2 controllers against a MuJoCo simulation.
- [Open Industry Project](https://github.com/Open-Industry-Project/Open-Industry-Project) - 3D simulator for warehouses and manufacturing lines whose conveyors, sensors and motors are wired to a built-in or external PLC to test control programs.
- [OpenPLC Editor](https://github.com/Autonomy-Logic/openplc-editor) - IDE for writing and debugging IEC 61131-3 programs, such as ladder logic and structured text, for the OpenPLC Runtime (GPL-3.0).

## Digital twins and plant simulation

*Modelling, co-simulation and asset-description tools for virtual copies of plants and equipment.*

- [AAS Metamodel specification](https://github.com/admin-shell-io/aas-specs-metamodel) - Source of the IDTA-01001 specification that defines the Asset Administration Shell metamodel (CC BY 4.0).
- [DWSIM](https://github.com/DanWBR/dwsim11) - Chemical process simulator for modelling, simulating and optimising steady-state and dynamic process flowsheets (GPL-3.0).
- [Eclipse AASX Package Explorer](https://github.com/eclipse-aaspe/package-explorer) - Viewer and editor for Asset Administration Shell packages (AASX), the Industry 4.0 digital-twin format.
- [Eclipse BaSyx Java Server SDK](https://github.com/eclipse-basyx/basyx-java-server-sdk) - Repository and registry servers for Asset Administration Shell digital twins.
- [Eclipse BaSyx Python SDK](https://github.com/eclipse-basyx/basyx-python-sdk) - Python implementation of the Asset Administration Shell metamodel, with serialisation and server components.
- [Eclipse Ditto](https://github.com/eclipse-ditto/ditto) - Framework for managing digital twins of devices as JSON documents, with APIs, search and connectivity to MQTT, AMQP, Kafka and HTTP.
- [FA³ST Service](https://github.com/FraunhoferIOSB/FAAAST-Service) - Fraunhofer implementation of an Asset Administration Shell server with the standard HTTP API and asset connections over OPC UA, MQTT and HTTP.
- [FIWARE Orion-LD](https://github.com/FIWARE/context.Orion-LD) - NGSI-LD context broker for managing the current state of digital twins of devices and assets (AGPL-3.0).
- [FMI Standard](https://github.com/modelica/fmi-standard) - Specification of the Functional Mock-up Interface for exchanging and co-simulating dynamic models between tools.
- [FMPy](https://github.com/CATIA-Systems/FMPy) - Python library for validating and simulating Functional Mock-up Units (BSD-2-Clause).
- [Modelica Standard Library](https://github.com/modelica/ModelicaStandardLibrary) - Library of Modelica models for mechanical, electrical, magnetic, thermal, fluid and control components.
- [OpenModelica](https://github.com/OpenModelica/OpenModelica) - Modelica-based environment for modelling, simulating and optimising physical systems (OSMC Public Licence, with a GPL-3.0 option).
- [OpenTwins](https://github.com/ertis-research/opentwins) - Platform for composing digital twins from open components such as Eclipse Ditto, Kafka, InfluxDB and Grafana, with 3D visualisation and simulation support.
- [PyFMI](https://github.com/modelon-community/PyFMI) - Python package for loading and simulating Functional Mock-up Units for model exchange and co-simulation (LGPL-3.0).
- [salabim](https://github.com/salabim/salabim) - Python discrete-event simulation package with processes, queues, resources, statistics and animation.
- [SimPy](https://gitlab.com/team-simpy/simpy) - Process-based discrete-event simulation framework for Python, commonly used for production-line and factory models.

## Fleet management and interoperability

*Interface standards and open fleet managers that let mobile robots and AGVs from different vendors share one site.*

- [free_fleet](https://github.com/open-rmf/free_fleet) - Fleet adapter that lets robots without their own fleet manager, such as Nav2-based ROS 2 robots, join an Open-RMF deployment.
- [Isaac Mission Dispatch](https://github.com/nvidia-isaac/isaac_mission_dispatch) - Cloud service that assigns missions to robot fleets and tracks their state, using the VDA 5050 protocol over MQTT.
- [MassRobotics AMR Interoperability Standard](https://github.com/MassRobotics-AMR/AMR_Interop_Standard) - Specification, JSON schema and example sender and receiver for the MassRobotics standard by which autonomous mobile robots from different vendors report status and location (no licence file).
- [Open-RMF](https://github.com/open-rmf/rmf) - Robotics Middleware Framework for sharing lifts, doors and corridors among mixed robot fleets, with traffic scheduling and task allocation.
- [openTCS](https://github.com/openTCS/opentcs) - Fraunhofer IML transportation control system for fleets of automated guided vehicles and mobile robots, with routing, scheduling and vehicle drivers.
- [ROS AMR interoperability packages](https://github.com/inorbit-ai/ros_amr_interop) - ROS packages that connect robots to interoperability standards, including a VDA 5050 connector, a MassRobotics status sender and an Open-RMF fleet adapter.
- [VDA 5050](https://github.com/VDA5050/VDA5050) - Specification of the MQTT and JSON interface between automated guided vehicles or mobile robots and a master control system.

## Logistics and intralogistics

*Simulators, path-finding and routing solvers, and benchmarks for warehouses, fulfilment and in-plant transport. The sibling list [Awesome Warehouse Simulation](https://github.com/darg-labs/awesome-warehouse-simulation) covers this area in more depth.*

- [LaCAM3](https://github.com/Kei18/lacam3) - Multi-agent path-finding solver that finds solutions for thousands of agents quickly and refines them towards optimal ones.
- [League of Robot Runners Start-Kit](https://github.com/MAPF-Competition/Start-Kit) - Starter code and simulator for the League of Robot Runners competition on lifelong multi-robot path finding and task scheduling.
- [MovingAI MAPF benchmarks](https://movingai.com/benchmarks/mapf.html) - Standard grid maps and scenario files, including warehouse layouts, for evaluating multi-agent path-finding algorithms.
- [Nav2](https://github.com/ros-navigation/navigation2) - ROS 2 navigation framework for mobile robots, with planners, controllers, behaviour trees and docking (Apache-2.0, with some packages under LGPL-2.1).
- [POGEMA](https://github.com/Cognitive-AI-Systems/pogema) - Grid environment for partially observable multi-agent path finding, with benchmark maps and baselines for learning-based and search-based methods.
- [PyVRP](https://github.com/PyVRP/PyVRP) - Python package for vehicle routing problems with time windows, capacities and other constraints, built on hybrid genetic search.
- [WareMax](https://github.com/darg-labs/waremax) - Deterministic simulator of a robotic mobile fulfilment system, released as Gymnasium environments for robot-to-task dispatching, with heuristic and search-based baselines (maintained by the list authors).

## Manufacturing scheduling and planning

*Solvers, environments and instance libraries for shop-floor scheduling.*

- [FJSP-DRL](https://github.com/songwenas12/fjsp-drl) - Code for flexible job-shop scheduling with graph neural networks and deep reinforcement learning.
- [Graph-JSP-Env](https://github.com/Alexander-Nasuta/graph-jsp-env) - Gymnasium environment for the job-shop problem based on the disjunctive-graph representation.
- [Job Shop Lib](https://github.com/Pabloo22/job_shop_lib) - Python library for creating, solving and visualising job-shop problems with dispatching rules, simulated annealing, CP-SAT and graph-based reinforcement-learning environments.
- [JSPLIB](https://github.com/tamy0612/JSPLIB) - Job-shop benchmark instances, including the Taillard, Lawrence and Fisher-Thompson sets, with known optima or bounds (no licence file).
- [L2D](https://github.com/zcaicaros/L2D) - Code for learning job-shop dispatching rules with graph neural networks and deep reinforcement learning (no licence file).
- [OR-Library job-shop instances](http://people.brunel.ac.uk/~mastjjb/jeb/orlib/jobshopinfo.html) - Classic collection of job-shop scheduling test instances from OR-Library.
- [OR-Tools](https://github.com/google/or-tools) - Operations-research suite with the CP-SAT solver, which is widely used for job-shop and other scheduling problems.
- [PSPLIB](https://www.om-db.wi.tum.de/psplib/) - Library of resource-constrained project scheduling instances with best known solutions.
- [PyJobShop](https://github.com/PyJobShop/PyJobShop) - Python library for modelling and solving production scheduling problems, such as flexible job shops, with constraint programming.
- [RL4CO](https://github.com/ai4co/rl4co) - PyTorch library for reinforcement learning on combinatorial optimisation, including job-shop and flexible job-shop scheduling environments.
- [Timefold Solver](https://github.com/TimefoldAI/timefold-solver) - Constraint solver for Java and Kotlin used for production scheduling, employee rostering and vehicle routing.

## Process mining

*Libraries, formats and event-log datasets for reconstructing and analysing production and logistics processes from event data such as MES and ERP logs.*

- [BPI Challenge](https://www.tf-pm.org/competitions-awards/bpi-challenge) - Annual challenge of the IEEE Task Force on Process Mining that publishes real-world event logs, widely used as benchmark data.
- [bupaR](https://github.com/bupaverse/bupaR) - R packages for importing, exploring, visualising and discovering process models from event logs.
- [Cortado](https://github.com/cortado-tool/cortado) - Process-mining tool for interactive and incremental discovery of process models from event logs (GPL-3.0).
- [OCEL standard](https://www.ocel-standard.org/) - Specification of the Object-Centric Event Log format, for event data in which each event refers to several objects such as orders, items and machines.
- [PM4Py](https://github.com/process-intelligence-solutions/pm4py) - Python library for process discovery, conformance checking and analysis of event logs, including object-centric logs (AGPL-3.0).
- [ProMoAI](https://github.com/fit-process-mining/ProMoAI) - Tools that use language models to generate process models from text or event logs and to answer analysis questions over event logs (AGPL-3.0).

## Robot skills, behaviours and agents

*Behaviour trees, state machines, skill and task frameworks, and integrations that let language-model agents call robot capabilities.*

- [BehaviorTree.CPP](https://github.com/BehaviorTree/BehaviorTree.CPP) - C++ library for behaviour trees defined in XML, with asynchronous actions, logging and a companion ROS 2 integration package.
- [FlexBE](https://github.com/FlexBE/flexbe_behavior_engine) - Behaviour engine for hierarchical state machines in ROS 2, with a graphical editor and operator supervision at run time.
- [graith](https://github.com/darg-labs/graith) - Bundle format and command-line tool that packages a robot skill's policy with its haud safety rules, its evaluation receipts and an Agent Skills SKILL.md, pins every file by hash, and re-runs the evaluations to check them against the receipts (maintained by the list authors).
- [MoveIt Task Constructor](https://github.com/moveit/moveit_task_constructor) - Framework for composing manipulation tasks such as pick and place from planning stages that are solved together.
- [PlanSys2](https://github.com/PlanSys2/ros2_planning_system) - PDDL-based task-planning system for ROS 2 that executes plans as behaviour trees.
- [py_trees](https://github.com/splintered-reality/py_trees) - Python implementation of behaviour trees, with ROS 2 integration in the companion py_trees_ros package.
- [RAI](https://github.com/RobotecAI/rai) - Agent framework for ROS 2 robots that gives language-model agents tools for perception, navigation and manipulation.
- [ROS MCP Server](https://github.com/robotmcp/ros-mcp-server) - Model Context Protocol server that lets language-model clients inspect and publish ROS topics and call services through rosbridge.
- [ROSA](https://github.com/nasa-jpl/rosa) - NASA JPL agent for inspecting and operating ROS 1 and ROS 2 systems in natural language, built on LangChain.
- [SMACH](https://github.com/ros/executive_smach) - Python library for hierarchical state machines with ROS integration, used to script robot tasks.
- [YASMIN](https://github.com/uleroboticsgroup/yasmin) - State-machine library for ROS 2 in Python and C++, with a web viewer.

## Robot software packaging and reproducible builds

*Build, dependency and environment tools for shipping the same robot software stack to every developer machine, CI runner and robot.*

- [colcon](https://github.com/colcon/colcon-core) - Command-line tool that builds and tests sets of ROS 2 and other packages in dependency order.
- [nix-ros-overlay](https://github.com/lopsided98/nix-ros-overlay) - Nix overlay that packages ROS 1 and ROS 2 distributions for pinned, reproducible robot-software environments.
- [pixi](https://github.com/prefix-dev/pixi) - Cross-platform package and environment manager for conda packages, with lock files, commonly used with RoboStack to install ROS.
- [RoboStack](https://github.com/RoboStack/ros-jazzy) - Conda packages of ROS distributions for Linux, macOS and Windows, installable with pixi, mamba or conda; this repository holds the ROS 2 Jazzy recipes.
- [rocker](https://github.com/osrf/rocker) - Tool that runs Docker containers with extensions for GPUs, X11, user mapping and home-directory mounts, often used for ROS development images.
- [rosdep](https://github.com/ros-infrastructure/rosdep) - Tool that installs the system dependencies declared by ROS packages on many operating systems.
- [vcs2l](https://github.com/ros-infrastructure/vcs2l) - Fork of vcstool for importing and updating the many repositories of a ROS workspace from a single file.

## Requirements and traceability

*Tools for writing requirements as text or models and tracing them through design, code and tests.*

- [BASIL](https://github.com/elisa-tech/BASIL) - ELISA project tool for tracing software specifications to work items such as requirements, tests and justifications, with a web interface and REST API (GPL-2.0).
- [Doorstop](https://github.com/doorstop-dev/doorstop) - Requirements management tool that stores items as text files in version control and checks the links between documents (LGPL-3.0).
- [Eclipse Capella](https://github.com/eclipse-capella/capella) - Model-based systems engineering workbench implementing the Arcadia method for architecture, functional analysis and requirement allocation (EPL-2.0).
- [ettle](https://github.com/darg-labs/ettle) - Command-line tool for robotics project and system integration that keeps the requirements, hazards, calibrations, test evidence and release gates of a programme's projects and subsystems as typed records in git, checks YAML gates against them, and lets coding agents propose records through an MCP server for a person to approve (maintained by the list authors).
- [LOBSTER](https://github.com/bmw-software-engineering/lobster) - BMW tool that produces traceability and requirements-coverage reports linking requirements, code and tests (AGPL-3.0).
- [OpenFastTrace](https://github.com/itsallcode/openfasttrace) - Requirements tracing suite that follows specification items through documents, code and tests and reports coverage gaps (GPL-3.0).
- [Sphinx-Needs](https://github.com/useblocks/sphinx-needs) - Sphinx extension for writing requirements, specifications and test cases as linked objects in documentation, with filters, tables and graphs.
- [StrictDoc](https://github.com/strictdoc-project/strictdoc) - Tool for writing requirements and technical documents in a text format, with traceability, a web editor and ReqIF export.

## Hazard analysis and functional safety

*Tools for STPA, FMEA and fault-tree analysis, and openly readable guidance for applying robot and machinery safety standards. ISO 10218, ISO/TS 15066, ISO 13849 and IEC 61508 are sold by ISO and IEC and are not reproduced here. Runtime safety filters, shields and verification tools are covered in the sibling list [Awesome Robot Safety](https://github.com/darg-labs/awesome-robot-safety).*

- [Ferrocene](https://github.com/ferrocene/ferrocene) - Rust compiler toolchain qualified for safety-critical development under standards including IEC 61508 and ISO 26262.
- [Gaphor](https://github.com/gaphor/gaphor) - UML and SysML modelling tool that supports RAAML, the OMG language for safety and reliability analyses such as fault trees and STPA.
- [haud](https://github.com/darg-labs/haud) - Safety shield for robot policies, including RL agents, language-model planners and VLAs, that checks each action against answer-set rules and blocks or replaces unsafe ones, as a Rust crate with Python bindings (maintained by the list authors).
- [IFA collaborative robots](https://www.dguv.de/ifa/fachinfos/kollaborierende-roboter/index-2.jsp) - Technical information from the German Social Accident Insurance's safety institute on collaborative robots, including medical and biomechanical requirements and a pain threshold map for human-robot contact.
- [NASA System Safety Handbook](https://ntrs.nasa.gov/citations/20120003291) - NASA handbook, volume 1, setting out a system safety framework of hazard analysis, risk-informed decisions and safety cases.
- [PASTA](https://github.com/kieler/pasta) - VS Code extension with a textual language for STPA that generates control-structure diagrams, fault trees and LTL formulas from unsafe control actions (EPL-2.0).
- [RAMSTK](https://github.com/ReliaQualAssociates/ramstk) - Reliability, availability, maintainability and safety toolkit with modules for hazard analysis, FMEA and FMECA, and reliability prediction.
- [SISTEMA](https://www.dguv.de/ifa/praxishilfen/practical-solutions-machine-safety/software-sistema/index.jsp) - IFA software for evaluating the performance level of machine safety functions under ISO 13849-1 (free of charge, not open source).
- [STPA Handbook](https://psas.mit.edu/get_file.php?name=STPA_handbook.pdf) - Free handbook from the MIT Partnership for Systems Approaches to Safety and Security on carrying out STPA, a system-theoretic hazard analysis method.
- [STPA Viewpoint for Capella](https://github.com/labs4capella/stpa-capella) - Experimental add-on for carrying out STPA analyses in a model-based way, standalone or with Capella architecture models (EPL-2.0).

## Robot software testing and CI

*Integration-test frameworks, CI actions, test management and quality guidance for robot software.*

- [action-ros-ci](https://github.com/ros-tooling/action-ros-ci) - GitHub Action that builds and tests ROS 2 packages with colcon, usually paired with setup-ros.
- [industrial_ci](https://github.com/ros-industrial/industrial_ci) - ROS-Industrial CI scripts that build and test ROS and ROS 2 repositories in Docker on GitHub Actions, GitLab CI and other services.
- [Kiwi TCMS](https://github.com/kiwitcms/kiwitcms) - Test case management system for planning test runs, recording results and linking them to bug trackers and automated test frameworks (GPL-2.0).
- [launch_testing](https://github.com/ros2/launch/tree/rolling/launch_testing) - ROS 2 framework for integration tests that start nodes from a launch description and check their output and exit codes, with launch_pytest as a pytest-based alternative.
- [REP 2004](https://www.ros.org/reps/rep-2004.html) - ROS Enhancement Proposal that defines package quality levels through requirements on versioning, documentation, testing, coverage and dependencies.
- [Robot Framework](https://github.com/robotframework/robotframework) - Keyword-driven framework for acceptance testing and automation, with a large ecosystem of test libraries.
- [rosbag2](https://github.com/ros2/rosbag2) - Recording and playback of ROS 2 topics, used to capture field data and replay it in regression tests.
- [setup-ros](https://github.com/ros-tooling/setup-ros) - GitHub Action that installs ROS 2 and its build tools on CI runners.

## Language models and agents for industrial operations

*Early open work on language models and agents for operating and maintaining industrial systems.*

- [Agents4PLC](https://github.com/Luoji-zju/Agents4PLC_release) - Benchmark of natural-language PLC tasks with formal specifications and reference IEC 61131-3 Structured Text, released with the Agents4PLC paper; the full agent framework is not published.
- [AnomalyGPT](https://github.com/CASIA-LMC-Lab/AnomalyGPT) - Large vision-language model that detects and localises industrial anomalies and answers questions about them (CC BY-NC-SA 4.0, non-commercial).
- [AssetOpsBench](https://github.com/ibm-foundation/AssetOpsBench) - Benchmark and framework for building and evaluating AI agents on industrial asset operations and maintenance tasks, with MCP tool servers and scenarios.
- [FailureSensorIQ](https://huggingface.co/datasets/ibm-research/FailureSensorIQ) - Multiple-choice question-answering dataset that tests language models on relationships between sensors and failure modes of industrial assets (Apache-2.0).
- [LLM4PLC](https://github.com/AICPS/LLM_4_PLC) - Code and prompts for a pipeline that generates PLC programs with language models and checks them with compilers and model checkers (no licence file).
- [MMAD](https://github.com/jam-cc/MMAD) - Benchmark of multimodal large language models on industrial anomaly detection questions, with data and a leaderboard (no licence file).
- [Myriad](https://github.com/tzjtatata/Myriad) - Large multimodal model that uses anomaly maps from vision experts to detect and describe industrial anomalies (no licence file).
- [PIDQA](https://github.com/mgupta70/PIDQA) - Question-answering dataset of 64,000 questions about 500 piping and instrumentation diagram sheets (CC0-1.0).

## Benchmarks

*Benchmark suites for comparing anomaly detection and forecasting methods.*

- [ADBench](https://github.com/Minqi824/ADBench) - Benchmark of anomaly detection algorithms on tabular datasets under different levels of supervision and types of anomaly.
- [fev](https://github.com/autogluon/fev) - Library for defining and running reproducible time-series forecasting benchmarks.
- [GIFT-Eval](https://github.com/SalesforceAIResearch/gift-eval) - Forecasting benchmark spanning many domains, frequencies and horizons, with a public leaderboard for time-series foundation models.
- [IM-IAD](https://github.com/M-3LAB/open-iad) - Benchmark code for industrial image anomaly detection under unsupervised, few-shot, continual and noisy-label settings (no licence file).
- [TimeEval](https://github.com/TimeEval/TimeEval) - Evaluation tool for running time-series anomaly detection algorithms over many datasets with consistent metrics.
- [TSB-AD](https://github.com/thedatumorg/TSB-AD) - Time-series anomaly detection benchmark with curated univariate and multivariate datasets, algorithm implementations and evaluation measures.

## Papers

*Papers behind the main methods, tools and benchmarks on this list.*

- [A decoder-only foundation model for time-series forecasting](https://arxiv.org/abs/2310.10688) - Paper introducing TimesFM, a patched decoder-only model pretrained on a large time-series corpus.
- [A Survey of Behavior Trees in Robotics and AI](https://arxiv.org/abs/2005.05842) - Survey of behaviour trees in robotics and AI, covering design methods, learning and analysis.
- [Anomalib: A Deep Learning Library for Anomaly Detection](https://arxiv.org/abs/2202.08341) - Paper describing the design of the Anomalib library and its benchmarks of visual anomaly detection models.
- [AssetOpsBench: Benchmarking AI Agents for Task Automation in Industrial Asset Operations and Maintenance](https://arxiv.org/abs/2506.03828) - Paper introducing a benchmark of multi-agent tasks over sensor data, failure knowledge and work orders for industrial assets.
- [Chronos: Learning the Language of Time Series](https://arxiv.org/abs/2403.07815) - Paper that tokenises time-series values and trains language-model architectures for zero-shot forecasting.
- [EfficientAD: Accurate Visual Anomaly Detection at Millisecond-Level Latencies](https://arxiv.org/abs/2303.14535) - Paper on a lightweight student-teacher method for fast visual anomaly detection.
- [Enabling Novel Mission Operations and Interactions with ROSA: The Robot Operating System Agent](https://arxiv.org/abs/2410.06472) - Paper describing NASA JPL's language-model agent for inspecting and operating ROS systems.
- [Learning to Dispatch for Job Shop Scheduling via Deep Reinforcement Learning](https://arxiv.org/abs/2010.12367) - Paper that learns size-agnostic dispatching rules for job-shop scheduling with graph neural networks.
- [LLM4PLC: Harnessing Large Language Models for Verifiable Programming of PLCs in Industrial Control Systems](https://arxiv.org/abs/2401.05443) - Paper on generating PLC code with language models in a loop with syntax checkers, model checkers and user feedback.
- [MOMENT: A Family of Open Time-series Foundation Models](https://arxiv.org/abs/2402.03885) - Paper describing open pretrained models for several time-series tasks and the Time Series Pile corpus.
- [PaDiM: a Patch Distribution Modeling Framework for Anomaly Detection and Localization](https://arxiv.org/abs/2011.08785) - Paper modelling the distribution of pretrained patch embeddings to detect and localise anomalies.
- [PC-Gym: Benchmark Environments For Process Control Problems](https://arxiv.org/abs/2410.22093) - Paper presenting reinforcement-learning environments and baselines for chemical process control.
- [POGEMA: A Benchmark Platform for Cooperative Multi-Agent Pathfinding](https://arxiv.org/abs/2407.14931) - Paper presenting the POGEMA environments, evaluation protocol and baselines for multi-agent path finding.
- [Process Mining for Python (PM4Py): Bridging the Gap Between Process- and Data Science](https://arxiv.org/abs/1905.06169) - Paper introducing the PM4Py process-mining library.
- [Real-IAD: A Real-World Multi-View Dataset for Benchmarking Versatile Industrial Anomaly Detection](https://arxiv.org/abs/2403.12580) - Paper introducing the Real-IAD multi-view dataset and its evaluation protocols.
- [Robot Operating System 2: Design, Architecture, and Uses In The Wild](https://arxiv.org/abs/2211.07752) - Paper describing the design of ROS 2, its communication, security and real-time features, and its use in production systems.
- [SPot-the-Difference Self-Supervised Pre-training for Anomaly Detection and Segmentation](https://arxiv.org/abs/2207.14315) - Paper introducing the VisA dataset and a self-supervised pre-training method for anomaly detection.
- [Towards Total Recall in Industrial Anomaly Detection](https://arxiv.org/abs/2106.08265) - Paper introducing PatchCore, a memory-bank method for cold-start industrial anomaly detection.
- [Understanding URDF: A Dataset and Analysis](https://arxiv.org/abs/2308.00514) - Paper presenting a dataset of URDF files from industrial and research organisations and analysing their structure and common problems.
- [Unified Training of Universal Time Series Forecasting Transformers](https://arxiv.org/abs/2402.02592) - Paper introducing Moirai and the LOTSA pretraining archive.
- [WinCLIP: Zero-/Few-Shot Anomaly Classification and Segmentation](https://arxiv.org/abs/2303.14814) - Paper adapting CLIP with window-based prompts for zero- and few-shot industrial anomaly detection.

## Related lists

*Other curated lists that overlap with this one.*

- [Anomaly Detection Resources](https://github.com/yzhao062/anomaly-detection-resources) - Books, papers, videos and toolboxes on anomaly detection in general.
- [Awesome Digital Twins](https://github.com/edt-community/awesome-digital-twins) - Definitions, software, books, lectures and papers on digital twins.
- [Awesome Industrial Anomaly Detection](https://github.com/M-3LAB/awesome-industrial-anomaly-detection) - Papers and datasets for industrial image anomaly and defect detection.
- [Awesome Industrial Control System Security](https://github.com/hslatman/awesome-industrial-control-system-security) - Resources on the security of industrial control systems.
- [Awesome Industrial Datasets](https://github.com/jonathanwvd/awesome-industrial-datasets) - Collection of public datasets from industrial domains.
- [Awesome Industrial Protocols](https://github.com/Orange-Cyberdefense/awesome-industrial-protocols) - Security-oriented resources on industrial network protocols.
- [Awesome MQTT](https://github.com/awesome-mqtt/awesome-mqtt) - MQTT brokers, clients, tools and other resources.
- [Awesome Robot Descriptions](https://github.com/robot-descriptions/awesome-robot-descriptions) - URDF and MJCF descriptions of robot arms, grippers, mobile robots and humanoids, with their licences.
- [Awesome Robot Safety](https://github.com/darg-labs/awesome-robot-safety) - Safe reinforcement learning, safety filters, runtime monitoring, verification and openly readable safety guidance for robots and embodied agents (maintained by the list authors).
- [Awesome Time Series](https://github.com/lmmentel/awesome-time-series) - Libraries and resources for working with time-series and sequence data.
- [Awesome Warehouse Simulation](https://github.com/darg-labs/awesome-warehouse-simulation) - Open simulators, reinforcement-learning environments, path-finding solvers and benchmarks for warehouses and intralogistics (maintained by the list authors).
- [Rotating Machine Fault Datasets](https://github.com/hustcxl/Rotating-machine-fault-data-set) - Collection of open bearing, gearbox and other rotating-machinery fault datasets.

## Disclosure

Darg Labs maintains this list and the six other lists in its physical-AI corpus, linked at the top. Entries marked "(maintained by the list authors)" are Darg Labs work: [worldir](https://github.com/darg-labs/worldir), under Robot description, CAD and asset interchange, [WareMax](https://github.com/darg-labs/waremax), under Logistics and intralogistics, [graith](https://github.com/darg-labs/graith), under Robot skills, behaviours and agents, [ettle](https://github.com/darg-labs/ettle), under Requirements and traceability, [haud](https://github.com/darg-labs/haud), under Hazard analysis and functional safety, and the sibling lists Awesome Robot Safety and Awesome Warehouse Simulation, under Related lists. They are held to the same inclusion criteria as every other entry and are not given priority in ordering.

## Contributing

Contributions are welcome. Please read the [contribution guidelines](CONTRIBUTING.md) first. To suggest an entry without a pull request, use the [New entry form](https://github.com/darg-labs/awesome-industrial-ai/issues/new?template=new-entry.yml). Review and curation tasks that need no code are labelled [good first issue](https://github.com/darg-labs/awesome-industrial-ai/issues?q=is%3Aopen+label%3A%22good+first+issue%22) and are on the [Darg Labs roadmap](https://github.com/orgs/darg-labs/projects/1). Questions and ideas are welcome in [Darg Labs Discussions](https://github.com/orgs/darg-labs/discussions), where the [track threads](https://github.com/orgs/darg-labs/discussions/9) group contributor paths by topic.

## License

[![CC0](https://mirrors.creativecommons.org/presskit/buttons/88x31/svg/cc-zero.svg)](https://creativecommons.org/publicdomain/zero/1.0/)

To the extent possible under law, the contributors have waived all copyright and related rights to this list under [CC0-1.0](https://creativecommons.org/publicdomain/zero/1.0/). Linked projects keep their own licences.

---

<sub>A Darg Labs list · Scotland, UK · <a href="https://github.com/darg-labs">github.com/darg-labs</a> · part of the Darg Labs physical-AI corpus</sub>
