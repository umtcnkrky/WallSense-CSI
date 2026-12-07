# Architecture

## Current software-only architecture

1. **Simulator** generates synthetic subcarrier amplitude matrices.
2. **Processor** smooths the matrix and calculates temporal variation features.
3. **Detector** compares an aggregate variation metric with a configurable threshold.
4. **Dashboard** visualizes signals, metrics and CSV exports.

## Future hardware adapter

A future adapter may ingest CSI from a supported Wi-Fi chipset or development board. It must document:
- chipset and firmware version;
- CSI binary/text format;
- subcarrier indexing and null/guard carrier handling;
- antenna and spatial-stream mapping;
- timestamp source and sampling irregularity;
- scaling, quantization and I/Q representation.

Do not connect raw device data directly to the simplified CSV reader without a decoder.
