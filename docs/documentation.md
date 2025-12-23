# Multi-Agent Content Generation System

## Problem Statement
Design a modular agentic system that converts structured product data into
machine-readable content pages using autonomous agents.

## Solution Overview
This project implements a step-based pipeline orchestrated by a central
orchestrator that coordinates independent worker agents. Each agent has a
single responsibility and communicates via structured JSON outputs.

## System Design (Most Important)
### Orchestration Model
The system follows an orchestrator → worker nodes architecture implemented
as a deterministic step pipeline.

### Agents
- ProductParserAgent: Normalizes raw input data
- QuestionGeneratorAgent: Generates categorized user questions
- ContentBlocksAgent: Creates reusable content logic blocks
- FAQPageAgent: Assembles FAQ page from blocks and questions
- ProductPageAgent: Assembles product description page
- ComparisonPageAgent: Generates product comparison page

### Data Flow
Raw Product Data → Parsed Product → Content Blocks & Questions → Page Agents → JSON Output

## Scope & Assumptions
- No external data sources are used
- Product B in comparison is fictional
- Output is deterministic and machine-readable

## Extensibility
The system is designed so individual agents can be replaced by LLM-backed
implementations without modifying orchestration logic.
