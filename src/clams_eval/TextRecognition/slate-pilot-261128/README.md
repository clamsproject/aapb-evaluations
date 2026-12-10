# Slate OCR and KIE pilot

A pilot on the 20 videos of the slate gold set (`understanding-slates`) that are available on our servers, chosen with `--guids`. The pipeline is SWT v10.0, then gemma4-timeframe-captioner v0.1 (OCR), then gemma4-text-kie v0.1 (KIE); the configuration of each app is in the reports.

With the default prediction span (`--pred-span point`), no gold frame matched a prediction, because the slate gold time points do not fall on the SWT representative frames that the captioner reads. These reports use `--pred-span timeframe`, added in 25584bcde0b3b4e1adbe04c8249133cbce136f33, which matches a gold frame to a prediction when the gold time point falls in the TimeFrame that the prediction was read from.

| report | mode | matched videos | result |
|---|---|---|---|
| gemma4-timeframe-captioner | verbatim | 18 of 20 | CER 0.150 cased, 0.149 uncased |
| + gemma4-text-kie | keyed | 18 of 20 | piCER `*` 0.336, `*mapped` 0.319 (cased) |
