# Multimodal Evidence Review System

## Overview

This project implements an automated multimodal damage claim verification system for three object categories:

* Car
* Laptop
* Package

The system analyzes claim conversation text, uploaded images, user historical behavior, and evidence requirements to determine whether submitted damage claims are valid.

Final decision classes:

* supported
* contradicted
* not_enough_information

---

## System Architecture

The pipeline is divided into five modules.

```text
Claim Text
     ↓
Claim Parser
     ↓
Image Analyzer
     ↓
Risk Analyzer
     ↓
Evidence Validator
     ↓
Decision Engine
     ↓
Final Output CSV
```

---

## Modules

### 1. claim_parser.py

Extracts structured claim information from user conversation.

Responsibilities:

* Issue type extraction
* Object part extraction
* Final customer statement prioritization
* Multi-language keyword matching

Supported issue types:

* dent
* scratch
* crack
* broken_part
* missing_part
* torn_packaging
* crushed_packaging
* water_damage
* stain

---

### 2. image_analyzer.py

Processes uploaded evidence images using OpenCV heuristics.

Checks:

* Blur detection using Laplacian variance
* Brightness validation
* Edge density based damage visibility estimation

Outputs:

* valid_image
* severity
* damage_visible
* image risk flags

---

### 3. risk_analyzer.py

Uses historical claim behavior for fraud risk estimation.

Signals:

* excessive historical claims
* abnormal recent claim frequency
* suspicious prior rejection patterns

Possible flags:

* user_history_risk
* manual_review_required

---

### 4. evidence_validator.py

Checks whether uploaded image evidence satisfies minimum claim requirements.

Validates:

* image quality
* object visibility
* damage visibility
* evidence sufficiency

---

### 5. decision_engine.py

Combines all signals to generate final decision.

Possible outputs:

* supported
* contradicted
* not_enough_information

Decision logic:

* Visible damage + sufficient evidence → supported
* Valid image + no visible damage → contradicted
* Invalid/unclear evidence → not_enough_information

---

## Security Features

Prompt injection defense implemented.

Detects adversarial instructions such as:

* approve immediately
* ignore previous instructions
* skip manual review
* mark claim supported

Such claims trigger:

* text_instruction_present
* manual_review_required

---

## Evaluation

Evaluation performed using:

dataset/sample_claims.csv

Results:

* Issue Type Accuracy → 45%
* Object Part Accuracy → 65%
* Claim Status Accuracy → 40%
* Valid Image Accuracy → 90%
* Severity Accuracy → 40%

Overall exact match:

* 35%

---

## How To Run

Run full prediction pipeline.

```bash
cd code
py main.py
```

Run evaluation.

```bash
cd code/evaluation
py main.py
```

---

## Technologies Used

* Python
* Pandas
* OpenCV
* NumPy

---

## Limitations

Current limitations:

* Heuristic image analysis instead of deep learning detection
* Rule-based NLP extraction
* Limited multilingual support

---

## Future Improvements

Possible upgrades:

* Vision Transformer based damage classification
* LLM based semantic claim extraction
* Image tampering detection models
* Confidence scoring framework
