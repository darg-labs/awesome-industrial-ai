<p align="center"><img src="assets/banner.svg" alt="awesome-industrial-ai: Open AI tools for factories, process plants and machines. Parts ride a conveyor past an inspection camera, a defective part is diverted, and a vibration trace shows a spike." width="100%"></p>

# Awesome Industrial AI

**A curated list of open tools, models, datasets, benchmarks and papers for applying AI on factory floors, in process plants and to industrial equipment.**

[![Links](https://github.com/darg-labs/awesome-industrial-ai/actions/workflows/links.yml/badge.svg)](https://github.com/darg-labs/awesome-industrial-ai/actions/workflows/links.yml)

[Contents](#contents) · [Disclosure](#disclosure) · [Contributing](#contributing) · [Suggest an entry](https://github.com/darg-labs/awesome-industrial-ai/issues/new?template=new-entry.yml) · [Discussions](https://github.com/orgs/darg-labs/discussions) · [Data (CSV)](data/corpus.csv)

**Part of the Darg Labs physical-AI corpus.** The other six lists: [Robot foundation models](https://github.com/darg-labs/awesome-robot-foundation-models) · [Robot learning environments](https://github.com/darg-labs/awesome-robot-learning-environments) · [Robot safety](https://github.com/darg-labs/awesome-robot-safety) · [Spatial agent simulation](https://github.com/darg-labs/awesome-spatial-agent-simulation) · [Edge robot perception](https://github.com/darg-labs/awesome-edge-robot-perception) · [Warehouse simulation](https://github.com/darg-labs/awesome-warehouse-simulation).

Industrial AI covers a wide range of problems that share a few traits: data arrives from sensors, cameras and controllers rather than from users, labelled failures are rare, and mistakes cost scrap, downtime or safety. **Visual inspection** models learn what a good part looks like and flag anything that differs. **Predictive maintenance** and prognostics turn vibration, current and process signals into fault diagnoses and remaining-useful-life estimates, and **time-series foundation models** now offer zero-shot forecasting for plant signals. **Process control** couples models with optimisers and reinforcement learning, which needs simulators and benchmark environments to be tested safely. None of this works without **industrial connectivity** (OPC UA, MQTT and Sparkplug, PLC protocols), **digital twins and plant simulation**, and **scheduling** solvers for the shop floor. This list collects open projects in each of these areas, plus datasets, benchmarks, early open work on language models and agents for industrial operations, and the papers behind them.

Entries are ordered alphabetically within each section. Licences are noted where they restrict commercial use or are not OSI-approved, and many industrial datasets are non-commercial or need registration, which is stated in the entry. Entries marked "(maintained by the list authors)" are disclosed in [Disclosure](#disclosure).

**Legend.** Notes in brackets at the end of an entry:

| Note | Meaning |
|---|---|
| *(maintained by the list authors)* | A Darg Labs project or list; see [Disclosure](#disclosure). |
| *non-commercial* | The code, weights or data may not be used commercially. Check the terms before use. |
| *no licence file* | The repository has no licence file, so reuse rights are unclear; ask the authors. |
| *GPL, LGPL, MPL, EPL* | Copyleft licences: changes, or in the GPL's case derived works, must be shared under the same licence. |
| *registration, gated* | The download needs an account or acceptance of terms. |

## Contents

- [Visual inspection and anomaly detection](#visual-inspection-and-anomaly-detection)
- [Inspection datasets](#inspection-datasets)
- [Predictive maintenance and time-series anomaly detection](#predictive-maintenance-and-time-series-anomaly-detection)
- [Condition-monitoring and prognostics datasets](#condition-monitoring-and-prognostics-datasets)
- [Time-series foundation models and forecasting](#time-series-foundation-models-and-forecasting)
- [Process control and optimisation](#process-control-and-optimisation)
- [Industrial connectivity and data plumbing](#industrial-connectivity-and-data-plumbing)
- [ROS-Industrial and robot integration](#ros-industrial-and-robot-integration)
- [Digital twins and plant simulation](#digital-twins-and-plant-simulation)
- [Manufacturing scheduling and planning](#manufacturing-scheduling-and-planning)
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

- [KolektorSDD2](https://www.vicos.si/resources/kolektorsdd2/) - Surface-defect dataset of more than 3,000 images of production items with pixel-level defect annotations (CC BY-NC-SA 4.0, non-commercial).
- [MPDD](https://github.com/stepanje/MPDD) - Metal Parts Defect Detection dataset of six kinds of metal parts photographed under varying conditions, with pixel-level annotations (CC BY-NC-SA 4.0, non-commercial).
- [MVTec 3D-AD](https://www.mvtec.com/company/research/datasets/mvtec-3d-ad) - High-resolution 3D scans with RGB images of ten object categories for unsupervised 3D anomaly detection (CC BY-NC-SA 4.0, non-commercial).
- [MVTec AD](https://www.mvtec.com/company/research/datasets/mvtec-ad) - Benchmark of more than 5,000 high-resolution images of 15 object and texture categories with pixel-precise defect annotations (CC BY-NC-SA 4.0, non-commercial).
- [MVTec AD 2](https://www.mvtec.com/company/research/datasets/mvtec-ad-2) - Follow-up to MVTec AD with harder scenarios such as transparent and reflective objects and changing lighting (CC BY-NC-SA 4.0, non-commercial).
- [MVTec LOCO AD](https://www.mvtec.com/company/research/datasets/mvtec-loco) - Dataset for detecting logical anomalies, such as missing or misplaced components, alongside structural defects (CC BY-NC-SA 4.0, non-commercial).
- [Real-IAD](https://realiad4ad.github.io/Real-IAD/) - Multi-view dataset of 30 object categories, each sample photographed from five viewpoints, for industrial anomaly detection (CC BY-NC-SA 4.0, non-commercial; download is gated behind accepting terms on Hugging Face).
- [Severstal: Steel Defect Detection](https://www.kaggle.com/c/severstal-steel-defect-detection) - Competition dataset of steel-sheet images with segmentation masks for four defect classes (Kaggle account and competition rules apply).
- [VisA](https://github.com/amazon-science/spot-diff) - Visual Anomaly dataset of 10,821 images across 12 object subsets, 1,200 of them anomalous, with pixel-level masks (CC BY 4.0).

## Predictive maintenance and time-series anomaly detection

*Libraries for fault diagnosis, remaining-useful-life estimation and anomaly detection on sensor signals.*

- [DeepOD](https://github.com/xuhongzuo/DeepOD) - PyTorch library of deep-learning outlier detection models for tabular and time-series data.
- [ProgPy](https://github.com/nasa/progpy) - NASA framework for prognostics with physics-based and data-driven degradation models, state estimation and remaining-useful-life prediction (NASA Open Source Agreement).
- [PyOD](https://github.com/yzhao062/pyod) - Python library of outlier and anomaly detection algorithms behind a common scikit-learn style interface.
- [RUL Datasets](https://github.com/tilman151/rul-datasets) - PyTorch Lightning data modules for remaining-useful-life benchmarks, including C-MAPSS, N-C-MAPSS, FEMTO and XJTU-SY (no licence file).
- [sktime](https://github.com/sktime/sktime) - Unified Python interface for time-series forecasting, classification, regression, clustering and anomaly detection.
- [STUMPY](https://github.com/stumpy-dev/stumpy) - Library for computing matrix profiles to find motifs, discords and anomalies in time series.
- [tsfresh](https://github.com/blue-yonder/tsfresh) - Automatic extraction and statistical selection of time-series features, often applied to sensor data for condition monitoring.

## Condition-monitoring and prognostics datasets

*Fault and run-to-failure datasets from bearings, engines and other equipment.*

- [AI4I 2020 Predictive Maintenance Dataset](https://archive.ics.uci.edu/dataset/601/ai4i+2020+predictive+maintenance+dataset) - Synthetic dataset of 10,000 milling-machine records with process readings and five failure modes (CC BY 4.0).
- [C-MAPSS](https://data.nasa.gov/dataset/cmapss-jet-engine-simulated-data) - NASA simulated run-to-failure data for turbofan engines, a standard benchmark for remaining-useful-life estimation (licence not specified).
- [Condition Monitoring of Hydraulic Systems](https://archive.ics.uci.edu/dataset/447/condition+monitoring+of+hydraulic+systems) - Sensor readings from a hydraulic test rig labelled with the condition of its cooler, valve, pump and accumulator (CC BY 4.0).
- [CWRU Bearing Data Center](https://engineering.case.edu/bearingdatacenter) - Vibration recordings from ball bearings with seeded faults of several sizes and locations under different motor loads.
- [DCASE 2024 Task 2](https://dcase.community/challenge2024/task-first-shot-unsupervised-anomalous-sound-detection-for-machine-condition-monitoring) - Challenge on first-shot unsupervised anomalous sound detection for machine condition monitoring, with links to its development and evaluation data.
- [MetroPT-3](https://archive.ics.uci.edu/dataset/791/metropt+3+dataset) - Analogue and digital sensor readings from the air production unit of a metro train compressor, with documented failures (CC BY 4.0).
- [MIMII](https://zenodo.org/records/3384388) - Sound recordings of normal and anomalous operation of industrial valves, pumps, fans and slide rails (CC BY-SA 4.0).
- [Paderborn Bearing Data Center](https://mb.uni-paderborn.de/en/kat/research/bearing-datacenter) - Motor-current and vibration measurements of bearings with artificial and accelerated-lifetime damage (CC BY-NC 4.0, non-commercial).
- [PHM Society Data Repository](https://data.phmsociety.org/) - Datasets from the PHM Society's annual data challenges on fault diagnosis and prognostics; terms vary by dataset.
- [SECOM](https://archive.ics.uci.edu/dataset/179/secom) - Semiconductor manufacturing process data with 591 sensor features and pass or fail yield labels (CC BY 4.0).
- [SKAB](https://github.com/waico/SKAB) - Skoltech Anomaly Benchmark of labelled multivariate sensor data from a water-circulation test rig, with evaluation code (GPL-3.0).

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
- [FUXA](https://github.com/frangoteam/FUXA) - Web-based SCADA and HMI software with drivers for Modbus, OPC UA, Siemens S7, MQTT and other protocols.
- [libplctag](https://github.com/libplctag/libplctag) - C library for reading and writing tags on Allen-Bradley and Modbus PLCs over Ethernet, with bindings for other languages (MPL-2.0).
- [MTConnect C++ Agent](https://github.com/mtconnect/cppagent) - Reference agent for MTConnect, the standard for collecting data from machine tools and other manufacturing equipment.
- [Neuron](https://github.com/emqx/neuron) - Industrial IoT connectivity server that collects data over industrial protocols and publishes it over MQTT (LGPL-3.0).
- [node-opcua](https://github.com/node-opcua/node-opcua) - OPC UA client and server stack for Node.js, written in TypeScript.
- [Node-RED](https://github.com/node-red/node-red) - Flow-based low-code tool for event-driven applications, often used with community nodes for OPC UA, Modbus and MQTT.
- [OPC UA .NET Standard](https://github.com/OPCFoundation/UA-.NETStandard) - OPC Foundation reference implementation of the OPC UA stack for .NET, with client and server samples.
- [open62541](https://github.com/open62541/open62541) - Portable C implementation of OPC UA (IEC 62541) clients and servers (MPL-2.0).
- [OpenPLC Runtime](https://github.com/Autonomy-Logic/openplc-runtime) - Open PLC runtime, version 4, that executes IEC 61131-3 programs built with the OpenPLC Editor (GPL-3.0).
- [PyModbus](https://github.com/pymodbus-dev/pymodbus) - Modbus client, server and simulator implemented in Python.
- [python-snap7](https://github.com/gijzelaerr/python-snap7) - Python library for communicating with Siemens S7 PLCs.
- [United Manufacturing Hub](https://github.com/united-manufacturing-hub/united-manufacturing-hub) - Edge and Kubernetes deployments for ingesting, contextualising and storing factory data in a unified namespace.

## ROS-Industrial and robot integration

*ROS 2 drivers and control frameworks for industrial robots.*

- [ros2_canopen](https://github.com/ros-industrial/ros2_canopen) - ROS-Industrial CANopen driver framework for ROS 2, including CiA 402 motor drives and ros2_control integration.
- [ros2_control](https://github.com/ros-controls/ros2_control) - Hardware abstraction and controller management framework for ROS 2.
- [Universal Robots ROS 2 Driver](https://github.com/UniversalRobots/Universal_Robots_ROS2_Driver) - ROS 2 driver for Universal Robots CB3 and e-Series arms.

## Digital twins and plant simulation

*Modelling, co-simulation and asset-description tools for virtual copies of plants and equipment.*

- [DWSIM](https://github.com/DanWBR/dwsim11) - Chemical process simulator for modelling, simulating and optimising steady-state and dynamic process flowsheets (GPL-3.0).
- [Eclipse AASX Package Explorer](https://github.com/eclipse-aaspe/package-explorer) - Viewer and editor for Asset Administration Shell packages (AASX), the Industry 4.0 digital-twin format.
- [Eclipse BaSyx Java Server SDK](https://github.com/eclipse-basyx/basyx-java-server-sdk) - Repository and registry servers for Asset Administration Shell digital twins.
- [Eclipse BaSyx Python SDK](https://github.com/eclipse-basyx/basyx-python-sdk) - Python implementation of the Asset Administration Shell metamodel, with serialisation and server components.
- [Eclipse Ditto](https://github.com/eclipse-ditto/ditto) - Framework for managing digital twins of devices as JSON documents, with APIs, search and connectivity to MQTT, AMQP, Kafka and HTTP.
- [FMI Standard](https://github.com/modelica/fmi-standard) - Specification of the Functional Mock-up Interface for exchanging and co-simulating dynamic models between tools.
- [FMPy](https://github.com/CATIA-Systems/FMPy) - Python library for validating and simulating Functional Mock-up Units (BSD-2-Clause).
- [Modelica Standard Library](https://github.com/modelica/ModelicaStandardLibrary) - Library of Modelica models for mechanical, electrical, magnetic, thermal, fluid and control components.
- [OpenModelica](https://github.com/OpenModelica/OpenModelica) - Modelica-based environment for modelling, simulating and optimising physical systems (OSMC Public Licence, with a GPL-3.0 option).
- [PyFMI](https://github.com/modelon-community/PyFMI) - Python package for loading and simulating Functional Mock-up Units for model exchange and co-simulation (LGPL-3.0).
- [salabim](https://github.com/salabim/salabim) - Python discrete-event simulation package with processes, queues, resources, statistics and animation.
- [SimPy](https://gitlab.com/team-simpy/simpy) - Process-based discrete-event simulation framework for Python, commonly used for production-line and factory models.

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
- [Anomalib: A Deep Learning Library for Anomaly Detection](https://arxiv.org/abs/2202.08341) - Paper describing the design of the Anomalib library and its benchmarks of visual anomaly detection models.
- [AssetOpsBench: Benchmarking AI Agents for Task Automation in Industrial Asset Operations and Maintenance](https://arxiv.org/abs/2506.03828) - Paper introducing a benchmark of multi-agent tasks over sensor data, failure knowledge and work orders for industrial assets.
- [Chronos: Learning the Language of Time Series](https://arxiv.org/abs/2403.07815) - Paper that tokenises time-series values and trains language-model architectures for zero-shot forecasting.
- [EfficientAD: Accurate Visual Anomaly Detection at Millisecond-Level Latencies](https://arxiv.org/abs/2303.14535) - Paper on a lightweight student-teacher method for fast visual anomaly detection.
- [Learning to Dispatch for Job Shop Scheduling via Deep Reinforcement Learning](https://arxiv.org/abs/2010.12367) - Paper that learns size-agnostic dispatching rules for job-shop scheduling with graph neural networks.
- [LLM4PLC: Harnessing Large Language Models for Verifiable Programming of PLCs in Industrial Control Systems](https://arxiv.org/abs/2401.05443) - Paper on generating PLC code with language models in a loop with syntax checkers, model checkers and user feedback.
- [MOMENT: A Family of Open Time-series Foundation Models](https://arxiv.org/abs/2402.03885) - Paper describing open pretrained models for several time-series tasks and the Time Series Pile corpus.
- [PaDiM: a Patch Distribution Modeling Framework for Anomaly Detection and Localization](https://arxiv.org/abs/2011.08785) - Paper modelling the distribution of pretrained patch embeddings to detect and localise anomalies.
- [PC-Gym: Benchmark Environments For Process Control Problems](https://arxiv.org/abs/2410.22093) - Paper presenting reinforcement-learning environments and baselines for chemical process control.
- [Real-IAD: A Real-World Multi-View Dataset for Benchmarking Versatile Industrial Anomaly Detection](https://arxiv.org/abs/2403.12580) - Paper introducing the Real-IAD multi-view dataset and its evaluation protocols.
- [SPot-the-Difference Self-Supervised Pre-training for Anomaly Detection and Segmentation](https://arxiv.org/abs/2207.14315) - Paper introducing the VisA dataset and a self-supervised pre-training method for anomaly detection.
- [Towards Total Recall in Industrial Anomaly Detection](https://arxiv.org/abs/2106.08265) - Paper introducing PatchCore, a memory-bank method for cold-start industrial anomaly detection.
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
- [Awesome Time Series](https://github.com/lmmentel/awesome-time-series) - Libraries and resources for working with time-series and sequence data.
- [Awesome Warehouse Simulation](https://github.com/darg-labs/awesome-warehouse-simulation) - Open simulators, reinforcement-learning environments, path-finding solvers and benchmarks for warehouses and intralogistics (maintained by the list authors).
- [Rotating Machine Fault Datasets](https://github.com/hustcxl/Rotating-machine-fault-data-set) - Collection of open bearing, gearbox and other rotating-machinery fault datasets.

## Disclosure

Darg Labs maintains this list and the six other lists in its physical-AI corpus, linked at the top. The only entry marked "(maintained by the list authors)" is the sibling list Awesome Warehouse Simulation, under Related lists. No Darg Labs software project meets this list's inclusion criteria at present, so none is listed. Entries by the list authors are held to the same inclusion criteria as every other entry and are not given priority in ordering.

## Contributing

Contributions are welcome. Please read the [contribution guidelines](CONTRIBUTING.md) first. To suggest an entry without a pull request, use the [New entry form](https://github.com/darg-labs/awesome-industrial-ai/issues/new?template=new-entry.yml). Review and curation tasks that need no code are labelled [good first issue](https://github.com/darg-labs/awesome-industrial-ai/issues?q=is%3Aopen+label%3A%22good+first+issue%22) and are on the [Darg Labs roadmap](https://github.com/orgs/darg-labs/projects/1). Questions and ideas are welcome in [Darg Labs Discussions](https://github.com/orgs/darg-labs/discussions), where the [track threads](https://github.com/orgs/darg-labs/discussions/9) group contributor paths by topic.

## License

To the extent possible under law, the contributors have waived all copyright and related rights to this list under [CC0-1.0](https://creativecommons.org/publicdomain/zero/1.0/). Linked projects keep their own licences.

---

<sub>A Darg Labs list · Scotland, UK · <a href="https://github.com/darg-labs">github.com/darg-labs</a> · part of the Darg Labs physical-AI corpus</sub>
