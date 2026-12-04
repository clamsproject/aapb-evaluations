# Evaluation Report for `TextRecognition` task as of 2026-11-28 16:01:37.385298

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
- mode: verbatim
- pred-span: timeframe


## Workflow Specs
- Workflow ID: `VideoDocument-1/swt-detection/v10.0/8ea6a9ac157d55506845104c01643bcb/gemma4-timeframe-captioner/v0.1/b5fe061588f0a58a69c12b853f6374a4`
- MMIFs in workflow: 20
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
GUID,mean-CER-cased,mean-CER-uncased,gold-frames,pred-frames,matched-frames,status
cpb-aacip-00ec5c2cf39,0.273972602739726,0.273972602739726,1,1,1,ok
cpb-aacip-00fda4fc6f8,0.02608695652173913,0.02608695652173913,1,1,1,ok
cpb-aacip-010691103f6,0.00625,0.00625,1,1,1,ok
cpb-aacip-01fff3fe1a0,0.08917197452229299,0.08917197452229299,1,1,1,ok
cpb-aacip-022cb6c15af,0.0440251572327044,0.0440251572327044,1,1,1,ok
cpb-aacip-02bd7b2c81b,0.06493506493506493,0.06493506493506493,1,1,1,ok
cpb-aacip-0396f4684d1,0.031007751937984496,0.023255813953488372,1,1,1,ok
cpb-aacip-03c9bfb1256,0.006493506493506494,0.006493506493506494,1,1,1,ok
cpb-aacip-03d91c3e144,0.05511811023622047,0.05511811023622047,1,1,1,ok
cpb-aacip-0405373f1b1,1.0,1.0,1,2,0,no-match
cpb-aacip-049869e9db7,0.0,0.0,1,1,1,ok
cpb-aacip-04deff89839,0.016,0.0,1,2,1,ok
cpb-aacip-05b0fb65f5e,0.07741935483870968,0.07741935483870968,1,3,1,ok
cpb-aacip-05dad85c2b0,0.15602836879432624,0.15602836879432624,1,1,1,ok
cpb-aacip-0613728bdc3,1.0,1.0,1,1,0,no-match
cpb-aacip-0631f935809,0.03731343283582089,0.03731343283582089,1,1,1,ok
cpb-aacip-06560d804c6,0.0,0.0,1,1,1,ok
cpb-aacip-06c4069f088,0.08247422680412371,0.08247422680412371,1,1,1,ok
cpb-aacip-071396731f8,0.031914893617021274,0.031914893617021274,1,1,1,ok
cpb-aacip-072659a032c,0.009900990099009901,0.009900990099009901,1,1,1,ok
Average,0.15040561958041254,0.14921802268118772,20,24,18,18 of 20 ok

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
      <td>University of<br>North Carolina<br>TELEVISION<br>UNC Bicentennial<br>Reel #1<br>Sync begins 1:57:00<br>into Reel #1<br>Reel length: 2:00:00<br>Show length: 2:27:27 STEREO</td>
      <td>UNC Bicentennial<br>Reel #1<br>Sync begins 1:57:00<br>into Reel #1<br>Reel length: 2:00:00<br>Show length: 2:27:27 STEREO</td>
      <td>0.273973</td>
      <td>0.273973</td>
    </tr>
    <tr>
      <td>cpb-aacip-00fda4fc6f8 (1 rows)</td>
      <td>42000-61000</td>
      <td>STATELINE<br>Number: 703<br>Air Dates: 10/15/86 19:30<br>Repeat:&nbsp;&nbsp;&nbsp;&nbsp;10/19/86 12:30<br>Producer: Hatch<br>Director: Sheehan<br>TH 2389</td>
      <td>STATELINE<br>Number: 703<br>Air Dates: 10/15/86 19:30<br>Repeat: 10/19/86 12:30<br>Producer: Hatch<br>Director: Sheehan<br>TH 2389</td>
      <td>0.026087</td>
      <td>0.026087</td>
    </tr>
    <tr>
      <td>cpb-aacip-010691103f6 (1 rows)</td>
      <td>19000-39000</td>
      <td>LEGISLATIVE&nbsp;&nbsp;REPORT<br>PROGRAM NO.: 1602<br>TAPE DATE: 02/01/89<br>AIR DATE: 02/01/89 19:30 LIVE<br>REPEAT: 02/01/89 23:00<br>TAPE NO.: TH 5038<br>LENGTH: 28:45<br>DIRECTOR: SHEEHAN</td>
      <td>LEGISLATIVE REPORT<br>PROGRAM NO.: 1602<br>TAPE DATE: 02/01/89<br>AIR DATE: 02/01/89 19:30 LIVE<br>REPEAT: 02/01/89 23:00<br>TAPE NO.: TH 5038<br>LENGTH: 28:45<br>DIRECTOR: SHEEHAN</td>
      <td>0.006250</td>
      <td>0.006250</td>
    </tr>
    <tr>
      <td>cpb-aacip-01fff3fe1a0 (1 rows)</td>
      <td>102000-124000</td>
      <td>Program: STATELINE<br>Director: Sheehan<br>Record Date: 6/28/85<br>Air Dates: 6/28/85&nbsp;&nbsp;19:30<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; 7/01/85&nbsp;&nbsp;07:30<br>Program No. 079<br>Tape No:&nbsp;&nbsp;TH.2936<br>Length: 27:45</td>
      <td>Program: STATELINE<br>Director: Sheehan<br>Record Date: 6/28/85<br>Air Dates: 6/28/85 19:30<br>7/01/85 07:30<br>Program No. 079<br>Tape No: TH.2936<br>Length: 27:45</td>
      <td>0.089172</td>
      <td>0.089172</td>
    </tr>
    <tr>
      <td>cpb-aacip-022cb6c15af (1 rows)</td>
      <td>56000-76000</td>
      <td>Show:&nbsp;&nbsp;Stateline<br>Director:&nbsp;&nbsp;Sheehan<br>Recording Date:&nbsp;&nbsp;06/15/84<br>Play Date:&nbsp;&nbsp;06/15/84<br>Play Time: 19:30<br>Length:&nbsp;&nbsp;29:02<br>Program Number:&nbsp;&nbsp;T1.01<br>Tape Number:&nbsp;&nbsp;TH 1457</td>
      <td>Show: Stateline<br>Director: Sheehan<br>Recording Date: 06/15/84<br>Play Date: 06/15/84<br>Play Time: 19:30<br>Length: 29:02<br>Program Number: T1.01<br>Tape Number: TH 1457</td>
      <td>0.044025</td>
      <td>0.044025</td>
    </tr>
    <tr>
      <td>cpb-aacip-02bd7b2c81b (1 rows)</td>
      <td>7000-25000</td>
      <td>18:41.10:06<br>36min<br>Barnes and Sir Harold Evans<br>TRT: 25:20<br>DVCAM<br>48K<br>S VIDEO IN</td>
      <td>18:41:01:20<br>36min<br>Barnes and Sir Harold Evans<br>TRT: 25:20<br>DVCAM<br>48K<br>S VIDEO IN</td>
      <td>0.064935</td>
      <td>0.064935</td>
    </tr>
    <tr>
      <td>cpb-aacip-0396f4684d1 (1 rows)</td>
      <td>20000-55000</td>
      <td>STATELINE<br>Director: Talbot<br>Record Date: 28 Oct 1983<br>Air Date:&nbsp;&nbsp;28 Oct 1983<br>Air Time: 1930<br>Program no.&nbsp;&nbsp;T108 308<br>Tape No.&nbsp;&nbsp;TT 1985</td>
      <td>STATELINE<br>Director: Talbot<br>Record Date: 28 Oct 1983<br>Air Date: 28 Oct 1983<br>Air Time: 1930<br>Program no.: T108 308<br>Tape no.: TT 1985</td>
      <td>0.031008</td>
      <td>0.023256</td>
    </tr>
    <tr>
      <td>cpb-aacip-03c9bfb1256 (1 rows)</td>
      <td>50000-69000</td>
      <td>NORTH CAROLINA THIS WEEK<br>PROGRAM NO.: 315<br>AIR DATE: 10/09/87&nbsp;&nbsp;19:30<br>REPEAT DATE: 10/11/87 12:30<br>TAPE DATE: 10/9/87<br>TH 2983<br>DIRECTOR: SHEEHAN<br>LENGTH: 28:45</td>
      <td>NORTH CAROLINA THIS WEEK<br>PROGRAM NO.: 315<br>AIR DATE: 10/09/87 19:30<br>REPEAT DATE: 10/11/87 12:30<br>TAPE DATE: 10/9/87<br>TH 2983<br>DIRECTOR: SHEEHAN<br>LENGTH: 28:45</td>
      <td>0.006494</td>
      <td>0.006494</td>
    </tr>
    <tr>
      <td>cpb-aacip-03d91c3e144 (1 rows)</td>
      <td>21000-29000</td>
      <td>ADVANCE VIDEO<br>PRODUCTIONS<br>pgm: ARKANSAS GOV. #3<br>title: The Governor and the<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; General Assembly<br>length: 28:37<br>date: 7/20/83</td>
      <td>ADVANCE VIDEO<br>PRODUCTIONS<br>pgm: ARKANSAS GOV. #3<br>title: The Governor and the<br>General Assembly<br>length: 28:37<br>date: 7/20/83</td>
      <td>0.055118</td>
      <td>0.055118</td>
    </tr>
    <tr>
      <td>cpb-aacip-0405373f1b1 (1 rows)</td>
      <td>14047</td>
      <td>CUT 1<br># 16<br>"ONE MORE<br>&nbsp;&nbsp;RIVER"</td>
      <td></td>
      <td>1.000000</td>
      <td>1.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-049869e9db7 (1 rows)</td>
      <td>68000-85000</td>
      <td>WPBT<br>MASTER<br>DECOR<br>DWDM #108<br>t.r.t: 27:28<br>Tracks 1 & 2 Mixed</td>
      <td>WPBT<br>MASTER<br>DECOR<br>DWDM #108<br>t.r.t: 27:28<br>Tracks 1 & 2 Mixed</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-04deff89839 (1 rows)</td>
      <td>13000-22000</td>
      <td>2012-2013 ASHSAA WOMENS<br>SOFTBALL<br>PLAYOFF<br>Monday October 01, 2012<br>SAMOANA "Sharks" (4)<br>vs<br>TAFUNA "Warriors" (1)<br>1hr 17 minutes</td>
      <td>2012-2013 ASHSAA WOMENS<br>SOFTBALL<br>PLAYOFF<br>Monday October 01, 2012<br>SAMOANA "Sharks" (4)<br>VS<br>TAFUNA "Warriors" (1)<br>1hr 17 minutes</td>
      <td>0.016000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-05b0fb65f5e (1 rows)</td>
      <td>14000-26000</td>
      <td>Program:&nbsp;&nbsp;STATELINE<br>Director: Sheehan<br>Record Date: 6/12/85<br>Air Dates: 6/12/85 19:30<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; 6/13/85 07:30<br>Program No. 069<br>Tape No: TH.2940<br>Length: 28:45</td>
      <td>Program: STATELINE<br>Director: Sheehan<br>Record Date: 6/12/85<br>Air Dates: 6/12/85 19:30<br>6/13/85 07:30<br>Program No. 069<br>Tape No: TH.2940<br>Length: 28:45</td>
      <td>0.077419</td>
      <td>0.077419</td>
    </tr>
    <tr>
      <td>cpb-aacip-05dad85c2b0 (1 rows)</td>
      <td>83000-92000</td>
      <td>STATELINE #612<br>AIR: 01/22/86 19:30<br>&nbsp;&nbsp;&nbsp;&nbsp; 01/26/86 12:30<br>LENGTH: 28:45<br>TAPE#: TH-2409<br>PROD/DIR: SHEEHAN<br>CMX: DeLUCA<br><br>PLEASE CUE IN BLACK<br>THANKS</td>
      <td>STATELINE #612<br>AIR: 01/22/86 19:30<br>01/26/86 12:30<br>LENGTH:<br>TAPE#: TH-2409<br>PROD/DIR: SHEEHAN<br>CMX: DeLUCA<br>PLEASE IN<br>THANKS</td>
      <td>0.156028</td>
      <td>0.156028</td>
    </tr>
    <tr>
      <td>cpb-aacip-0613728bdc3 (1 rows)</td>
      <td>72539</td>
      <td>Program: STATELINE<br>Director: Sheehan<br>Air Date:&nbsp;&nbsp;11/30/84, 12/02/84<br>Air Time:&nbsp;&nbsp;1930, 1230<br>Length:&nbsp;&nbsp;28:45<br>Program No:&nbsp;&nbsp;T2.11<br>Tape No:&nbsp;&nbsp;TH.1457</td>
      <td></td>
      <td>1.000000</td>
      <td>1.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-0631f935809 (1 rows)</td>
      <td>36000-55000</td>
      <td>LEGISLATIVE REPORT<br>PROGRAM NO. 1465<br>AIR DATE&nbsp;&nbsp;06/09/87&nbsp;&nbsp;19:30<br>AIR DATE&nbsp;&nbsp;06/10/87&nbsp;&nbsp; 7:00<br>TAPE NO. TH 2936<br>DIRECTOR: SHEEHAN<br>TIME: 28:45</td>
      <td>LEGISLATIVE REPORT<br>PROGRAM NO. 1465<br>AIR DATE 06/09/87 19:30<br>AIR DATE 06/10/87 7:00<br>TAPE NO. TH 2936<br>DIRECTOR: SHEEHAN<br>TIME: 28:45</td>
      <td>0.037313</td>
      <td>0.037313</td>
    </tr>
    <tr>
      <td>cpb-aacip-06560d804c6 (1 rows)</td>
      <td>86000-98000</td>
      <td>STATELINE<br>NUMBER: 905<br>TAPE DATE: 12/01/88<br>AIR DATE 1: 12/01/88 at 19:30<br>AIR DATE 2: 12/04/88 at 17:00<br>LENGTH: 28:45<br>TAPE NO.: TH 5918<br>DIRECTOR: EARNHARDT<br>PRODUCER: BAILEY</td>
      <td>STATELINE<br>NUMBER: 905<br>TAPE DATE: 12/01/88<br>AIR DATE 1: 12/01/88 at 19:30<br>AIR DATE 2: 12/04/88 at 17:00<br>LENGTH: 28:45<br>TAPE NO.: TH 5918<br>DIRECTOR: EARNHARDT<br>PRODUCER: BAILEY</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-06c4069f088 (1 rows)</td>
      <td>23000-28000</td>
      <td>Arkansas Week<br>July 25, 2008<br>Host: Barnes<br>Panelists: Turner<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Dumas, Purvis<br>Director: Worden</td>
      <td>Arkansas Week<br>July 25, 2008<br>Host: Barnes<br>Panelists: Turner<br>Dumas, Purvis<br>Director: Worden</td>
      <td>0.082474</td>
      <td>0.082474</td>
    </tr>
    <tr>
      <td>cpb-aacip-071396731f8 (1 rows)</td>
      <td>37000-45000</td>
      <td>Arkansas Week<br>Dec. 11, 2009<br>Host: Barnes<br>Panelists: Glover,<br>&nbsp;&nbsp;Purvis, Dumas<br><br>Director: Andrews</td>
      <td>Arkansas Week<br>Dec. 11, 2009<br>Host: Barnes<br>Panelists: Glover,<br>Purvis, Dumas<br>Director: Andrews</td>
      <td>0.031915</td>
      <td>0.031915</td>
    </tr>
    <tr>
      <td>cpb-aacip-072659a032c (1 rows)</td>
      <td>83000-102000</td>
      <td>Oregon Art Beat<br>#731<br><br>6/1/06 CH. 1, 2 STEREO<br>29:47<br>Oregon Public Broadcasting<br>Portland (503) 244-9900</td>
      <td>Oregon Art Beat<br>#731<br>6/1/06 CH. 1, 2 STEREO<br>29:47<br>Oregon Public Broadcasting<br>Portland (503) 244-9900</td>
      <td>0.009901</td>
      <td>0.009901</td>
    </tr>
  </tbody>
</table>