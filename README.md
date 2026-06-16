# Real-Time Video Anomaly Detection System

## Overview
This project implements a real-time intelligent video analytics system
designed to detect abnormal human and crowd behaviors in continuous video streams.

Unlike traditional object detection systems, this pipeline focuses on
temporal behavior understanding such as loitering, sudden motion changes,
object abandonment, and crowd anomalies.

## Key Features
- Real-time video processing
- Temporal behavior modeling
- Modular and extensible pipeline
- Lightweight models optimized for limited compute

## System Architecture
![System Architecture](architecture/system_diagram.png)

## Abnormal Behaviors (Phase 1)
- Loitering detection
- Sudden running detection
- Crowd density anomalies

## Current Status
- [x] Project structure initialized
- [ ] Video ingestion pipeline
- [ ] Object detection integration
- [ ] Temporal behavior modeling

## Tech Stack
- Python
- PyTorch
- OpenCV
- YOLOv8

## Future Work
- Multi-camera support
- Online learning
- Edge-device optimization