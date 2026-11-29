# Graph Report - stream  (2026-11-29)

## Corpus Check
- Corpus is ~27,021 words - fits in a single context window. You may not need a graph.

## Summary
- 435 nodes · 662 edges · 45 communities (38 shown, 7 thin omitted)
- Extraction: 92% EXTRACTED · 7% INFERRED · 0% AMBIGUOUS · INFERRED: 47 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Docs and Project Overview
- Renderer Plot Contracts
- ECG Heart Rate Features
- Heart Rate Forecast View
- Autoregressive Forecast
- Simulator Event Loop
- Logging Setup
- Class Diagram Overview
- Matplotlib Line Renderer
- Beat Gated Predictor
- Predictor Interface
- Feature Deriver Interface
- ECG Predictor Demo
- Sensor Threshold Config
- Plotting Setup
- ECG R-Peak Demo
- Heart Rate Anomaly Detector
- Local Maxima Deriver
- Smoothed Signal Deriver
- Change Point Interface
- Simple Change Detector
- Sinus Peak Demo
- Sensor Data Source
- ECG Data Source
- Sinus Data Source
- Peak Pass Through
- Residual Threshold Detector
- Detector and Feature Modules
- Absolute Threshold Detector
- Simple Feature Deriver
- LoggingSetup Class
- Plot Animation Loop
- PlottingSetup Init
- Docs Rebuild Script
- ECG Source Class Node
- Sinus Source Class Node

## God Nodes (most connected - your core abstractions)
1. `StreamingSimulator` - 26 edges
2. `StreamingChangePointDetector` - 22 edges
3. `HRFeatureDeriver` - 20 edges
4. `PlottingSetup` - 19 edges
5. `StreamingFeatureDeriver` - 18 edges
6. `StreamingRenderer` - 15 edges
7. `StreamingARPredictor` - 15 edges
8. `StreamingPredictor` - 13 edges
9. `MatplotlibLineRenderer` - 12 edges
10. `VerticalLineRenderer` - 12 edges

## Surprising Connections (you probably didn't know these)
- `Sensor CSV File` --semantically_similar_to--> `ECG Data Source`  [INFERRED] [semantically similar]
  config.yaml → README.md
- `Absolute Threshold Detector` --semantically_similar_to--> `HRAnomalyDetector`  [INFERRED] [semantically similar]
  config.yaml → docs/source/getting_started.rst
- `wfdb` --conceptually_related_to--> `StreamSim`  [AMBIGUOUS]
  streamsim/requirements.txt → README.md
- `streamsim.src.core.simulator` --references--> `StreamingSimulator`  [INFERRED]
  docs/source/modules/src.core.simulator.rst → README.md
- `streamsim.src.features.heart_rate` --references--> `HeartrateDeriver`  [INFERRED]
  docs/source/modules/src.features.heart_rate.rst → README.md

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **StreamSim Processing Pipeline** — readme_data_source, readme_streamingfeaturederiver, readme_streamingchangepointdetector, readme_simulator_queue, readme_streamingrenderer, readme_streamingsimulator [EXTRACTED 1.00]
- **ECG R-Peak Detection Demo** — readme_ecg_demo, readme_ecgdatasource, readme_rpeak_detection, readme_heartratederiver, docs_source_getting_started_hranomalydetector, readme_vlinerenderer [INFERRED 0.85]
- **Pluggable Simulator Components** — readme_streamingsimulator, readme_streamingfeaturederiver, readme_streamingchangepointdetector, readme_streamingrenderer [EXTRACTED 1.00]

## Communities (45 total, 7 thin omitted)

### Community 0 - "Docs and Project Overview"
Cohesion: 0.06
Nodes (56): Log Directory, Dynamic Y Limits, Getting Started Guide, HRAnomalyDetector, StreamSim Documentation Index, Modules API Reference, streamsim.src.core.config, streamsim.src.core.interfaces (+48 more)

