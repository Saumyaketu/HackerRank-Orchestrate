# Operational Analysis

## Model Calls

No external model API used.

Deterministic local pipeline:

- claim parser → keyword based
- image analyzer → OpenCV
- evidence validator → rule based
- risk analyzer → history heuristics

---

## Approximate Processing

Sample Dataset:

- 20 claims
- ~40 images

Test Dataset:

- 44 claims
- ~90 images

---

## Token Usage

No LLM API used.

Input tokens = 0

Output tokens = 0

---

## Estimated Cost

No paid API usage.

Estimated cost:

$0

---

## Runtime

Average:

0.01–0.03 sec per claim

Total runtime:

< 5 sec for full dataset

---

## Rate Limit Strategy

No API dependency.

No rate limits.

No retry mechanism required.

---

## Future Improvements

- VLM based damage verification
- Better object detection
- Better fraud detection
- Confidence scoring system