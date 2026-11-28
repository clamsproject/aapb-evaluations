# OCR prompt placement on the hichy Hawaii batches

Verbatim OCR reports for two captioners under three forms of one OCR prompt (rules in `systemPrompt`, including "If NO graphic text overlays are present in the image, output ONLY the single word: NONE", and a short instruction in `prompt`). The full prompt of each run is in the configuration section of its report.

- A: the prompt as is; the reports are in [`../hichy-eval-hi-261127`](../hichy-eval-hi-261127)
- B (`promptB`): the same text, all in `prompt`, with an empty `systemPrompt` (no system message)
- C (`promptC`): A without the `NONE` rule

| captioner | prompt | CER cased | CER uncased | `NONE` outputs (of 2,512) |
|---|---|---|---|---|
| gemma4-timeframe-captioner v0.1 (Gemma 4 E4B) | A | 0.376 | 0.103 | 293 |
| | B | 0.341 | 0.054 | 76 |
| | C | 0.331 | 0.042 | 0 (82 empty) |
| qwen35-timeframe-captioner v1.0 (Qwen3.5-2B) | A | 0.281 | 0.039 | 51 |
| | B | 0.295 | 0.046 | 54 |
| | C | 0.307 | 0.044 | 0 |

All runs use the same 158 videos (SWT v7.4 input MMIFs) and 1,825 gold frames, with deterministic decoding.
