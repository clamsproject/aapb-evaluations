# Evaluation Report for `TextRecognition` task as of 2026-11-28 16:01:34.910304

## Evaluation method
Evaluating Text Recognition (a.k.a OCR) results, in one of two modes.

`verbatim` mode compares the verbatim transcription of each gold frame
(`text-transcript` in the gold data) with the predicted text, using CER
(Character Error Rate). CER tells "how many edits" it takes to correct
the predicted text into the gold text, divided by the length of the
gold text. Note that

1. For CER, the lower the value, the better the performance.
1. CER can be more than 100%, when the prediction is much longer than
   the gold text.

`keyed` mode (a.k.a keyed information extraction, KIE) compares the
structured reading of each gold frame (the `keyed-information`
dictionary in the gold data) with a predicted JSON dictionary, using
permutation invariant CER (piCER, see
https://github.com/clamsproject/aapb-evaluations/issues/51). For each
key in either dictionary, values are lists of strings (a single string
is a list of one), and gold and predicted items are paired 1:1 so that
the total number of edits is minimal; unpaired gold items count as
deletions and unpaired predicted items as insertions. A key counts as
found when both sides have a non-empty value, which gives key-level
precision and recall. piCER of a key is the total number of edits
divided by the total gold length over all frames where the gold has
that key (micro average); the `*` key pools all keys.

piCER per key also counts a value read correctly but put under the
wrong key (e.g., a series title given as a program title) as wrong.
The `*mapped` row tells the two apart, as the speaker mapping of
diarization error rate does: it pools all keys after renaming the
predicted keys by one one-to-one key mapping over the whole data set,
the one that minimizes the total edits, where only values of the same
frame are compared. The difference between `*` and `*mapped` is the
cost of consistent key confusion. The mapping, and a matrix of how
often the value of a gold key appears under each predicted key, are in
the "Confusion Matrix" section.

Predictions are matched to gold frames by time. A gold frame covers
the interval [at, at+1) when annotated at a time point, or [start, end)
when annotated over an interval. A prediction covers the time point of
the frame it was read from (`--pred-span point`, the default), or the
span of the TimeFrame that frame represents (`--pred-span timeframe`),
for predictions from another frame sampling than the gold, e.g., one
representative frame per TimeFrame. Both intervals are widened by 10 ms
at each end, and gold frames and predictions whose intervals overlap
are paired one to one, the longest overlap first and then the closest
midpoints. A prediction paired with no gold frame is not scored.

For each GUID, the results list the number of gold frames, predicted
frames, and gold frames matched by a prediction, with a status: `ok`,
`no-match` (no prediction matched any gold frame; often a sign that the
predictions come from other frames than the gold, see `--pred-span`),
or `read-error` (the prediction MMIF could not be read). A gold frame without a matching prediction counts as missed: as
an empty prediction (CER 100%) in `verbatim` mode, and with all its gold
keys missed in `keyed` mode. Scores are left empty only for
`read-error` GUIDs. In `verbatim` mode, the average is taken over the
other GUIDs; in `keyed` mode, the `TOTAL` rows pool their counts.

A prediction (or, in `keyed` mode, a predicted value) that is empty or
a common "no text" marker (e.g., `NONE`, `N/A`) is scored as empty,
that is, as 100% error against a non-empty gold text.

Otherwise predictions are scored as written: deviations from the
expected output format, such as markdown code fences around a
transcription or around a JSON dictionary, count as errors.

General information on TR evaluation can be found https://en.wikipedia.org/wiki/Optical_character_recognition#Accuracy
And more details on the edit distance (Levenshtein algorithm) can be found https://en.wikipedia.org/wiki/Levenshtein_distance

## Data and Evaluation Specs
- Batch name: unspecified (given GUIDs: cpb-aacip-00ec5c2cf39, cpb-aacip-00fda4fc6f8, cpb-aacip-010691103f6, cpb-aacip-01fff3fe1a0, cpb-aacip-022cb6c15af, cpb-aacip-02bd7b2c81b, cpb-aacip-0396f4684d1, cpb-aacip-03c9bfb1256, cpb-aacip-03d91c3e144, cpb-aacip-0405373f1b1, cpb-aacip-049869e9db7, cpb-aacip-04deff89839, cpb-aacip-05b0fb65f5e, cpb-aacip-05dad85c2b0, cpb-aacip-0613728bdc3, cpb-aacip-0631f935809, cpb-aacip-06560d804c6, cpb-aacip-06c4069f088, cpb-aacip-071396731f8, cpb-aacip-072659a032c)
- Groundtruth data location: ../../aapb-annotations/projects/understanding-slates/golds
- Evaluation code version: [b99c4ad](https://github.com/clamsproject/aapb-evaluations/blob/b99c4ad/TextRecognition/evaluate.py)
- mode: keyed
- pred-span: timeframe


## Workflow Specs
- Workflow ID: `VideoDocument-1/swt-detection/v10.0/8ea6a9ac157d55506845104c01643bcb/gemma4-timeframe-captioner/v0.1/b5fe061588f0a58a69c12b853f6374a4/gemma4-text-kie/v0.1/d54d41b2c87f4752deca3f6f27539a49`
- MMIFs in workflow: 20
### App: `http://apps.clams.ai/gemma4-text-kie/v0.1`
#### Configuration
```json
{
  "keys": [
    "program-title",
    "episode-title",
    "series-title",
    "title",
    "episode-no",
    "create-date",
    "air-date",
    "date",
    "director",
    "producer",
    "camera"
  ],
  "prompt": [
    "Transcription:"
  ],
  "systemPrompt": "You convert the verbatim transcription of a broadcast slate (a frame with production information, usually shown before a TV program) into structured data. Fill in a key only when the slate shows that information, and leave the other keys empty:\n\n- program-title: the title of a program, only when the slate gives it apart from a series title.\n- episode-title: the title of the episode, when the slate shows one in addition to the series.\n- series-title: the name of the show or series, even when the slate labels it \"Program\" or \"Show\".\n- title: a title that is not clearly a series, program or episode title (for example, a single event or production).\n- episode-no: the episode or program number, copied as written (for example \"703\" or \"T1.01\").\n- create-date: the recording, taping or production date.\n- air-date: the air, play or broadcast date. When the slate shows several (for example an air date and a repeat), use the last one.\n- date: any other date, or a date whose role the slate does not say.\n- director, producer, camera: the person's name, normalized as \"Last, First Middle\". When the slate shows only a last name, give only that name.\n\nNormalize every date as YYYY-MM-DD (for example, \"10/19/86\" becomes \"1986-10-19\"). When the slate shows only the year, or only the year and the month, give only those (YYYY or YYYY-MM). Write titles in title case, not in all capitals (for example, \"STATELINE\" becomes \"Stateline\"). Leave out technical information that has no key here, such as tape numbers, lengths and time codes. Use only information from the transcription. Answer with a JSON object that has exactly these keys, in this order:",
  "promptMode": "turn-taking",
  "maxNewTokens": 512,
  "useReasoning": false,
  "temperature": 0.0,
  "topP": 1.0,
  "topK": 50,
  "maxImagesPerPrompt": 0,
  "imagesPerPromptMode": "max",
  "model": "ggml-org/gemma-4-E4B-it-GGUF:Q8_0@a69f018",
  "pretty": false,
  "runningTime": true,
  "hwFetch": false,
  "tfSamplingMode": "representatives"
}
```
#### Profiling
```json
{
  "avgRunningTimeMS": 6040.3,
  "minRunningTimeMS": 2109.0,
  "maxRunningTimeMS": 62123.0,
  "stdevRunningTimeMS": 13257.72174244127
}
```
### App: `http://apps.clams.ai/gemma4-timeframe-captioner/v0.1`
#### Configuration
```json
{
  "tfLabels": [
    "Slate"
  ],
  "tfLabelIgnore": [],
  "prompt": [
    "Transcribe any graphic text overlays from this television screenshot according to the system rules.\n"
  ],
  "systemPrompt": "You are an expert OCR utility for archived television broadcasts. Your sole role is to transcribe on-screen graphic text overlays.\n\nDEFINITIONS & SCOPE:\n- Target Text: Graphic text overlays added in post-production or master control (e.g., lower-thirds, credits, title cards, infographics, bumpers, location names, subtitles, banners, news tickers).\n- Excluded Text: Physical background text captured by the camera (e.g., text on t-shirts, street signs, background posters, studio props).\n\nSTRICT OUTPUT RULES:\n1. Output ONLY the raw transcribed text. Do NOT add intros, descriptions, markdown formatting wrappers, or commentary.\n2. Preserve exact spelling, punctuation, capitalization.  Use line breaks only for vertically separated text.\n3. If NO graphic text overlays are present in the image, output ONLY the single word: NONE\n",
  "promptMode": "turn-taking",
  "maxNewTokens": 512,
  "useReasoning": false,
  "temperature": 0.0,
  "topP": 1.0,
  "topK": 50,
  "maxImagesPerPrompt": 0,
  "imagesPerPromptMode": "max",
  "model": "ggml-org/gemma-4-E4B-it-GGUF:Q8_0@a69f018",
  "pretty": false,
  "runningTime": true,
  "hwFetch": true,
  "tfSamplingMode": "representatives"
}
```
#### Profiling
```json
{
  "avgRunningTimeMS": 13874.15,
  "minRunningTimeMS": 2146.0,
  "maxRunningTimeMS": 157727.0,
  "stdevRunningTimeMS": 33948.953597198495
}
```
### App: `http://apps.clams.ai/swt-detection/v10.0`
#### Configuration
```json
{
  "useClassifier": true,
  "tpModelName": "convnextv2_tiny",
  "tpModelBatchSize": 200,
  "tpUsePosModel": true,
  "tpStartAt": 0,
  "tpStopAt": 240000,
  "tpSampleRate": 1000,
  "useStitcher": true,
  "tfMinTPScore": 0.5,
  "tfMinTFScore": 0.9,
  "tfMinTFDuration": 5000,
  "tfAllowOverlap": false,
  "tfDynamicSceneLabels": [
    "credit",
    "credits"
  ],
  "tfDynamicSceneRepGap": 2000,
  "tfLabelMap": {
    "B": "Bars",
    "S": "Slate",
    "Y": "Chyron",
    "KU": "Chyron",
    "IN": "Chyron",
    "CR": "Credits",
    "GLOTW": "Other-text",
    "F": "Other-text",
    "E": "Other-text",
    "M": "Other-text",
    "P": "Neg",
    "-": "Neg"
  },
  "tfLabelMapPreset": "relaxed",
  "tfLabelPoolingOp": "sum",
  "pretty": false,
  "runningTime": true,
  "hwFetch": false,
  "tfSamplingMode": "representatives"
}
```
#### Profiling
```json
{
  "avgRunningTimeMS": 105409.25,
  "minRunningTimeMS": 10834.0,
  "maxRunningTimeMS": 477089.0,
  "stdevRunningTimeMS": 190321.5177545826
}
```

## Raw Results
```
GUID,key,piCER-cased,piCER-uncased,key-precision,key-recall,gold-frames,pred-frames,matched-frames,status
cpb-aacip-00ec5c2cf39,program-title,1.0,1.0,,0.0,1,1,1,ok
cpb-aacip-00ec5c2cf39,series-title,,,0.0,,1,1,1,ok
cpb-aacip-00ec5c2cf39,*,1.0,1.0,0.0,0.0,1,1,1,ok
cpb-aacip-00fda4fc6f8,air-date,0.0,0.0,1.0,1.0,1,1,1,ok
cpb-aacip-00fda4fc6f8,director,0.0,0.0,1.0,1.0,1,1,1,ok
cpb-aacip-00fda4fc6f8,episode-no,0.0,0.0,1.0,1.0,1,1,1,ok
cpb-aacip-00fda4fc6f8,producer,0.0,0.0,1.0,1.0,1,1,1,ok
cpb-aacip-00fda4fc6f8,series-title,0.0,0.0,1.0,1.0,1,1,1,ok
cpb-aacip-00fda4fc6f8,*,0.0,0.0,1.0,1.0,1,1,1,ok
cpb-aacip-010691103f6,air-date,0.0,0.0,1.0,1.0,1,1,1,ok
cpb-aacip-010691103f6,create-date,0.0,0.0,1.0,1.0,1,1,1,ok
cpb-aacip-010691103f6,director,0.0,0.0,1.0,1.0,1,1,1,ok
cpb-aacip-010691103f6,episode-no,0.0,0.0,1.0,1.0,1,1,1,ok
cpb-aacip-010691103f6,series-title,0.0,0.0,1.0,1.0,1,1,1,ok
cpb-aacip-010691103f6,*,0.0,0.0,1.0,1.0,1,1,1,ok
cpb-aacip-01fff3fe1a0,air-date,0.0,0.0,1.0,1.0,1,1,1,ok
cpb-aacip-01fff3fe1a0,create-date,0.0,0.0,1.0,1.0,1,1,1,ok
cpb-aacip-01fff3fe1a0,director,0.0,0.0,1.0,1.0,1,1,1,ok
cpb-aacip-01fff3fe1a0,episode-no,0.0,0.0,1.0,1.0,1,1,1,ok
cpb-aacip-01fff3fe1a0,series-title,0.0,0.0,1.0,1.0,1,1,1,ok
cpb-aacip-01fff3fe1a0,*,0.0,0.0,1.0,1.0,1,1,1,ok
cpb-aacip-022cb6c15af,air-date,0.0,0.0,1.0,1.0,1,1,1,ok
cpb-aacip-022cb6c15af,create-date,0.0,0.0,1.0,1.0,1,1,1,ok
cpb-aacip-022cb6c15af,director,0.0,0.0,1.0,1.0,1,1,1,ok
cpb-aacip-022cb6c15af,episode-no,0.0,0.0,1.0,1.0,1,1,1,ok
cpb-aacip-022cb6c15af,series-title,0.0,0.0,1.0,1.0,1,1,1,ok
cpb-aacip-022cb6c15af,*,0.0,0.0,1.0,1.0,1,1,1,ok
cpb-aacip-02bd7b2c81b,camera,,,0.0,,1,1,1,ok
cpb-aacip-02bd7b2c81b,title,0.037037037037037035,0.0,1.0,1.0,1,1,1,ok
cpb-aacip-02bd7b2c81b,*,0.037037037037037035,0.0,0.5,1.0,1,1,1,ok
cpb-aacip-0396f4684d1,air-date,0.0,0.0,1.0,1.0,1,1,1,ok
cpb-aacip-0396f4684d1,create-date,0.0,0.0,1.0,1.0,1,1,1,ok
cpb-aacip-0396f4684d1,director,0.0,0.0,1.0,1.0,1,1,1,ok
cpb-aacip-0396f4684d1,episode-no,0.0,0.0,1.0,1.0,1,1,1,ok
cpb-aacip-0396f4684d1,series-title,0.0,0.0,1.0,1.0,1,1,1,ok
cpb-aacip-0396f4684d1,*,0.0,0.0,1.0,1.0,1,1,1,ok
cpb-aacip-03c9bfb1256,air-date,0.0,0.0,1.0,1.0,1,1,1,ok
cpb-aacip-03c9bfb1256,create-date,0.0,0.0,1.0,1.0,1,1,1,ok
cpb-aacip-03c9bfb1256,date,,,0.0,,1,1,1,ok
cpb-aacip-03c9bfb1256,director,0.0,0.0,1.0,1.0,1,1,1,ok
cpb-aacip-03c9bfb1256,episode-no,0.0,0.0,1.0,1.0,1,1,1,ok
cpb-aacip-03c9bfb1256,program-title,,,0.0,,1,1,1,ok
cpb-aacip-03c9bfb1256,series-title,1.0,1.0,,0.0,1,1,1,ok
cpb-aacip-03c9bfb1256,*,0.4444444444444444,0.4444444444444444,0.6666666666666666,0.8,1,1,1,ok
cpb-aacip-03d91c3e144,date,0.0,0.0,1.0,1.0,1,1,1,ok
cpb-aacip-03d91c3e144,episode-no,1.0,1.0,1.0,1.0,1,1,1,ok
cpb-aacip-03d91c3e144,episode-title,1.0,1.0,,0.0,1,1,1,ok
cpb-aacip-03d91c3e144,series-title,1.0,1.0,,0.0,1,1,1,ok
cpb-aacip-03d91c3e144,title,,,0.0,,1,1,1,ok
cpb-aacip-03d91c3e144,*,0.8360655737704918,0.8360655737704918,0.6666666666666666,0.5,1,1,1,ok
cpb-aacip-0405373f1b1,title,1.0,1.0,,0.0,1,2,0,no-match
cpb-aacip-0405373f1b1,*,1.0,1.0,,0.0,1,2,0,no-match
cpb-aacip-049869e9db7,episode-no,1.0,1.0,,0.0,1,1,1,ok
cpb-aacip-049869e9db7,title,1.4,1.4,1.0,1.0,1,1,1,ok
cpb-aacip-049869e9db7,*,1.25,1.25,1.0,0.5,1,1,1,ok
cpb-aacip-04deff89839,air-date,,,0.0,,1,2,1,ok
cpb-aacip-04deff89839,create-date,1.0,1.0,,0.0,1,2,1,ok
cpb-aacip-04deff89839,episode-title,1.0,1.0,,0.0,1,2,1,ok
cpb-aacip-04deff89839,series-title,0.4634146341463415,0.4634146341463415,1.0,1.0,1,2,1,ok
cpb-aacip-04deff89839,title,,,0.0,,1,2,1,ok
cpb-aacip-04deff89839,*,0.7659574468085106,0.7659574468085106,0.3333333333333333,0.3333333333333333,1,2,1,ok
cpb-aacip-05b0fb65f5e,air-date,0.0,0.0,1.0,1.0,1,3,1,ok
cpb-aacip-05b0fb65f5e,create-date,0.0,0.0,1.0,1.0,1,3,1,ok
cpb-aacip-05b0fb65f5e,director,0.0,0.0,1.0,1.0,1,3,1,ok
cpb-aacip-05b0fb65f5e,episode-no,0.0,0.0,1.0,1.0,1,3,1,ok
cpb-aacip-05b0fb65f5e,series-title,0.0,0.0,1.0,1.0,1,3,1,ok
cpb-aacip-05b0fb65f5e,*,0.0,0.0,1.0,1.0,1,3,1,ok
cpb-aacip-05dad85c2b0,air-date,0.0,0.0,1.0,1.0,1,1,1,ok
cpb-aacip-05dad85c2b0,camera,0.0,0.0,1.0,1.0,1,1,1,ok
cpb-aacip-05dad85c2b0,date,,,0.0,,1,1,1,ok
cpb-aacip-05dad85c2b0,director,0.0,0.0,1.0,1.0,1,1,1,ok
cpb-aacip-05dad85c2b0,episode-no,0.0,0.0,1.0,1.0,1,1,1,ok
cpb-aacip-05dad85c2b0,producer,0.0,0.0,1.0,1.0,1,1,1,ok
cpb-aacip-05dad85c2b0,series-title,0.0,0.0,1.0,1.0,1,1,1,ok
cpb-aacip-05dad85c2b0,*,0.0,0.0,0.8571428571428571,1.0,1,1,1,ok
cpb-aacip-0613728bdc3,air-date,1.0,1.0,,0.0,1,1,0,no-match
cpb-aacip-0613728bdc3,director,1.0,1.0,,0.0,1,1,0,no-match
cpb-aacip-0613728bdc3,episode-no,1.0,1.0,,0.0,1,1,0,no-match
cpb-aacip-0613728bdc3,series-title,1.0,1.0,,0.0,1,1,0,no-match
cpb-aacip-0613728bdc3,*,1.0,1.0,,0.0,1,1,0,no-match
cpb-aacip-0631f935809,air-date,0.0,0.0,1.0,1.0,1,1,1,ok
cpb-aacip-0631f935809,director,0.0,0.0,1.0,1.0,1,1,1,ok
cpb-aacip-0631f935809,episode-no,0.0,0.0,1.0,1.0,1,1,1,ok
cpb-aacip-0631f935809,program-title,,,0.0,,1,1,1,ok
cpb-aacip-0631f935809,series-title,1.0,1.0,,0.0,1,1,1,ok
cpb-aacip-0631f935809,*,0.46153846153846156,0.46153846153846156,0.75,0.75,1,1,1,ok
cpb-aacip-06560d804c6,air-date,0.0,0.0,1.0,1.0,1,1,1,ok
cpb-aacip-06560d804c6,create-date,0.0,0.0,1.0,1.0,1,1,1,ok
cpb-aacip-06560d804c6,director,0.0,0.0,1.0,1.0,1,1,1,ok
cpb-aacip-06560d804c6,episode-no,0.0,0.0,1.0,1.0,1,1,1,ok
cpb-aacip-06560d804c6,producer,0.0,0.0,1.0,1.0,1,1,1,ok
cpb-aacip-06560d804c6,series-title,0.0,0.0,1.0,1.0,1,1,1,ok
cpb-aacip-06560d804c6,*,0.0,0.0,1.0,1.0,1,1,1,ok
cpb-aacip-06c4069f088,air-date,,,0.0,,1,1,1,ok
cpb-aacip-06c4069f088,date,0.0,0.0,1.0,1.0,1,1,1,ok
cpb-aacip-06c4069f088,director,0.0,0.0,1.0,1.0,1,1,1,ok
cpb-aacip-06c4069f088,series-title,0.0,0.0,1.0,1.0,1,1,1,ok
cpb-aacip-06c4069f088,*,0.0,0.0,0.75,1.0,1,1,1,ok
cpb-aacip-071396731f8,air-date,,,0.0,,1,1,1,ok
cpb-aacip-071396731f8,date,1.0,1.0,,0.0,1,1,1,ok
cpb-aacip-071396731f8,director,0.0,0.0,1.0,1.0,1,1,1,ok
cpb-aacip-071396731f8,series-title,0.0,0.0,1.0,1.0,1,1,1,ok
cpb-aacip-071396731f8,*,0.3333333333333333,0.3333333333333333,0.6666666666666666,0.6666666666666666,1,1,1,ok
cpb-aacip-072659a032c,air-date,,,0.0,,1,1,1,ok
cpb-aacip-072659a032c,date,1.0,1.0,,0.0,1,1,1,ok
cpb-aacip-072659a032c,episode-no,0.0,0.0,1.0,1.0,1,1,1,ok
cpb-aacip-072659a032c,series-title,0.0,0.0,1.0,1.0,1,1,1,ok
cpb-aacip-072659a032c,*,0.35714285714285715,0.35714285714285715,0.6666666666666666,0.6666666666666666,1,1,1,ok
TOTAL,air-date,0.09090909090909091,0.09090909090909091,0.7142857142857143,0.9090909090909091,20,24,18,18 of 20 ok
TOTAL,camera,0.0,0.0,0.5,1.0,20,24,18,18 of 20 ok
TOTAL,create-date,0.125,0.125,1.0,0.875,20,24,18,18 of 20 ok
TOTAL,date,0.5,0.5,0.5,0.5,20,24,18,18 of 20 ok
TOTAL,director,0.07692307692307693,0.07692307692307693,1.0,0.9230769230769231,20,24,18,18 of 20 ok
TOTAL,episode-no,0.17647058823529413,0.17647058823529413,1.0,0.8571428571428571,20,24,18,18 of 20 ok
TOTAL,episode-title,1.0,1.0,,0.0,20,24,18,18 of 20 ok
TOTAL,producer,0.0,0.0,1.0,1.0,20,24,18,18 of 20 ok
TOTAL,program-title,1.0,1.0,0.0,0.0,20,24,18,18 of 20 ok
TOTAL,series-title,0.3656387665198238,0.3656387665198238,0.9230769230769231,0.75,20,24,18,18 of 20 ok
TOTAL,title,0.4782608695652174,0.45652173913043476,0.5,0.6666666666666666,20,24,18,18 of 20 ok
TOTAL,*,0.3359477124183007,0.33464052287581697,0.8356164383561644,0.8026315789473685,20,24,18,18 of 20 ok
TOTAL,*mapped,0.31895424836601305,0.31633986928104574,0.8356164383561644,0.8026315789473685,20,24,18,18 of 20 ok

```

## Side-by-side view
<table border="1" class="dataframe table table-striped" id="sbs-table">
  <thead>
    <tr style="text-align: right;">
      <th>guid</th>
      <th>at</th>
      <th>gold</th>
      <th>pred</th>
      <th>cased_cer</th>
      <th>uncased_cer</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>cpb-aacip-00ec5c2cf39 (1 rows)</td>
      <td>53000-72000</td>
      <td><ul>&nbsp;&nbsp;<li>program-title: UNC Bicentennial</li></ul></td>
      <td><ul>&nbsp;&nbsp;<li>program-title: </li>&nbsp;&nbsp;<li>episode-title: </li>&nbsp;&nbsp;<li>series-title: UNC Bicentennial</li>&nbsp;&nbsp;<li>title: </li>&nbsp;&nbsp;<li>episode-no: </li>&nbsp;&nbsp;<li>create-date: </li>&nbsp;&nbsp;<li>air-date: </li>&nbsp;&nbsp;<li>date: </li>&nbsp;&nbsp;<li>director: </li>&nbsp;&nbsp;<li>producer: </li>&nbsp;&nbsp;<li>camera: </li></ul></td>
      <td><ul>&nbsp;&nbsp;<li>program-title: 1.000000</li></ul></td>
      <td><ul>&nbsp;&nbsp;<li>program-title: 1.000000</li></ul></td>
    </tr>
    <tr>
      <td>cpb-aacip-00fda4fc6f8 (1 rows)</td>
      <td>42000-61000</td>
      <td><ul>&nbsp;&nbsp;<li>series-title: Stateline</li>&nbsp;&nbsp;<li>episode-no: 703</li>&nbsp;&nbsp;<li>air-date: 1986-10-19</li>&nbsp;&nbsp;<li>producer: Hatch</li>&nbsp;&nbsp;<li>director: Sheehan</li></ul></td>
      <td><ul>&nbsp;&nbsp;<li>program-title: </li>&nbsp;&nbsp;<li>episode-title: </li>&nbsp;&nbsp;<li>series-title: Stateline</li>&nbsp;&nbsp;<li>title: </li>&nbsp;&nbsp;<li>episode-no: 703</li>&nbsp;&nbsp;<li>create-date: </li>&nbsp;&nbsp;<li>air-date: 1986-10-19</li>&nbsp;&nbsp;<li>date: </li>&nbsp;&nbsp;<li>director: Sheehan</li>&nbsp;&nbsp;<li>producer: Hatch</li>&nbsp;&nbsp;<li>camera: </li></ul></td>
      <td><ul>&nbsp;&nbsp;<li>air-date: 0.000000</li>&nbsp;&nbsp;<li>director: 0.000000</li>&nbsp;&nbsp;<li>episode-no: 0.000000</li>&nbsp;&nbsp;<li>producer: 0.000000</li>&nbsp;&nbsp;<li>series-title: 0.000000</li></ul></td>
      <td><ul>&nbsp;&nbsp;<li>air-date: 0.000000</li>&nbsp;&nbsp;<li>director: 0.000000</li>&nbsp;&nbsp;<li>episode-no: 0.000000</li>&nbsp;&nbsp;<li>producer: 0.000000</li>&nbsp;&nbsp;<li>series-title: 0.000000</li></ul></td>
    </tr>
    <tr>
      <td>cpb-aacip-010691103f6 (1 rows)</td>
      <td>19000-39000</td>
      <td><ul>&nbsp;&nbsp;<li>series-title: Legislative Report</li>&nbsp;&nbsp;<li>episode-no: 1602</li>&nbsp;&nbsp;<li>create-date: 1989-02-01</li>&nbsp;&nbsp;<li>air-date: 1989-02-01</li>&nbsp;&nbsp;<li>director: Sheehan</li></ul></td>
      <td><ul>&nbsp;&nbsp;<li>program-title: </li>&nbsp;&nbsp;<li>episode-title: </li>&nbsp;&nbsp;<li>series-title: Legislative Report</li>&nbsp;&nbsp;<li>title: </li>&nbsp;&nbsp;<li>episode-no: 1602</li>&nbsp;&nbsp;<li>create-date: 1989-02-01</li>&nbsp;&nbsp;<li>air-date: 1989-02-01</li>&nbsp;&nbsp;<li>date: </li>&nbsp;&nbsp;<li>director: Sheehan</li>&nbsp;&nbsp;<li>producer: </li>&nbsp;&nbsp;<li>camera: </li></ul></td>
      <td><ul>&nbsp;&nbsp;<li>air-date: 0.000000</li>&nbsp;&nbsp;<li>create-date: 0.000000</li>&nbsp;&nbsp;<li>director: 0.000000</li>&nbsp;&nbsp;<li>episode-no: 0.000000</li>&nbsp;&nbsp;<li>series-title: 0.000000</li></ul></td>
      <td><ul>&nbsp;&nbsp;<li>air-date: 0.000000</li>&nbsp;&nbsp;<li>create-date: 0.000000</li>&nbsp;&nbsp;<li>director: 0.000000</li>&nbsp;&nbsp;<li>episode-no: 0.000000</li>&nbsp;&nbsp;<li>series-title: 0.000000</li></ul></td>
    </tr>
    <tr>
      <td>cpb-aacip-01fff3fe1a0 (1 rows)</td>
      <td>102000-124000</td>
      <td><ul>&nbsp;&nbsp;<li>series-title: Stateline</li>&nbsp;&nbsp;<li>director: Sheehan</li>&nbsp;&nbsp;<li>create-date: 1985-06-28</li>&nbsp;&nbsp;<li>air-date: 1985-07-01</li>&nbsp;&nbsp;<li>episode-no: 079</li></ul></td>
      <td><ul>&nbsp;&nbsp;<li>program-title: </li>&nbsp;&nbsp;<li>episode-title: </li>&nbsp;&nbsp;<li>series-title: Stateline</li>&nbsp;&nbsp;<li>title: </li>&nbsp;&nbsp;<li>episode-no: 079</li>&nbsp;&nbsp;<li>create-date: 1985-06-28</li>&nbsp;&nbsp;<li>air-date: 1985-07-01</li>&nbsp;&nbsp;<li>date: </li>&nbsp;&nbsp;<li>director: Sheehan</li>&nbsp;&nbsp;<li>producer: </li>&nbsp;&nbsp;<li>camera: </li></ul></td>
      <td><ul>&nbsp;&nbsp;<li>air-date: 0.000000</li>&nbsp;&nbsp;<li>create-date: 0.000000</li>&nbsp;&nbsp;<li>director: 0.000000</li>&nbsp;&nbsp;<li>episode-no: 0.000000</li>&nbsp;&nbsp;<li>series-title: 0.000000</li></ul></td>
      <td><ul>&nbsp;&nbsp;<li>air-date: 0.000000</li>&nbsp;&nbsp;<li>create-date: 0.000000</li>&nbsp;&nbsp;<li>director: 0.000000</li>&nbsp;&nbsp;<li>episode-no: 0.000000</li>&nbsp;&nbsp;<li>series-title: 0.000000</li></ul></td>
    </tr>
    <tr>
      <td>cpb-aacip-022cb6c15af (1 rows)</td>
      <td>56000-76000</td>
      <td><ul>&nbsp;&nbsp;<li>series-title: Stateline</li>&nbsp;&nbsp;<li>director: Sheehan</li>&nbsp;&nbsp;<li>create-date: 1984-06-15</li>&nbsp;&nbsp;<li>air-date: 1984-06-15</li>&nbsp;&nbsp;<li>episode-no: T1.01</li></ul></td>
      <td><ul>&nbsp;&nbsp;<li>program-title: </li>&nbsp;&nbsp;<li>episode-title: </li>&nbsp;&nbsp;<li>series-title: Stateline</li>&nbsp;&nbsp;<li>title: </li>&nbsp;&nbsp;<li>episode-no: T1.01</li>&nbsp;&nbsp;<li>create-date: 1984-06-15</li>&nbsp;&nbsp;<li>air-date: 1984-06-15</li>&nbsp;&nbsp;<li>date: </li>&nbsp;&nbsp;<li>director: Sheehan</li>&nbsp;&nbsp;<li>producer: </li>&nbsp;&nbsp;<li>camera: </li></ul></td>
      <td><ul>&nbsp;&nbsp;<li>air-date: 0.000000</li>&nbsp;&nbsp;<li>create-date: 0.000000</li>&nbsp;&nbsp;<li>director: 0.000000</li>&nbsp;&nbsp;<li>episode-no: 0.000000</li>&nbsp;&nbsp;<li>series-title: 0.000000</li></ul></td>
      <td><ul>&nbsp;&nbsp;<li>air-date: 0.000000</li>&nbsp;&nbsp;<li>create-date: 0.000000</li>&nbsp;&nbsp;<li>director: 0.000000</li>&nbsp;&nbsp;<li>episode-no: 0.000000</li>&nbsp;&nbsp;<li>series-title: 0.000000</li></ul></td>
    </tr>
    <tr>
      <td>cpb-aacip-02bd7b2c81b (1 rows)</td>
      <td>7000-25000</td>
      <td><ul>&nbsp;&nbsp;<li>title: Barnes and Sir Harold Evans</li></ul></td>
      <td><ul>&nbsp;&nbsp;<li>program-title: </li>&nbsp;&nbsp;<li>episode-title: </li>&nbsp;&nbsp;<li>series-title: </li>&nbsp;&nbsp;<li>title: Barnes And Sir Harold Evans</li>&nbsp;&nbsp;<li>episode-no: </li>&nbsp;&nbsp;<li>create-date: </li>&nbsp;&nbsp;<li>air-date: </li>&nbsp;&nbsp;<li>date: </li>&nbsp;&nbsp;<li>director: </li>&nbsp;&nbsp;<li>producer: </li>&nbsp;&nbsp;<li>camera: DVCAM</li></ul></td>
      <td><ul>&nbsp;&nbsp;<li>title: 0.037037</li></ul></td>
      <td><ul>&nbsp;&nbsp;<li>title: 0.000000</li></ul></td>
    </tr>
    <tr>
      <td>cpb-aacip-0396f4684d1 (1 rows)</td>
      <td>20000-55000</td>
      <td><ul>&nbsp;&nbsp;<li>series-title: Stateline</li>&nbsp;&nbsp;<li>director: Talbot</li>&nbsp;&nbsp;<li>create-date: 1983-10-28</li>&nbsp;&nbsp;<li>air-date: 1983-10-28</li>&nbsp;&nbsp;<li>episode-no: T108 308</li></ul></td>
      <td><ul>&nbsp;&nbsp;<li>program-title: </li>&nbsp;&nbsp;<li>episode-title: </li>&nbsp;&nbsp;<li>series-title: Stateline</li>&nbsp;&nbsp;<li>title: </li>&nbsp;&nbsp;<li>episode-no: T108 308</li>&nbsp;&nbsp;<li>create-date: 1983-10-28</li>&nbsp;&nbsp;<li>air-date: 1983-10-28</li>&nbsp;&nbsp;<li>date: </li>&nbsp;&nbsp;<li>director: Talbot</li>&nbsp;&nbsp;<li>producer: </li>&nbsp;&nbsp;<li>camera: </li></ul></td>
      <td><ul>&nbsp;&nbsp;<li>air-date: 0.000000</li>&nbsp;&nbsp;<li>create-date: 0.000000</li>&nbsp;&nbsp;<li>director: 0.000000</li>&nbsp;&nbsp;<li>episode-no: 0.000000</li>&nbsp;&nbsp;<li>series-title: 0.000000</li></ul></td>
      <td><ul>&nbsp;&nbsp;<li>air-date: 0.000000</li>&nbsp;&nbsp;<li>create-date: 0.000000</li>&nbsp;&nbsp;<li>director: 0.000000</li>&nbsp;&nbsp;<li>episode-no: 0.000000</li>&nbsp;&nbsp;<li>series-title: 0.000000</li></ul></td>
    </tr>
    <tr>
      <td>cpb-aacip-03c9bfb1256 (1 rows)</td>
      <td>50000-69000</td>
      <td><ul>&nbsp;&nbsp;<li>series-title: North Carolina This Week</li>&nbsp;&nbsp;<li>episode-no: 315</li>&nbsp;&nbsp;<li>air-date: 1987-10-11</li>&nbsp;&nbsp;<li>create-date: 1987-10-09</li>&nbsp;&nbsp;<li>director: Sheehan</li></ul></td>
      <td><ul>&nbsp;&nbsp;<li>program-title: North Carolina This Week</li>&nbsp;&nbsp;<li>episode-title: </li>&nbsp;&nbsp;<li>series-title: </li>&nbsp;&nbsp;<li>title: </li>&nbsp;&nbsp;<li>episode-no: 315</li>&nbsp;&nbsp;<li>create-date: 1987-10-09</li>&nbsp;&nbsp;<li>air-date: 1987-10-11</li>&nbsp;&nbsp;<li>date: 1987-10-09</li>&nbsp;&nbsp;<li>director: Sheehan</li>&nbsp;&nbsp;<li>producer: </li>&nbsp;&nbsp;<li>camera: </li></ul></td>
      <td><ul>&nbsp;&nbsp;<li>air-date: 0.000000</li>&nbsp;&nbsp;<li>create-date: 0.000000</li>&nbsp;&nbsp;<li>director: 0.000000</li>&nbsp;&nbsp;<li>episode-no: 0.000000</li>&nbsp;&nbsp;<li>series-title: 1.000000</li></ul></td>
      <td><ul>&nbsp;&nbsp;<li>air-date: 0.000000</li>&nbsp;&nbsp;<li>create-date: 0.000000</li>&nbsp;&nbsp;<li>director: 0.000000</li>&nbsp;&nbsp;<li>episode-no: 0.000000</li>&nbsp;&nbsp;<li>series-title: 1.000000</li></ul></td>
    </tr>
    <tr>
      <td>cpb-aacip-03d91c3e144 (1 rows)</td>
      <td>21000-29000</td>
      <td><ul>&nbsp;&nbsp;<li>series-title: Arkansas Gov.</li>&nbsp;&nbsp;<li>episode-no: 3</li>&nbsp;&nbsp;<li>episode-title: The Governor and the General Assembly</li>&nbsp;&nbsp;<li>date: 1983-07-20</li></ul></td>
      <td><ul>&nbsp;&nbsp;<li>program-title: </li>&nbsp;&nbsp;<li>episode-title: </li>&nbsp;&nbsp;<li>series-title: </li>&nbsp;&nbsp;<li>title: The Governor And The General Assembly</li>&nbsp;&nbsp;<li>episode-no: #3</li>&nbsp;&nbsp;<li>create-date: </li>&nbsp;&nbsp;<li>air-date: </li>&nbsp;&nbsp;<li>date: 1983-07-20</li>&nbsp;&nbsp;<li>director: </li>&nbsp;&nbsp;<li>producer: </li>&nbsp;&nbsp;<li>camera: </li></ul></td>
      <td><ul>&nbsp;&nbsp;<li>date: 0.000000</li>&nbsp;&nbsp;<li>episode-no: 1.000000</li>&nbsp;&nbsp;<li>episode-title: 1.000000</li>&nbsp;&nbsp;<li>series-title: 1.000000</li></ul></td>
      <td><ul>&nbsp;&nbsp;<li>date: 0.000000</li>&nbsp;&nbsp;<li>episode-no: 1.000000</li>&nbsp;&nbsp;<li>episode-title: 1.000000</li>&nbsp;&nbsp;<li>series-title: 1.000000</li></ul></td>
    </tr>
    <tr>
      <td>cpb-aacip-0405373f1b1 (1 rows)</td>
      <td>14047</td>
      <td><ul>&nbsp;&nbsp;<li>title: One More River</li></ul></td>
      <td><ul></ul></td>
      <td><ul>&nbsp;&nbsp;<li>title: 1.000000</li></ul></td>
      <td><ul>&nbsp;&nbsp;<li>title: 1.000000</li></ul></td>
    </tr>
    <tr>
      <td>cpb-aacip-049869e9db7 (1 rows)</td>
      <td>68000-85000</td>
      <td><ul>&nbsp;&nbsp;<li>title: Decor</li>&nbsp;&nbsp;<li>episode-no: 108</li></ul></td>
      <td><ul>&nbsp;&nbsp;<li>program-title: </li>&nbsp;&nbsp;<li>episode-title: </li>&nbsp;&nbsp;<li>series-title: </li>&nbsp;&nbsp;<li>title: Master Decor</li>&nbsp;&nbsp;<li>episode-no: </li>&nbsp;&nbsp;<li>create-date: </li>&nbsp;&nbsp;<li>air-date: </li>&nbsp;&nbsp;<li>date: </li>&nbsp;&nbsp;<li>director: </li>&nbsp;&nbsp;<li>producer: </li>&nbsp;&nbsp;<li>camera: </li></ul></td>
      <td><ul>&nbsp;&nbsp;<li>episode-no: 1.000000</li>&nbsp;&nbsp;<li>title: 1.400000</li></ul></td>
      <td><ul>&nbsp;&nbsp;<li>episode-no: 1.000000</li>&nbsp;&nbsp;<li>title: 1.400000</li></ul></td>
    </tr>
    <tr>
      <td>cpb-aacip-04deff89839 (1 rows)</td>
      <td>13000-22000</td>
      <td><ul>&nbsp;&nbsp;<li>series-title: 2012-2013 ASHSAA Women's Softball Playoff</li>&nbsp;&nbsp;<li>episode-title: Samoana "Sharks"(4) vs Tafuna "Warriors"(1)</li>&nbsp;&nbsp;<li>create-date: 2012-10-01</li></ul></td>
      <td><ul>&nbsp;&nbsp;<li>program-title: </li>&nbsp;&nbsp;<li>episode-title: </li>&nbsp;&nbsp;<li>series-title: ASHSAA Womens Softball</li>&nbsp;&nbsp;<li>title: Playoff</li>&nbsp;&nbsp;<li>episode-no: </li>&nbsp;&nbsp;<li>create-date: </li>&nbsp;&nbsp;<li>air-date: 2012-10-01</li>&nbsp;&nbsp;<li>date: </li>&nbsp;&nbsp;<li>director: </li>&nbsp;&nbsp;<li>producer: </li>&nbsp;&nbsp;<li>camera: </li></ul></td>
      <td><ul>&nbsp;&nbsp;<li>create-date: 1.000000</li>&nbsp;&nbsp;<li>episode-title: 1.000000</li>&nbsp;&nbsp;<li>series-title: 0.463415</li></ul></td>
      <td><ul>&nbsp;&nbsp;<li>create-date: 1.000000</li>&nbsp;&nbsp;<li>episode-title: 1.000000</li>&nbsp;&nbsp;<li>series-title: 0.463415</li></ul></td>
    </tr>
    <tr>
      <td>cpb-aacip-05b0fb65f5e (1 rows)</td>
      <td>14000-26000</td>
      <td><ul>&nbsp;&nbsp;<li>series-title: Stateline</li>&nbsp;&nbsp;<li>director: Sheehan</li>&nbsp;&nbsp;<li>create-date: 1985-06-12</li>&nbsp;&nbsp;<li>air-date: 1985-06-13</li>&nbsp;&nbsp;<li>episode-no: 069</li></ul></td>
      <td><ul>&nbsp;&nbsp;<li>program-title: </li>&nbsp;&nbsp;<li>episode-title: </li>&nbsp;&nbsp;<li>series-title: Stateline</li>&nbsp;&nbsp;<li>title: </li>&nbsp;&nbsp;<li>episode-no: 069</li>&nbsp;&nbsp;<li>create-date: 1985-06-12</li>&nbsp;&nbsp;<li>air-date: 1985-06-13</li>&nbsp;&nbsp;<li>date: </li>&nbsp;&nbsp;<li>director: Sheehan</li>&nbsp;&nbsp;<li>producer: </li>&nbsp;&nbsp;<li>camera: </li></ul></td>
      <td><ul>&nbsp;&nbsp;<li>air-date: 0.000000</li>&nbsp;&nbsp;<li>create-date: 0.000000</li>&nbsp;&nbsp;<li>director: 0.000000</li>&nbsp;&nbsp;<li>episode-no: 0.000000</li>&nbsp;&nbsp;<li>series-title: 0.000000</li></ul></td>
      <td><ul>&nbsp;&nbsp;<li>air-date: 0.000000</li>&nbsp;&nbsp;<li>create-date: 0.000000</li>&nbsp;&nbsp;<li>director: 0.000000</li>&nbsp;&nbsp;<li>episode-no: 0.000000</li>&nbsp;&nbsp;<li>series-title: 0.000000</li></ul></td>
    </tr>
    <tr>
      <td>cpb-aacip-05dad85c2b0 (1 rows)</td>
      <td>83000-92000</td>
      <td><ul>&nbsp;&nbsp;<li>series-title: Stateline</li>&nbsp;&nbsp;<li>episode-no: 612</li>&nbsp;&nbsp;<li>air-date: 1986-01-26</li>&nbsp;&nbsp;<li>producer: Sheehan</li>&nbsp;&nbsp;<li>director: Sheehan</li>&nbsp;&nbsp;<li>camera: DeLuca</li></ul></td>
      <td><ul>&nbsp;&nbsp;<li>program-title: </li>&nbsp;&nbsp;<li>episode-title: </li>&nbsp;&nbsp;<li>series-title: Stateline</li>&nbsp;&nbsp;<li>title: </li>&nbsp;&nbsp;<li>episode-no: 612</li>&nbsp;&nbsp;<li>create-date: </li>&nbsp;&nbsp;<li>air-date: 1986-01-26</li>&nbsp;&nbsp;<li>date: 1986-01-22</li>&nbsp;&nbsp;<li>director: Sheehan</li>&nbsp;&nbsp;<li>producer: Sheehan</li>&nbsp;&nbsp;<li>camera: DeLuca</li></ul></td>
      <td><ul>&nbsp;&nbsp;<li>air-date: 0.000000</li>&nbsp;&nbsp;<li>camera: 0.000000</li>&nbsp;&nbsp;<li>director: 0.000000</li>&nbsp;&nbsp;<li>episode-no: 0.000000</li>&nbsp;&nbsp;<li>producer: 0.000000</li>&nbsp;&nbsp;<li>series-title: 0.000000</li></ul></td>
      <td><ul>&nbsp;&nbsp;<li>air-date: 0.000000</li>&nbsp;&nbsp;<li>camera: 0.000000</li>&nbsp;&nbsp;<li>director: 0.000000</li>&nbsp;&nbsp;<li>episode-no: 0.000000</li>&nbsp;&nbsp;<li>producer: 0.000000</li>&nbsp;&nbsp;<li>series-title: 0.000000</li></ul></td>
    </tr>
    <tr>
      <td>cpb-aacip-0613728bdc3 (1 rows)</td>
      <td>72539</td>
      <td><ul>&nbsp;&nbsp;<li>series-title: Stateline</li>&nbsp;&nbsp;<li>director: Sheehan</li>&nbsp;&nbsp;<li>air-date: 1984-12-02</li>&nbsp;&nbsp;<li>episode-no: T2.11</li></ul></td>
      <td><ul></ul></td>
      <td><ul>&nbsp;&nbsp;<li>air-date: 1.000000</li>&nbsp;&nbsp;<li>director: 1.000000</li>&nbsp;&nbsp;<li>episode-no: 1.000000</li>&nbsp;&nbsp;<li>series-title: 1.000000</li></ul></td>
      <td><ul>&nbsp;&nbsp;<li>air-date: 1.000000</li>&nbsp;&nbsp;<li>director: 1.000000</li>&nbsp;&nbsp;<li>episode-no: 1.000000</li>&nbsp;&nbsp;<li>series-title: 1.000000</li></ul></td>
    </tr>
    <tr>
      <td>cpb-aacip-0631f935809 (1 rows)</td>
      <td>36000-55000</td>
      <td><ul>&nbsp;&nbsp;<li>series-title: Legislative Report</li>&nbsp;&nbsp;<li>episode-no: 1465</li>&nbsp;&nbsp;<li>air-date: 1987-06-10</li>&nbsp;&nbsp;<li>director: Sheehan</li></ul></td>
      <td><ul>&nbsp;&nbsp;<li>program-title: Legislative Report</li>&nbsp;&nbsp;<li>episode-title: </li>&nbsp;&nbsp;<li>series-title: </li>&nbsp;&nbsp;<li>title: </li>&nbsp;&nbsp;<li>episode-no: 1465</li>&nbsp;&nbsp;<li>create-date: </li>&nbsp;&nbsp;<li>air-date: 1987-06-10</li>&nbsp;&nbsp;<li>date: </li>&nbsp;&nbsp;<li>director: Sheehan</li>&nbsp;&nbsp;<li>producer: </li>&nbsp;&nbsp;<li>camera: </li></ul></td>
      <td><ul>&nbsp;&nbsp;<li>air-date: 0.000000</li>&nbsp;&nbsp;<li>director: 0.000000</li>&nbsp;&nbsp;<li>episode-no: 0.000000</li>&nbsp;&nbsp;<li>series-title: 1.000000</li></ul></td>
      <td><ul>&nbsp;&nbsp;<li>air-date: 0.000000</li>&nbsp;&nbsp;<li>director: 0.000000</li>&nbsp;&nbsp;<li>episode-no: 0.000000</li>&nbsp;&nbsp;<li>series-title: 1.000000</li></ul></td>
    </tr>
    <tr>
      <td>cpb-aacip-06560d804c6 (1 rows)</td>
      <td>86000-98000</td>
      <td><ul>&nbsp;&nbsp;<li>series-title: Stateline</li>&nbsp;&nbsp;<li>episode-no: 905</li>&nbsp;&nbsp;<li>create-date: 1988-12-01</li>&nbsp;&nbsp;<li>air-date: 1988-12-04</li>&nbsp;&nbsp;<li>director: Earnhardt</li>&nbsp;&nbsp;<li>producer: Bailey</li></ul></td>
      <td><ul>&nbsp;&nbsp;<li>program-title: </li>&nbsp;&nbsp;<li>episode-title: </li>&nbsp;&nbsp;<li>series-title: Stateline</li>&nbsp;&nbsp;<li>title: </li>&nbsp;&nbsp;<li>episode-no: 905</li>&nbsp;&nbsp;<li>create-date: 1988-12-01</li>&nbsp;&nbsp;<li>air-date: 1988-12-04</li>&nbsp;&nbsp;<li>date: </li>&nbsp;&nbsp;<li>director: Earnhardt</li>&nbsp;&nbsp;<li>producer: Bailey</li>&nbsp;&nbsp;<li>camera: </li></ul></td>
      <td><ul>&nbsp;&nbsp;<li>air-date: 0.000000</li>&nbsp;&nbsp;<li>create-date: 0.000000</li>&nbsp;&nbsp;<li>director: 0.000000</li>&nbsp;&nbsp;<li>episode-no: 0.000000</li>&nbsp;&nbsp;<li>producer: 0.000000</li>&nbsp;&nbsp;<li>series-title: 0.000000</li></ul></td>
      <td><ul>&nbsp;&nbsp;<li>air-date: 0.000000</li>&nbsp;&nbsp;<li>create-date: 0.000000</li>&nbsp;&nbsp;<li>director: 0.000000</li>&nbsp;&nbsp;<li>episode-no: 0.000000</li>&nbsp;&nbsp;<li>producer: 0.000000</li>&nbsp;&nbsp;<li>series-title: 0.000000</li></ul></td>
    </tr>
    <tr>
      <td>cpb-aacip-06c4069f088 (1 rows)</td>
      <td>23000-28000</td>
      <td><ul>&nbsp;&nbsp;<li>series-title: Arkansas Week</li>&nbsp;&nbsp;<li>date: 2008-07-25</li>&nbsp;&nbsp;<li>director: Worden</li></ul></td>
      <td><ul>&nbsp;&nbsp;<li>program-title: </li>&nbsp;&nbsp;<li>episode-title: </li>&nbsp;&nbsp;<li>series-title: Arkansas Week</li>&nbsp;&nbsp;<li>title: </li>&nbsp;&nbsp;<li>episode-no: </li>&nbsp;&nbsp;<li>create-date: </li>&nbsp;&nbsp;<li>air-date: 2008-07-25</li>&nbsp;&nbsp;<li>date: 2008-07-25</li>&nbsp;&nbsp;<li>director: Worden</li>&nbsp;&nbsp;<li>producer: </li>&nbsp;&nbsp;<li>camera: </li></ul></td>
      <td><ul>&nbsp;&nbsp;<li>date: 0.000000</li>&nbsp;&nbsp;<li>director: 0.000000</li>&nbsp;&nbsp;<li>series-title: 0.000000</li></ul></td>
      <td><ul>&nbsp;&nbsp;<li>date: 0.000000</li>&nbsp;&nbsp;<li>director: 0.000000</li>&nbsp;&nbsp;<li>series-title: 0.000000</li></ul></td>
    </tr>
    <tr>
      <td>cpb-aacip-071396731f8 (1 rows)</td>
      <td>37000-45000</td>
      <td><ul>&nbsp;&nbsp;<li>series-title: Arkansas Week</li>&nbsp;&nbsp;<li>date: 2009-12-11</li>&nbsp;&nbsp;<li>director: Andrews</li></ul></td>
      <td><ul>&nbsp;&nbsp;<li>program-title: </li>&nbsp;&nbsp;<li>episode-title: </li>&nbsp;&nbsp;<li>series-title: Arkansas Week</li>&nbsp;&nbsp;<li>title: </li>&nbsp;&nbsp;<li>episode-no: </li>&nbsp;&nbsp;<li>create-date: </li>&nbsp;&nbsp;<li>air-date: 2009-12-11</li>&nbsp;&nbsp;<li>date: </li>&nbsp;&nbsp;<li>director: Andrews</li>&nbsp;&nbsp;<li>producer: </li>&nbsp;&nbsp;<li>camera: </li></ul></td>
      <td><ul>&nbsp;&nbsp;<li>date: 1.000000</li>&nbsp;&nbsp;<li>director: 0.000000</li>&nbsp;&nbsp;<li>series-title: 0.000000</li></ul></td>
      <td><ul>&nbsp;&nbsp;<li>date: 1.000000</li>&nbsp;&nbsp;<li>director: 0.000000</li>&nbsp;&nbsp;<li>series-title: 0.000000</li></ul></td>
    </tr>
    <tr>
      <td>cpb-aacip-072659a032c (1 rows)</td>
      <td>83000-102000</td>
      <td><ul>&nbsp;&nbsp;<li>series-title: Oregon Art Beat</li>&nbsp;&nbsp;<li>episode-no: 731</li>&nbsp;&nbsp;<li>date: 2006-06-01</li></ul></td>
      <td><ul>&nbsp;&nbsp;<li>program-title: </li>&nbsp;&nbsp;<li>episode-title: </li>&nbsp;&nbsp;<li>series-title: Oregon Art Beat</li>&nbsp;&nbsp;<li>title: </li>&nbsp;&nbsp;<li>episode-no: 731</li>&nbsp;&nbsp;<li>create-date: </li>&nbsp;&nbsp;<li>air-date: 2006-06-01</li>&nbsp;&nbsp;<li>date: </li>&nbsp;&nbsp;<li>director: </li>&nbsp;&nbsp;<li>producer: </li>&nbsp;&nbsp;<li>camera: </li></ul></td>
      <td><ul>&nbsp;&nbsp;<li>date: 1.000000</li>&nbsp;&nbsp;<li>episode-no: 0.000000</li>&nbsp;&nbsp;<li>series-title: 0.000000</li></ul></td>
      <td><ul>&nbsp;&nbsp;<li>date: 1.000000</li>&nbsp;&nbsp;<li>episode-no: 0.000000</li>&nbsp;&nbsp;<li>series-title: 0.000000</li></ul></td>
    </tr>
  </tbody>
</table>
## Confusion Matrix
### Key mapping

Predicted keys renamed for the `*mapped` row; a predicted key not listed is left unmapped.

| predicted key | gold key |
|---|---|
| air-date | air-date |
| camera | camera |
| create-date | create-date |
| date | date |
| director | director |
| episode-no | episode-no |
| producer | producer |
| program-title | program-title |
| series-title | series-title |
| title | **episode-title** |

### Key matrix

Frames where the values of the gold key (row) appear under the predicted key (column), with uncased piCER of at most 0.5.

|               |   air-date |   camera |   create-date |   date |   director |   episode-no |   producer |   program-title |   series-title |   title |
|:--------------|-----------:|---------:|--------------:|-------:|-----------:|-------------:|-----------:|----------------:|---------------:|--------:|
| air-date      |         10 |        0 |             7 |      2 |          0 |            0 |          0 |               0 |              0 |       0 |
| camera        |          0 |        1 |             0 |      0 |          0 |            0 |          0 |               0 |              0 |       0 |
| create-date   |          8 |        0 |             7 |      1 |          0 |            0 |          0 |               0 |              0 |       0 |
| date          |          3 |        0 |             0 |      2 |          0 |            0 |          0 |               0 |              0 |       0 |
| director      |          0 |        0 |             0 |      0 |         12 |            0 |          1 |               0 |              0 |       0 |
| episode-no    |          0 |        0 |             0 |      0 |          0 |           11 |          0 |               0 |              0 |       0 |
| episode-title |          0 |        0 |             0 |      0 |          0 |            0 |          0 |               0 |              0 |       1 |
| producer      |          0 |        0 |             0 |      0 |          1 |            0 |          3 |               0 |              0 |       0 |
| program-title |          0 |        0 |             0 |      0 |          0 |            0 |          0 |               0 |              1 |       0 |
| series-title  |          0 |        0 |             0 |      0 |          0 |            0 |          0 |               2 |             12 |       0 |
| title         |          0 |        0 |             0 |      0 |          0 |            0 |          0 |               0 |              0 |       1 |