### Community 1 - "Renderer Plot Contracts"
Cohesion: 0.06
Nodes (28): DataFrame, Any, ndarray, Abstract base class for real-time visualization of streaming data. This class…, Create initial plot elements. Sets up the necessary matplotlib artists (lines,…, Update plot elements with new data. Refreshes the data for the existing artists…, Release resources if needed. Clears references to plot elements and performs…, Return the current forecast, or None during warm-up. (+20 more)

### Community 2 - "ECG Heart Rate Features"
Cohesion: 0.09
Nodes (15): HRFeatureDeriver, Process a new ECG sample through the detection pipeline. Executes the full…, Get the latest heart rate, Get the current heart rate in beats per minute (BPM). The heart rate is…, Get the time difference between the last two detected R-peaks. Useful for…, Get both the peak timestamp and heart rate. Convenience method for retrieving…, Reset all internal state and buffers., Calculate and update the heart rate based on the latest RR interval. Computes… (+7 more)

### Community 3 - "Heart Rate Forecast View"
Cohesion: 0.09
Nodes (16): HeartRateForecastRenderer, Any, ndarray, Heart-Rate Forecast Overlay Renderer Extends VerticalLineRenderer with a…, Create inherited artists on ax, then the HR/forecast artists on a twin axis…, Update inherited signal/anomaly art, then the HR trace and forecast. Note:…, Release inherited artists, then HR/forecast artists and history., ECG + anomaly vlines (inherited) plus a right-axis heart-rate trace with live… (+8 more)

### Community 4 - "Autoregressive Forecast"
Cohesion: 0.14
Nodes (11): ndarray, Feed the latest derived feature into the predictor. Ignores None values…, Produce the current multi-step forecast. Returns: dict with keys: - ``time`` :…, React to a detected change point. Drops the oldest half of the history buffer…, Clear all history and fitted model state., Fit AR(p) by least squares over the current history window. Builds the standard…, Recursive multi-step point forecast along the horizon., Per-step forecast standard deviation. Var[h-step] = sigma^2 * sum_{k=0}^{h-1}… (+3 more)

### Community 5 - "Simulator Event Loop"
Cohesion: 0.16
Nodes (10): Background worker thread: orchestrates the data ingestion and analysis…, Launches the streaming simulation and enters the main event loop. This method…, Handle figure close event., Terminates the streaming simulation and releases resources. This method…, General framework for streaming time-series visualization. Provides multi-…, StreamingSimulator, model_demo(), a_data.csv (raw data) ↓ create_a_data_source() → (raw_sample, timestamp) ↓… (+2 more)

### Community 6 - "Logging Setup"
Cohesion: 0.19
Nodes (9): Logger, get_logger(), Configure root logging for the entire application. Call this ONCE at…, Get a logger that inherits the root configuration. No per-logger setup needed —…, setup_logging(), Absolute Threshold Detector Detects when the raw signal falls outside the…, Robust Heart Rate Anomaly Detector This module provides a streaming change…, Plateau Detector Detects a plateau in the raw signal. Detection Method: The… (+1 more)

### Community 7 - "Class Diagram Overview"
Cohesion: 0.15
Nodes (13): HeartRateAnomalyDetector, HRFeatureDeriver, LocalMaximaDeriver, MatplotlibLineRenderer, PeakPassThrough, PlottingSetup, SimpleDetector, SimpleFeature (+5 more)

### Community 8 - "Matplotlib Line Renderer"
Cohesion: 0.17
Nodes (8): MatplotlibLineRenderer, Any, ndarray, Matplotlib Streaming Renderer with Marker Point Visualization This module…, Update plot elements with new streaming data. Args: times (np.ndarray): Array…, Release resources and clear references. This method can be called when the…, Default matplotlib line chart renderer for streaming data visualization. This…, Create initial plot elements on the provided axes. Sets up the signal line,…

### Community 9 - "Beat Gated Predictor"
Cohesion: 0.17
Nodes (5): BeatGatedARPredictor, PassthroughFeatureDeriver, Number of distinct beats absorbed so far (diagnostic)., Identity deriver: feature = raw sample. Lets the AR model forecast the ECG…, StreamingARPredictor that ingests a feature only when its value changes.…

### Community 10 - "Predictor Interface"
Cohesion: 0.18
Nodes (7): ABC, Abstract base class for forecasting future feature values from a stream. Fed…, Feed the latest derived feature into the predictor., Hook: called when the change point detector fires. Default: no-op., Clear all internal state., StreamingPredictor, Streaming AR-based Feature Predictor Provides online autoregressive (AR)…

### Community 11 - "Feature Deriver Interface"
Cohesion: 0.18
Nodes (6): Abstract base class for real-time feature extraction from streaming data. This…, Add a new sample to the processor. Processes the incoming data point and…, Get the latest derived feature value. Returns the most recently computed…, Reset internal state. Clears all buffers, counters, and accumulated statistics.…, StreamingFeatureDeriver, R-Peak Detection and Heart Rate Calculation for ECG Signals This module…

### Community 12 - "ECG Predictor Demo"
Cohesion: 0.22
Nodes (9): log_forecast(), NoopChangePointDetector, ECG Streaming Predictor Demo Demonstrates the StreamingARPredictor on the…, Never-firing detector stub for RAW mode (the HR anomaly detector must not be…, Log the current HR forecast at selected lead times (in beats). Call…, Run the standard ECG R-peak pipeline with a beat-gated AR forecaster of heart…, Run an AR forecaster directly on the raw ECG waveform. NOTE: draw the forecast…, run_hr_forecast_example() (+1 more)

### Community 13 - "Sensor Threshold Config"
Cohesion: 0.31
Nodes (10): Absolute Threshold Detector, Case 1 pH Calibration Demo, Case 3 Merged pH Calibration, Category Column, Selected Parameter, Sensor Demo, Sensor CSV File, Threshold File (+2 more)

### Community 14 - "Plotting Setup"
Cohesion: 0.22
Nodes (6): PlottingSetup, Configuration of plotting setup for the streaming framework., Encapsulates matplotlib figure and axes configuration for streaming…, Apply initial configuration to the axes instance. Sets the plot title and…, Return a string representation for debugging. Returns: str: Human-readable…, Multi-Threaded Streaming Simulator This module provides a general-purpose…

### Community 15 - "ECG R-Peak Demo"
Cohesion: 0.27
Nodes (8): ECG R-Peak Detection Demonstration Script., Executes the R-Peak Detection demonstration pipeline. This function initializes…, run_rpeak_example(), create_ecg_data_source(), create_ecg_with_temporary_anomaly(), ECG Data Processing Module This module provides utilities for loading,…, Create an ECG data source with a temporary heart rate acceleration. Generates a…, Create an ECG data source with fallback to mock data. Attempts to load real ECG…

### Community 16 - "Heart Rate Anomaly Detector"
Cohesion: 0.22
Nodes (5): HeartRateAnomalyDetector, Check if a change point was recently detected., Reset internal state., Detects heart rate deviations against a FIXED baseline established during…, Update detector with new heart rate value. Args: feature_value (float): Current…

### Community 17 - "Local Maxima Deriver"
Cohesion: 0.22
Nodes (5): LocalMaximaDeriver, Returns the peak timestamp if a peak was detected, None otherwise., General-purpose peak detector for any signal (Sinus, Sine, Triangle, etc.).…, Args: window_size: Number of samples to look back/forward. Minimum 3 (left,…, Add a new sample and evaluate for peak detection. Stores the sample with its…

### Community 18 - "Smoothed Signal Deriver"
Cohesion: 0.22
Nodes (4): Args: window_size: Number of samples to include in the moving average. Higher…, Returns the smoothed value (the 'model')., Helper to get the very last raw sample if needed elsewhere., SmoothedSignalDeriver

### Community 19 - "Change Point Interface"
Cohesion: 0.25
Nodes (5): Abstract base class for detecting distribution shifts (change points) in…, Update detector with new feature value and optional raw sample. Args:…, Check if drift/change was detected. Returns the current status of the detector.…, StreamingChangePointDetector, Residual Threshold Detector Detects when the difference between the raw signal…

### Community 20 - "Simple Change Detector"
Cohesion: 0.25
Nodes (5): Simple Statistical Change Point Detector This module provides a lightweight…, Very simple change point detector that flags points deviating from recent mean…, Initialize the SimpleDetector with a configurable sensitivity threshold. Args:…, Process a new sample and determine if it represents a change point. Adds the…, SimpleDetector

### Community 21 - "Sinus Peak Demo"
Cohesion: 0.32
Nodes (6): Sinus Wave Peak Detection Demonstration Script., Executes the Sinus Wave Peak Detection demonstration pipeline. This function…, run_sinus_example(), create_sinus_data_source(), Sinuswave Signal Generation Module This module provides a flexible, generator-…, Factory function to create a SinusDataSource. Args: frequency: Frequency of the…

### Community 22 - "Sensor Data Source"
Cohesion: 0.29
Nodes (5): Generator-based wrapper for Sensor data., Initialize the data source. Args: signal (np.ndarray): Array of signal values.…, Create a generator that yields (sample, timestamp) pairs. Iterates through the…, Retrieve the next sample from the iterator. Returns: tuple|None: (sample,…, SensorDataSource

### Community 23 - "ECG Data Source"
Cohesion: 0.29
Nodes (5): ECG_DataSource, Generator-based wrapper for ECG data., Initialize the ECG data source. Args: signal (np.ndarray): Array of ECG signal…, Create a generator that yields (sample, timestamp) pairs. Iterates through the…, Retrieve the next sample from the iterator. Returns: tuple|None: (sample,…

### Community 24 - "Sinus Data Source"
Cohesion: 0.29
Nodes (5): Callable data source for sinus wave signals., Initialize the sinus wave data source. Args: frequency: Frequency of the sinus…, Create the internal iterator that yields (sample, timestamp) pairs., Return the next (sample, timestamp) pair or None if data exhausted., SinusDataSource

### Community 25 - "Peak Pass Through"
Cohesion: 0.29
Nodes (3): PeakPassThrough, Simple pass-through detector for peak detection. Returns True (and sets…, Returns True if feature_value is not None. Crucially, this also updates the…

### Community 27 - "Detector and Feature Modules"
Cohesion: 0.33
Nodes (3): Abstract base classes for the streaming framework., Change point detector that treats any non-None feature value as a change point.…, Local Maxima Peak Detector for Streaming Signals This module provides a…

### Community 30 - "LoggingSetup Class"
Cohesion: 0.40
Nodes (3): LoggingSetup, Encapsulates logging configuration for the streaming application. This class…, Configure the root logger based on the instance attributes.

### Community 31 - "Plot Animation Loop"
Cohesion: 0.40
Nodes (3): Any, Initialize plot elements for animation., Main thread: consumes queued data and renders the updated visualization. This…

## Ambiguous Edges - Review These
- `StreamSim` → `wfdb`  [AMBIGUOUS]
  streamsim/requirements.txt · relation: conceptually_related_to
- `kcbbe/stream` → `goelshobhit/stream`  [AMBIGUOUS]
  README.md · relation: conceptually_related_to
- `Selected Parameter` → `Case 3 Merged pH Calibration`  [AMBIGUOUS]
  config.yaml · relation: references

## Knowledge Gaps
- **31 isolated node(s):** `rebuild_documentation.sh script`, `Shobhitgoel Feenstra`, `MIT License`, `PyQt5`, `streamsim.src.core.config` (+26 more)
  These have ≤1 connection - possible missing edges or undocumented components.
- **7 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **What is the exact relationship between `StreamSim` and `wfdb`?**
  _Edge tagged AMBIGUOUS (relation: conceptually_related_to) - confidence is low._
- **What is the exact relationship between `kcbbe/stream` and `goelshobhit/stream`?**
  _Edge tagged AMBIGUOUS (relation: conceptually_related_to) - confidence is low._
- **What is the exact relationship between `Selected Parameter` and `Case 3 Merged pH Calibration`?**
  _Edge tagged AMBIGUOUS (relation: references) - confidence is low._
- **Why does `StreamingSimulator` connect `Simulator Event Loop` to `Renderer Plot Contracts`, `Matplotlib Line Renderer`, `Predictor Interface`, `Feature Deriver Interface`, `ECG Predictor Demo`, `Plotting Setup`, `ECG R-Peak Demo`, `Change Point Interface`, `Sinus Peak Demo`, `Plot Animation Loop`?**
  _High betweenness centrality (0.119) - this node is a cross-community bridge._
- **Why does `StreamingChangePointDetector` connect `Change Point Interface` to `Renderer Plot Contracts`, `Simulator Event Loop`, `Logging Setup`, `Predictor Interface`, `Feature Deriver Interface`, `ECG Predictor Demo`, `Plotting Setup`, `Heart Rate Anomaly Detector`, `Simple Change Detector`, `Peak Pass Through`, `Residual Threshold Detector`, `Detector and Feature Modules`, `Absolute Threshold Detector`?**
  _High betweenness centrality (0.108) - this node is a cross-community bridge._
- **Why does `HRFeatureDeriver` connect `ECG Heart Rate Features` to `Feature Deriver Interface`, `ECG Predictor Demo`, `ECG R-Peak Demo`?**
  _High betweenness centrality (0.094) - this node is a cross-community bridge._
- **Are the 6 inferred relationships involving `StreamingSimulator` (e.g. with `PlottingSetup` and `StreamingChangePointDetector`) actually correct?**
  _`StreamingSimulator` has 6 INFERRED edges - model-reasoned connections that need verification._