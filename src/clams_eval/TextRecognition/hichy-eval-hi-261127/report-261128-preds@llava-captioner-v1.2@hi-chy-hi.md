# Evaluation Report for `TextRecognition` task as of 2026-11-28 12:35:33.737451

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
- Batch name: [hi-chy-hi-pre-2000](https://github.com/clamsproject/aapb-annotations/tree/main/batches/hi-chy-hi-pre-2000.txt), [hi-chy-hi-post-2000](https://github.com/clamsproject/aapb-annotations/tree/main/batches/hi-chy-hi-post-2000.txt)
- Groundtruth data location: ../../aapb-annotations/projects/understanding-chyrons/golds
- Evaluation code version: [c89e93f](https://github.com/clamsproject/aapb-evaluations/blob/c89e93f/TextRecognition/evaluate.py)
- mode: verbatim
- pred-span: point


## Workflow Specs
- Workflow ID: `VideoDocument-1/swt-detection/v7.4/3fd99622c1a78613dc21c3dc4984e6fe/swt-detection/v7.4/3fd99622c1a78613dc21c3dc4984e6fe/llava-captioner/v1.2-18-g965b5d1/3bdda6e6cf97f7b97f1dd2aae16336d3`
- MMIFs in workflow: 116
### App: `http://apps.clams.ai/llava-captioner/v1.2-18-g965b5d1`
#### Configuration
```json
{
  "frameInterval": 30,
  "defaultPrompt": "",
  "promptMap": [
    "chyron:[INST] <image> You are an expert assistant for video analysis. Your task is to transcribe the text from the chyron (the graphical overlay in the lower-third of the screen).\n\nFollow these rules precisely:\n1.  **Focus Area:** Only transcribe text from the chyron graphic at the bottom of the image. Completely ignore any text in the top half of the frame.\n2.  **Content:** Transcribe the text verbatim, including all characters, symbols, and numbers. Preserve the original line breaks and spacing. Text within a logo should be transcribed only if the logo is an integral part of the chyron graphic itself.\n3.  **Exclusions:** Do not transcribe watermarks, standalone channel logos, or any text that is part of the background video scene (e.g., text on signs, buildings, or clothing).\n4.  **Special Character:** For the Hawaiian \u02bbokina character, use the backtick character (`).\n\nProvide only the transcribed text. [/INST]\n"
  ],
  "config": "config/hi-chy-revised-3.yaml",
  "batch_size": 1,
  "num_beams": 3,
  "pretty": false
}
```
#### Profiling
```json
{
  "avgRunningTimeMS": null,
  "minRunningTimeMS": null,
  "maxRunningTimeMS": null,
  "stdevRunningTimeMS": null
}
```
### App: `http://apps.clams.ai/swt-detection/v7.4`
#### Configuration
```json
{
  "useClassifier": true,
  "tpModelName": "convnext_small",
  "tpUsePosModel": true,
  "tpStartAt": 0,
  "tpStopAt": 9000000,
  "tpSampleRate": 125,
  "useStitcher": true,
  "tfMinTPScore": 0.05,
  "tfMinTFScore": 0.2,
  "tfMinTFDuration": 1900,
  "tfAllowOverlap": false,
  "tfDynamicSceneLabels": [
    "credit",
    "credits"
  ],
  "tfLabelMap": {
    "I": "chyron",
    "Y": "chyron",
    "N": "chyron"
  },
  "tfLabelMapPreset": "nopreset",
  "pretty": true,
  "runningTime": false,
  "hwFetch": false
}
```
#### Profiling
```json
{
  "avgRunningTimeMS": null,
  "minRunningTimeMS": null,
  "maxRunningTimeMS": null,
  "stdevRunningTimeMS": null
}
```

## Raw Results
```
GUID,mean-CER-cased,mean-CER-uncased,gold-frames,pred-frames,matched-frames,status
cpb-aacip-058a21352e3,0.39237342261559965,0.08794659051718902,28,40,28,ok
cpb-aacip-225-0000006t,0.4235294117647058,0.11102941176470589,4,5,4,ok
cpb-aacip-225-01pg4ftd,0.4654322786128359,0.06114709170084632,35,41,35,ok
cpb-aacip-225-02q5746p,0.02857142857142857,0.02857142857142857,1,3,1,ok
cpb-aacip-225-04dnckn6,0.3799313402183897,0.04001980537456058,13,24,13,ok
cpb-aacip-225-06g1jxmr,0.37326273535150944,0.11891512562943851,24,25,24,ok
cpb-aacip-225-07gqnm4b,0.09090909090909091,0.030303030303030304,1,2,1,ok
cpb-aacip-225-085hqd9p,0.4630062435419977,0.07264081926691843,28,33,28,ok
cpb-aacip-225-08v9s5s9,0.37503643211363796,0.15033544274353097,24,27,24,ok
cpb-aacip-225-10wpzhs0,0.441227903775613,0.06366499333772803,15,18,15,ok
cpb-aacip-225-12z34w2c,0.2429919789650491,0.2429919789650491,13,24,13,ok
cpb-aacip-225-12z34wcw,0.3284932489824308,0.07270304789788672,27,31,27,ok
cpb-aacip-225-16c2fsn4,0.41304347826086957,0.06521739130434782,2,3,2,ok
cpb-aacip-225-16pzgpgh,0.41304347826086957,0.06521739130434782,2,3,2,ok
cpb-aacip-225-20ftth6f,0.5106423449210924,0.07100536012024694,29,33,29,ok
cpb-aacip-225-22v41rbt,0.40476190476190477,0.044217687074829926,2,2,2,ok
cpb-aacip-225-2683bp5b,0.28818527963264806,0.12017828662565504,14,20,14,ok
cpb-aacip-225-300zpg5s,0.264754556615115,0.060937722864070745,14,19,14,ok
cpb-aacip-225-311ns4wm,0.17574541686383793,0.16156579166447588,64,69,64,ok
cpb-aacip-225-311ns516,0.4829312486611147,0.06766611017757565,18,25,18,ok
cpb-aacip-225-31qftxh5,0.37078044026054297,0.05718394903247278,6,9,6,ok
cpb-aacip-225-34sj3z70,0.22328524651701295,0.04298789519267515,23,27,23,ok
cpb-aacip-225-35t76n5v,0.3391988355286895,0.11460219796389054,17,21,17,ok
cpb-aacip-225-37vmd00k,0.017772108843537415,0.017772108843537415,6,7,6,ok
cpb-aacip-225-37vmd093,0.3201946504924452,0.04468332133946894,40,43,40,ok
cpb-aacip-225-418kpws1,0.33237093898858605,0.09988841101733627,14,16,14,ok
cpb-aacip-225-41mgqsz7,0.4014169411682276,0.08841170740827688,11,13,11,ok
cpb-aacip-225-44bnzxh7,0.45342845095309486,0.14540846764117937,20,22,20,ok
cpb-aacip-225-45q83h0w,0.5084680731375741,0.14787510929668984,7,8,7,ok
cpb-aacip-225-46qz65g2,0.4035947316565944,0.092610251473638,37,50,37,ok
cpb-aacip-225-48sbchm7,0.3093195266272189,0.12898703860242322,13,17,13,ok
cpb-aacip-225-49t1g691,0.059470859738716894,0.059470859738716894,14,14,14,ok
cpb-aacip-225-51vdnjgb,0.5099410549988214,0.027252495994472895,15,22,15,ok
cpb-aacip-225-5269pfd1,0.32636940775396867,0.1370273158821306,83,97,83,ok
cpb-aacip-225-58pc8cvz,0.33118188305385887,0.0845166964326858,17,20,17,ok
cpb-aacip-225-59c5b5gq,0.29119784170329743,0.07724914420196832,11,17,11,ok
cpb-aacip-225-62s4n305,0.5035502383065162,0.08396901035252421,25,27,25,ok
cpb-aacip-225-62s4n31w,0.3490473100476174,0.12163593463696475,97,109,97,ok
cpb-aacip-225-65h9w6jg,0.15183675821973694,0.15183675821973694,7,8,7,ok
cpb-aacip-225-65v6x41w,0.1829806304017728,0.10106672005648988,18,26,18,ok
cpb-aacip-225-676t1pd0,0.5218166988559075,0.07144018308771778,24,29,24,ok
cpb-aacip-225-687h4bv1,0.4394530785999661,0.08726108619948969,34,40,34,ok
cpb-aacip-225-687h4bwr,0.20643254762691546,0.043823839894426835,12,15,12,ok
cpb-aacip-225-69z08szb,0.5188766788766789,0.053315018315018316,5,5,5,ok
cpb-aacip-225-69z08t1g,0.35906043704031315,0.14027388733271084,9,13,9,ok
cpb-aacip-225-720cg5db,0.34422473408091514,0.05013862010316038,15,25,15,ok
cpb-aacip-225-72p5hz3b,0.4198300872492611,0.07219024604741453,17,23,17,ok
cpb-aacip-225-73pvmmnz,0.38876895160247954,0.08135685426757472,24,25,24,ok
cpb-aacip-225-752fr61c,0.5543679219904474,0.04955278916268035,29,31,29,ok
cpb-aacip-225-773txjbk,0.5164927993590335,0.04607556669885481,33,38,33,ok
cpb-aacip-225-77fqzf2c,0.3781721721032621,0.03603636430074985,15,24,15,ok
cpb-aacip-225-79v15nz0,0.3370605900017665,0.3370605900017665,5,11,5,ok
cpb-aacip-225-805x6k1p,0.1720041862899006,0.1720041862899006,35,42,35,ok
cpb-aacip-225-83xsjcgk,0.4494567365139401,0.05582796246720934,13,26,13,ok
cpb-aacip-225-881jx2zw,0.37978418941846187,0.10384328894925948,6,6,6,ok
cpb-aacip-225-88cfz00w,0.3175876389019081,0.10560130425260829,37,39,37,ok
cpb-aacip-225-89280rcv,0.4100020513494083,0.06324478072309678,19,25,19,ok
cpb-aacip-225-902z3dxg,0.30714285714285716,0.021428571428571425,6,8,6,ok
cpb-aacip-225-902z3f8d,0.4107551487414187,0.2133867276887872,2,2,2,ok
cpb-aacip-225-90dv49tw,0.42857142857142855,0.09523809523809523,1,2,1,ok
cpb-aacip-225-913n63kj,0.16796875,0.153125,32,35,32,ok
cpb-aacip-225-91sf7w98,0.031818181818181815,0.031818181818181815,2,7,2,ok
cpb-aacip-225-93gxdbd6,0.3023481885800727,0.04043297014311507,9,10,9,ok
cpb-aacip-225-93gxdbgn,0.41064344899354344,0.07377336331037594,22,29,22,ok
cpb-aacip-225-956djsw1,0.5159790916536852,0.07781565124972961,31,36,31,ok
cpb-aacip-225-988gttgb,0.47134992458521874,0.05334276018099547,10,15,10,ok
cpb-aacip-225-988gttpp,0.2998777917735326,0.045866257058921375,22,29,22,ok
cpb-aacip-225-99n2zd03,0.5034324942791762,0.13119755911517925,3,3,3,ok
cpb-aacip-2f864418e19,0.3870203465497411,0.1477770792152517,78,94,78,ok
cpb-aacip-46e8446d567,0.26848728428944135,0.03524747977309487,18,18,18,ok
cpb-aacip-5e99ee61039,0.3885265528763693,0.17429458225142794,18,18,18,ok
cpb-aacip-c361a8d7683,0.33754719279015954,0.15207100231396906,5,5,5,ok
cpb-aacip-225-0322813n,0.4573661106261004,0.04187809013399647,7,9,7,ok
cpb-aacip-225-05fbg826,0.5468972063866626,0.0856052699282444,5,11,5,ok
cpb-aacip-225-05s7h4rk,0.3930387205387206,0.035294612794612795,4,10,4,ok
cpb-aacip-225-07tmpgw5,0.2656136528685548,0.039529279725358156,3,7,3,ok
cpb-aacip-225-09j3tzbz,0.3895643464106059,0.07461326121243761,7,10,7,ok
cpb-aacip-225-106wwr7x,0.03125,0.03125,1,2,1,ok
cpb-aacip-225-117m0dnv,0.32624754437104075,0.07990818175260837,3,7,3,ok
cpb-aacip-225-13mw6nw6,0.6917110550415849,0.15324502382954863,3,7,3,ok
cpb-aacip-225-15bcc3x8,0.6525735294117647,0.05827886710239651,4,8,4,ok
cpb-aacip-225-17crjg75,0.4264351851851852,0.18893518518518518,4,8,4,ok
cpb-aacip-225-182jm7v7,0.3875608137992039,0.03110148365566322,4,6,4,ok
cpb-aacip-225-20sqvcsn,0.28076923076923077,0.08846153846153847,8,8,8,ok
cpb-aacip-225-21tdz2bj,0.4095643939393939,0.030776515151515152,2,7,2,ok
cpb-aacip-225-2259zz64,0.7027287391921538,0.035753323009420565,4,8,4,ok
cpb-aacip-225-22h70v35,0.5254270186335404,0.02699579831932773,4,7,4,ok
cpb-aacip-225-23612mxk,0.570252047603964,0.0984776837564294,5,11,5,ok
cpb-aacip-225-24wh7333,0.2738731856378915,0.02784143960614549,3,7,3,ok
cpb-aacip-225-257d801s,0.20107158922948398,0.09862798020692758,12,12,12,ok
cpb-aacip-225-257d802h,0.4238648386120116,0.38161131748525107,12,12,12,ok
cpb-aacip-225-27mpg72s,0.09470395060073662,0.06323541913220515,13,13,13,ok
cpb-aacip-225-27zkh3tm,0.1190236526758266,0.037205470857644765,5,5,5,ok
cpb-aacip-225-30bvqbsq,0.5363535339691374,0.055798579848520054,37,37,37,ok
cpb-aacip-225-311ns4q0,0.532051282051282,0.08173076923076923,2,11,2,ok
cpb-aacip-225-31cjt1d2,0.43044332210998876,0.035072951739618406,3,5,3,ok
cpb-aacip-225-3331zgtf,0.6564465408805031,0.049855870020964366,4,9,4,ok
cpb-aacip-225-354f4tzn,0.32611757728519536,0.04131271086535288,4,8,4,ok
cpb-aacip-225-36tx99dz,0.2144570417875503,0.06328892451773808,3,8,3,ok
cpb-aacip-225-38w9gnfz,0.2547207549105082,0.035955690035386435,5,11,5,ok
cpb-aacip-225-407wm6z0,0.37518388830162086,0.06743195031712473,4,5,4,ok
cpb-aacip-225-4298sk4k,0.36783033033033036,0.07239886945769299,5,11,5,ok
cpb-aacip-225-47rn8tt8,0.03571428571428571,0.03571428571428571,1,5,1,ok
cpb-aacip-225-50tqjvnn,0.47152777777777777,0.034348290598290594,3,6,3,ok
cpb-aacip-225-50tqjvpc,0.7169220945083015,0.04112388250319284,3,10,3,ok
cpb-aacip-225-51hhmnck,0.7300311791383219,0.05055272108843537,3,15,3,ok
cpb-aacip-225-51vdnj5t,0.35114724796487345,0.05819539157972451,5,10,5,ok
cpb-aacip-225-5370s3m0,0.7782738095238095,0.05654761904761904,2,7,2,ok
cpb-aacip-225-53wstwhr,0.31396825396825395,0.03107376283846872,3,12,3,ok
cpb-aacip-225-54kkwnxg,0.2742681891618062,0.05125003422875763,3,4,3,ok
cpb-aacip-225-54xgxjx2,0.46433262246726487,0.045509531501817614,6,12,6,ok
cpb-aacip-225-55z617mg,0.2596903199343724,0.03286480199134617,4,11,4,ok
cpb-aacip-225-59c5b58c,0.3057649548503207,0.04093915966738266,6,11,6,ok
cpb-aacip-225-60qrfqn9,0.7092151675485008,0.038635361552028215,3,7,3,ok
cpb-aacip-225-6341nznq,0.29588351727704715,0.036596256693910235,9,9,9,ok
cpb-aacip-225-6341nzq5,0.2637958532695375,0.03572567783094099,2,6,2,ok
cpb-aacip-225-644qrn7r,0.5363636363636364,0.21636363636363637,2,4,2,ok
cpb-aacip-225-676t1p11,0.7377049180327869,0.03278688524590164,1,10,1,ok
cpb-aacip-225-676t1p2r,0.701984126984127,0.04439153439153439,4,5,4,ok
cpb-aacip-225-67jq2jv9,0.28275231753492625,0.043621882752317535,3,9,3,ok
cpb-aacip-225-67wm3fvw,0.5681839402427638,0.13048552754435108,5,9,5,ok
cpb-aacip-225-68kd57gn,0.41379310344827586,0.034482758620689655,1,7,1,ok
cpb-aacip-225-69m37x2m,0.6278516057585826,0.03428694475206103,3,5,3,ok
cpb-aacip-225-720cg560,0.413961038961039,0.030844155844155844,2,5,2,ok
cpb-aacip-225-720cg58f,0.8,0.03636363636363636,1,7,1,ok
cpb-aacip-225-72p5hxtv,0.3690188811822839,0.04756845278571105,4,12,4,ok
cpb-aacip-225-73pvmmc5,0.5325396825396825,0.06587301587301587,3,5,3,ok
cpb-aacip-225-74cnpd4t,0.2789405188598737,0.05750234681686294,4,8,4,ok
cpb-aacip-225-75r7szj2,0.41346153846153844,0.038461538461538464,2,11,2,ok
cpb-aacip-225-7634tvj6,0.7709183473718356,0.04006404018031925,6,10,6,ok
cpb-aacip-225-76rxwn5t,0.208375104427736,0.036152882205513784,4,9,4,ok
cpb-aacip-225-784j16nb,0.3531024531024531,0.061435786435786434,3,9,3,ok
cpb-aacip-225-784j16p2,0.7552083333333333,0.08333333333333333,2,6,2,ok
cpb-aacip-225-79h44s0t,0.37212103333877783,0.04155952465525578,6,9,6,ok
cpb-aacip-225-80vq8bj1,0.05263157894736842,0.05263157894736842,1,7,1,ok
cpb-aacip-225-81jhb4c4,0.4496624968323082,0.033335637109222015,3,8,3,ok
cpb-aacip-225-83kwhghq,0.4053928866832093,0.04856492969396196,4,8,4,ok
cpb-aacip-225-83xsjc9z,0.2113127035002035,0.054169846357346355,4,8,4,ok
cpb-aacip-225-83xsjcbp,0.05,0.05,1,3,1,ok
cpb-aacip-225-848pk819,0.5517719680464779,0.05640522875816994,18,18,18,ok
cpb-aacip-225-848pk821,0.4022644022644023,0.1578733766233766,4,12,4,ok
cpb-aacip-225-84zgn1v5,0.7053077641312936,0.058105293399411055,3,11,3,ok
cpb-aacip-225-86b2rm9c,0.5454524340393906,0.03786762754154058,4,8,4,ok
cpb-aacip-225-88cfxzgp,0.13377659574468084,0.04627659574468085,2,5,2,ok
cpb-aacip-225-89r22hxx,0.4685425685425686,0.04213564213564214,3,5,3,ok
cpb-aacip-225-913n63bg,0.7166666666666667,0.0375,2,7,2,ok
cpb-aacip-225-92t4bjr9,0.2879863680834907,0.07927226490494109,11,14,11,ok
cpb-aacip-225-92t4bjs1,0.7745061132561133,0.03529890604890605,5,10,5,ok
cpb-aacip-225-945qg46k,0.36121840856417614,0.1091858882389729,3,8,3,ok
cpb-aacip-225-945qg479,0.4779411764705882,0.15849673202614378,2,7,2,ok
cpb-aacip-225-945qg481,0.36318231576852267,0.03477509080957357,4,9,4,ok
cpb-aacip-225-94vhhwww,0.6805962854349951,0.27423427826653635,3,13,3,ok
cpb-aacip-225-95j9kphn,0.610014033680834,0.051579345985921767,4,8,4,ok
cpb-aacip-225-95w6mkcb,0.44705799549549546,0.07445101351351352,4,11,4,ok
cpb-aacip-225-9673nggn,0.2542290742755139,0.04895304817905437,4,11,4,ok
cpb-aacip-225-977sr4x3,0.13641971664698938,0.05629673356946085,11,11,11,ok
cpb-aacip-225-977sr507,0.10998193315266487,0.04516711833785004,3,8,3,ok
cpb-aacip-225-977sr51z,0.31343577620173363,0.03486997635933806,3,9,3,ok
Average,0.39093321223380095,0.07677306720738514,1825,2512,1825,158 of 158 ok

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
      <td>cpb-aacip-058a21352e3 (28 rows)</td>
      <td>1235269</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-058a21352e3 (28 rows)</td>
      <td>1260527</td>
      <td>GOVERNOR JOHN WAIHEE</td>
      <td>GOVERNOR JOHN WAIHEE</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-058a21352e3 (28 rows)</td>
      <td>1307908</td>
      <td>REP. BRIAN TANIGUCHI (D)<br><br>Chairman - House Committee<br><br>on Higher Education</td>
      <td>REP. BRIAN TANIGUCHI (D)<br>Chairman - House Committee on Higher Education</td>
      <td>0.041096</td>
      <td>0.041096</td>
    </tr>
    <tr>
      <td>cpb-aacip-058a21352e3 (28 rows)</td>
      <td>1441008</td>
      <td>REP. BRIAN TANIGUCHI (D)<br><br>Chairman - House Committee<br><br>on Higher Education</td>
      <td>REP. BRIAN TANIGUCHI (D)<br>Chairman - House Committee on Higher Education</td>
      <td>0.041096</td>
      <td>0.041096</td>
    </tr>
    <tr>
      <td>cpb-aacip-058a21352e3 (28 rows)</td>
      <td>1480380</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-058a21352e3 (28 rows)</td>
      <td>2417017</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-058a21352e3 (28 rows)</td>
      <td>2454021</td>
      <td>DAVID YOUNT<br><br>V.P., Research & Graduate Ed.<br><br>University of Hawaii</td>
      <td>DAVID YOUNT<br>VP, RESEARCH & GRADUATE ED.<br>UNIVERSITY OF HAWAII</td>
      <td>0.546875</td>
      <td>0.062500</td>
    </tr>
    <tr>
      <td>cpb-aacip-058a21352e3 (28 rows)</td>
      <td>2472639</td>
      <td>DAVID MORRISON<br><br>Chair., U.H.<br><br>Committee on Space Research</td>
      <td>DAVID MORRISON<br>Chair, U.H.<br>Committee on Space Research</td>
      <td>0.052632</td>
      <td>0.052632</td>
    </tr>
    <tr>
      <td>cpb-aacip-058a21352e3 (28 rows)</td>
      <td>2490390</td>
      <td>ROGER ULVELING<br><br>Dir., Dept. of Business<br><br>and Economic Development</td>
      <td>ROGER ULVELING<br>DIR, DEPT. OF BUSINESS<br>AND ECONOMIC DEVELOPMENT</td>
      <td>0.569231</td>
      <td>0.046154</td>
    </tr>
    <tr>
      <td>cpb-aacip-058a21352e3 (28 rows)</td>
      <td>2529530</td>
      <td>MOANIKEALA AKAKA<br><br>Trustee<br><br>Office of Hawaiian Affairs</td>
      <td>MOANIKEALA AKAKA<br>TRUSTEE<br>OFFICE OF HAWAIIAN AFFAIRS</td>
      <td>0.528302</td>
      <td>0.037736</td>
    </tr>
    <tr>
      <td>cpb-aacip-058a21352e3 (28 rows)</td>
      <td>2549650</td>
      <td>CARLOTTA KAILIAWA<br><br>Big Island Resident</td>
      <td>CARLOTTA KAILIWA<br>BIG ISLAND RESIDENT</td>
      <td>0.421053</td>
      <td>0.052632</td>
    </tr>
    <tr>
      <td>cpb-aacip-058a21352e3 (28 rows)</td>
      <td>2566533</td>
      <td>LINDA LYERLY<br><br>Citizen Action Group</td>
      <td>LINDA LYERLY<br>CITIZEN ACTION GROUP</td>
      <td>0.470588</td>
      <td>0.029412</td>
    </tr>
    <tr>
      <td>cpb-aacip-058a21352e3 (28 rows)</td>
      <td>2610878</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-058a21352e3 (28 rows)</td>
      <td>2665899</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-058a21352e3 (28 rows)</td>
      <td>2684251</td>
      <td>REP. WAYNE METCALF (D)<br><br>Chair, House Judiciary Committee</td>
      <td>```<br>REP WAYNE METCALF (D)<br>Chair, House Judiciary Committee<br>```</td>
      <td>0.178571</td>
      <td>0.178571</td>
    </tr>
    <tr>
      <td>cpb-aacip-058a21352e3 (28 rows)</td>
      <td>2741642</td>
      <td>REP. WAYNE METCALF (D)<br><br>Chair, House Judiciary Committee</td>
      <td>REP WAYNE METCALF (D)<br>Chair, House Judiciary Committee</td>
      <td>0.035714</td>
      <td>0.035714</td>
    </tr>
    <tr>
      <td>cpb-aacip-058a21352e3 (28 rows)</td>
      <td>2759893</td>
      <td>MAHEALANI ING<br><br>Executive Director<br><br>Native Hawaiian Legal Corp.</td>
      <td>MAHEALANI ING<br>EXECUTIVE DIRECTOR<br>NATIVE HAWAIIAN LEGAL CORP.</td>
      <td>0.580645</td>
      <td>0.032258</td>
    </tr>
    <tr>
      <td>cpb-aacip-058a21352e3 (28 rows)</td>
      <td>2845379</td>
      <td>REP. WAYNE METCALF (D)<br><br>Chair, House Judiciary Committee</td>
      <td>```<br>REP WAYNE METCALF (D)<br>Chair, House Judiciary Committee<br>```</td>
      <td>0.178571</td>
      <td>0.178571</td>
    </tr>
    <tr>
      <td>cpb-aacip-058a21352e3 (28 rows)</td>
      <td>2946280</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-058a21352e3 (28 rows)</td>
      <td>3019019</td>
      <td>REP. WHITNEY ANDERSON (R)</td>
      <td>```<br>REP WHITNEY ANDERSON (R)<br>```</td>
      <td>0.360000</td>
      <td>0.360000</td>
    </tr>
    <tr>
      <td>cpb-aacip-058a21352e3 (28 rows)</td>
      <td>3037404</td>
      <td>VANESSA CHONG<br><br>Executive Director<br><br>ACLU</td>
      <td>VANESSA CHONG<br>EXECUTIVE DIRECTOR<br>ACLU</td>
      <td>0.435897</td>
      <td>0.051282</td>
    </tr>
    <tr>
      <td>cpb-aacip-058a21352e3 (28 rows)</td>
      <td>3107007</td>
      <td>REP. WHITNEY ANDERSON (R)</td>
      <td>```<br>REP WHITNEY ANDERSON (R)<br>```</td>
      <td>0.360000</td>
      <td>0.360000</td>
    </tr>
    <tr>
      <td>cpb-aacip-058a21352e3 (28 rows)</td>
      <td>3122656</td>
      <td>REP. JOAN HAYES (D)</td>
      <td>```<br>REP JOAN HAYES (D)<br>```</td>
      <td>0.473684</td>
      <td>0.473684</td>
    </tr>
    <tr>
      <td>cpb-aacip-058a21352e3 (28 rows)</td>
      <td>3228028</td>
      <td>REP. CALVIN SAY (D)<br><br>Vice Chair, House Committee<br><br>on Higher Education & the Arts</td>
      <td>REP. CALVIN SAY (D)<br>VICE CHAIR, HOUSE COMMITTEE ON HIGHER EDUCATION & THE ARTS</td>
      <td>0.537500</td>
      <td>0.037500</td>
    </tr>
    <tr>
      <td>cpb-aacip-058a21352e3 (28 rows)</td>
      <td>3254655</td>
      <td>BRUCE CARLSON<br><br>Acting Director<br><br>Waikiki Aquarium</td>
      <td>BRUCE CARLSON<br>ACTING DIRECTOR<br>WAIKI AQUARIUM</td>
      <td>0.562500</td>
      <td>0.083333</td>
    </tr>
    <tr>
      <td>cpb-aacip-058a21352e3 (28 rows)</td>
      <td>3329530</td>
      <td>BRUCE CARLSON<br><br>Acting Director<br><br>Waikiki Aquarium</td>
      <td>BRUCE CARLSON<br>ACTING DIRECTOR<br>WAIKI AQUARIUM</td>
      <td>0.562500</td>
      <td>0.083333</td>
    </tr>
    <tr>
      <td>cpb-aacip-058a21352e3 (28 rows)</td>
      <td>3359893</td>
      <td>REP. CALVIN SAY (D)<br><br>Vice Chair, House Committee<br><br>on Higher Education & the Arts</td>
      <td>REP CALVIN SAY (D)<br>VICE CHAIR, HOUSE COMMITTEE ON HIGHER EDUCATION & THE ARTS</td>
      <td>0.550000</td>
      <td>0.050000</td>
    </tr>
    <tr>
      <td>cpb-aacip-058a21352e3 (28 rows)</td>
      <td>3375142</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-0000006t (4 rows)</td>
      <td>923390</td>
      <td>KAUPENA WONG</td>
      <td>KAUPENA WONG</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-0000006t (4 rows)</td>
      <td>2383650</td>
      <td>JACK K. SUWA<br><br>State Representative</td>
      <td>```<br>JACK K. JUWA<br>STATE REPRESENTATIVE<br>```</td>
      <td>0.794118</td>
      <td>0.294118</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-0000006t (4 rows)</td>
      <td>3134501</td>
      <td>JAMES H. WAKATSUKI<br><br>Speaker of the House</td>
      <td>JAMES WALATSUKI<br>SPEAKER OF THE HOUSE</td>
      <td>0.500000</td>
      <td>0.125000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-0000006t (4 rows)</td>
      <td>3515282</td>
      <td>JAMES H. WAKATSUKI<br><br>Speaker of the House</td>
      <td>JAMES H. WAKATSUKI<br>SPEAKER OF THE HOUSE</td>
      <td>0.400000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-01pg4ftd (35 rows)</td>
      <td>224758</td>
      <td>RENE MANSHO (D)<br><br>Honolulu City Council</td>
      <td>RENE MANSHO (D)<br>HONOLULU CITY COUNCIL</td>
      <td>0.447368</td>
      <td>0.026316</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-01pg4ftd (35 rows)</td>
      <td>264264</td>
      <td>KELLY DEAN<br><br>Hawaii Public Television</td>
      <td>KELLY DEAN<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.555556</td>
      <td>0.027778</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-01pg4ftd (35 rows)</td>
      <td>275876</td>
      <td>HANNIBAL TAVARES (R)<br><br>Maui Mayor</td>
      <td>HANNIBAL TAVARES (R)<br>MAUI MAYOR</td>
      <td>0.250000</td>
      <td>0.031250</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-01pg4ftd (35 rows)</td>
      <td>325392</td>
      <td>HANNIBAL TAVARES (R)<br><br>Maui Mayor</td>
      <td>HANNIBAL TAVARES (R)<br>MAUI MAYOR</td>
      <td>0.250000</td>
      <td>0.031250</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-01pg4ftd (35 rows)</td>
      <td>365399</td>
      <td>REP. TOM OKAMURA (D)<br><br>House Majority Leader</td>
      <td>REP. TOM OKAMURA (D)<br>HOUSE MAJORITY LEADER</td>
      <td>0.395349</td>
      <td>0.023256</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-01pg4ftd (35 rows)</td>
      <td>385519</td>
      <td>SEN. MARY GEORGE (R)<br><br>Senate Minority Leader</td>
      <td>SEN. MARY GEORGE (R)<br>SENATE MINORITY LEADER</td>
      <td>0.409091</td>
      <td>0.022727</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-01pg4ftd (35 rows)</td>
      <td>420020</td>
      <td>REP. JOE SOUKI (D)<br><br>House Finance Chairman</td>
      <td>REP. JOE SOUKI (D)<br>HOUSE FINANCE CHAIRMAN</td>
      <td>0.428571</td>
      <td>0.023810</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-01pg4ftd (35 rows)</td>
      <td>435269</td>
      <td>SAM SLOM<br><br>Small Business Hawaii</td>
      <td>SAM SLOM<br>SMALL BUSINESS HAWAII</td>
      <td>0.548387</td>
      <td>0.032258</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-01pg4ftd (35 rows)</td>
      <td>469136</td>
      <td>REP. JOE SOUKI (D)<br><br>House Finance Chairman</td>
      <td>REP. JOE SOUKI (D)<br>HOUSE FINANCE CHAIRMAN</td>
      <td>0.428571</td>
      <td>0.023810</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-01pg4ftd (35 rows)</td>
      <td>528028</td>
      <td>PATSY T. MINK<br><br>Former Honolulu<br><br>City Council Chair</td>
      <td>PATSY T. MINK<br>FORMER HONOLU CITY COUNCIL CHAIR</td>
      <td>0.560000</td>
      <td>0.100000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-01pg4ftd (35 rows)</td>
      <td>576877</td>
      <td>LOWELL KALAPA<br><br>Tax Foundation of Hawaii</td>
      <td>LOWELL KALAPA<br>TAX FOUNDATION OF HAWAII</td>
      <td>0.487179</td>
      <td>0.025641</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-01pg4ftd (35 rows)</td>
      <td>659526</td>
      <td>LOWELL KALAPA<br><br>Tax Foundation of Hawaii</td>
      <td>LOWELL KALAPA<br>TAX FOUNDATION OF HAWAII</td>
      <td>0.487179</td>
      <td>0.025641</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-01pg4ftd (35 rows)</td>
      <td>720020</td>
      <td>PATSY T. MINK<br><br>Former Honolulu<br><br>City Council Chair</td>
      <td>PATSY T. MINK<br>FORMER HONOLU CITY COUNCIL GHAIR</td>
      <td>0.580000</td>
      <td>0.120000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-01pg4ftd (35 rows)</td>
      <td>872406</td>
      <td>LOWELL KALAPA<br><br>Tax Foundation of Hawaii</td>
      <td>LOWELL KALAPA<br>TAX FOUNDATION OF HAWAII</td>
      <td>0.487179</td>
      <td>0.025641</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-01pg4ftd (35 rows)</td>
      <td>922523</td>
      <td>PATSY T. MINK<br><br>Former Honolulu<br><br>City Council Chair</td>
      <td>PATSY T. MINK<br>FORMER HONOLU CITY COUNCIL CHAIR</td>
      <td>0.560000</td>
      <td>0.100000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-01pg4ftd (35 rows)</td>
      <td>1062529</td>
      <td>EVIE BENET<br><br>Hawaii Right To Life</td>
      <td>EVIE BENET<br>HAWAII RIGHT TO LIFE</td>
      <td>0.437500</td>
      <td>0.031250</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-01pg4ftd (35 rows)</td>
      <td>1075008</td>
      <td>SEN. MARY-JANE McMURDO<br><br>(D) Moiliili-Waikiki</td>
      <td>SEN. MARY-JANE MCMURDO<br>(D) MOILII-WAIKI</td>
      <td>0.340909</td>
      <td>0.113636</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-01pg4ftd (35 rows)</td>
      <td>1092259</td>
      <td>VERA BENEDEK<br><br>Hawaii Public Television</td>
      <td>VERA BENEDEK<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.526316</td>
      <td>0.026316</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-01pg4ftd (35 rows)</td>
      <td>1117885</td>
      <td>ROGER STENSON<br><br>Hawaii Right to Life</td>
      <td>ROGER STENSEN<br>HAWAII RIGHT TO LIFE</td>
      <td>0.457143</td>
      <td>0.057143</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-01pg4ftd (35 rows)</td>
      <td>1158525</td>
      <td>SEN. ANN KOBAYASHI (D)<br><br>Manoa-Makiki</td>
      <td>FILE<br>SEN. ANN KOBAYASHI (D)<br>MANOA-MAKIKI</td>
      <td>0.416667</td>
      <td>0.166667</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-01pg4ftd (35 rows)</td>
      <td>1172406</td>
      <td>REP. ED BYBEE (D)<br><br>Makapuu-Kailua</td>
      <td>```<br>REP. ED BYBEE (D)<br>MAKAPUU-KAILUA<br>```</td>
      <td>0.606061</td>
      <td>0.272727</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-01pg4ftd (35 rows)</td>
      <td>1186153</td>
      <td>REV. JOAN ISHIBASHI<br><br>Religious Coalition<br><br>for Abortion Rights</td>
      <td>REV. JOAN ISHIBASHI<br>RELIGIOUS COALITION FOR ABORTION RIGHTS</td>
      <td>0.557377</td>
      <td>0.049180</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-01pg4ftd (35 rows)</td>
      <td>1195262</td>
      <td>ROGER STENSON<br><br>Hawaii Right to Life</td>
      <td>ROGER STENSEN<br>HAWAII RIGHT TO LIFE</td>
      <td>0.457143</td>
      <td>0.057143</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-01pg4ftd (35 rows)</td>
      <td>1224525</td>
      <td>JUDY SOBIN<br><br>Hawaii Women's<br><br>Political Caucus</td>
      <td>JUDY SOBIN<br>HAWAII WOMEN'S POLITICAL CAUCUS</td>
      <td>0.590909</td>
      <td>0.068182</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-01pg4ftd (35 rows)</td>
      <td>1249883</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Edition</td>
      <td>LYNETTE LO TOM HAWAII EDITION</td>
      <td>0.433333</td>
      <td>0.066667</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-01pg4ftd (35 rows)</td>
      <td>1322523</td>
      <td>RUSS DONDANVILLE<br><br>Alaeloa Homeowner</td>
      <td>RUSS DONDANVILLE<br>ALAEOLA HOMEOWNER</td>
      <td>0.428571</td>
      <td>0.085714</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-01pg4ftd (35 rows)</td>
      <td>1332032</td>
      <td>ELEANOR DONDANVILLE<br><br>Alaeloa Homeowner</td>
      <td>ELEANOR DONDANVILLE<br>ALAEOLA HOMEOWNER</td>
      <td>0.394737</td>
      <td>0.078947</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-01pg4ftd (35 rows)</td>
      <td>1384518</td>
      <td>MAGGIE FLEMING<br><br>Alaeloa Landowner</td>
      <td>MAGGIE FLEMING<br>ALAEOLA LANDOWNER</td>
      <td>0.454545</td>
      <td>0.090909</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-01pg4ftd (35 rows)</td>
      <td>1403003</td>
      <td>KELLY DEAN<br><br>Hawaii Public Television</td>
      <td>KELLY DEAN<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.555556</td>
      <td>0.027778</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-01pg4ftd (35 rows)</td>
      <td>1415883</td>
      <td>BRUCE STARK<br><br>Developer</td>
      <td>BRUCE STARK<br>DEVELOPER</td>
      <td>0.409091</td>
      <td>0.045455</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-01pg4ftd (35 rows)</td>
      <td>1441008</td>
      <td>LOUISA SHELTON<br><br>Alaeloa Landowner</td>
      <td>LOUISA SHELTON<br>ALAEOLA LANDOWNER</td>
      <td>0.454545</td>
      <td>0.090909</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-01pg4ftd (35 rows)</td>
      <td>1470270</td>
      <td>REP. JOAN HAYES (D)<br><br>House Housing Chairman</td>
      <td>REP. JOAN HAYES (D)<br>HOUSE HOUSING CHAIRMAN</td>
      <td>0.418605</td>
      <td>0.023256</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-01pg4ftd (35 rows)</td>
      <td>1511879</td>
      <td>BETTYE JO HARRIS<br><br>Executive Director<br><br>Hina Mauka</td>
      <td>BETTYE JO HARRIS<br>EXECUTIVE DIRECTOR<br>HINA MAUKA</td>
      <td>0.500000</td>
      <td>0.041667</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-01pg4ftd (35 rows)</td>
      <td>1574274</td>
      <td>RICHARD BORRECA<br><br>Honolulu Star-Bulletin</td>
      <td>RICHARD BORRECA<br>HONOLU STAR-BULLETIN</td>
      <td>0.461538</td>
      <td>0.076923</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-01pg4ftd (35 rows)</td>
      <td>1642142</td>
      <td>JERRY BURRIS<br><br>Honolulu Advertiser</td>
      <td>JERRY BURRIS<br>HONOLULU ADVERTISER</td>
      <td>0.515152</td>
      <td>0.030303</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-02q5746p (1 rows)</td>
      <td>2495395</td>
      <td>JOHN WAIHEE<br><br>DELEGATE, DISTRICT 17B</td>
      <td>JOHN WAIHEE<br>DELEGATE, DISTRICT 17B</td>
      <td>0.028571</td>
      <td>0.028571</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-04dnckn6 (13 rows)</td>
      <td>605138</td>
      <td>NORMAN MIZUGUCHI (D)<br><br>Senate President</td>
      <td>NORMAN MIZUGUCHI (D)<br>SENATE PRESIDENT</td>
      <td>0.368421</td>
      <td>0.026316</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-04dnckn6 (13 rows)</td>
      <td>645779</td>
      <td>CATHY FOY</td>
      <td>CATHY FOY</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-04dnckn6 (13 rows)</td>
      <td>922656</td>
      <td>REVEREND CHRIS ENG<br><br>United Church Of Christ</td>
      <td>REVEREND CHRIS ENG<br>UNITED CHURCH OF CHRIST</td>
      <td>0.395349</td>
      <td>0.023256</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-04dnckn6 (13 rows)</td>
      <td>1161528</td>
      <td>PAUL KAWAGUCHI<br><br>Senate Chief Clerk</td>
      <td>PAUL KAWAGUCHI<br>SENATE CHIEF CLERK</td>
      <td>0.411765</td>
      <td>0.029412</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-04dnckn6 (13 rows)</td>
      <td>1250884</td>
      <td>NORMAN MIZUGUCHI (D)<br><br>Senate President</td>
      <td>NORMAN MIZUGUCHI (D)<br>SENATE PRESIDENT</td>
      <td>0.368421</td>
      <td>0.026316</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-04dnckn6 (13 rows)</td>
      <td>1743777</td>
      <td>NORMAN MIZUGUCHI (D)<br><br>Senate President</td>
      <td>NORMAN MIZUGUCHI (D)<br>SENATE PRESIDENT</td>
      <td>0.368421</td>
      <td>0.026316</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-04dnckn6 (13 rows)</td>
      <td>2200634</td>
      <td>WHITNEY ANDERSON (R)<br><br>Senate Minority Leader</td>
      <td>WHITNEY ANDERSON (R)<br>SENATE MINORITY LEADER</td>
      <td>0.409091</td>
      <td>0.022727</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-04dnckn6 (13 rows)</td>
      <td>2526527</td>
      <td>WHITNEY ANDERSON (R)<br><br>Senate Minority Leader</td>
      <td>WHITNEY ANDERSON (R)<br>SENATE MINORITY LEADER</td>
      <td>0.409091</td>
      <td>0.022727</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-04dnckn6 (13 rows)</td>
      <td>2867768</td>
      <td>WHITNEY ANDERSON (R)<br><br>Senate Minority Leader</td>
      <td>WHITNEY ANDERSON (R)<br>SENATE MINORITY LEADER</td>
      <td>0.409091</td>
      <td>0.022727</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-04dnckn6 (13 rows)</td>
      <td>3443010</td>
      <td>DAN BOYLAN<br><br>Hawaii Public Television</td>
      <td>DAN BOYLAN<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.555556</td>
      <td>0.027778</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-04dnckn6 (13 rows)</td>
      <td>3627628</td>
      <td>JOSEPH M. SOUKI (D)<br><br>Speaker Of The House</td>
      <td>JOSEPH M. SOUKI<br>SPEAKER OF THE HOUSE</td>
      <td>0.439024</td>
      <td>0.121951</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-04dnckn6 (13 rows)</td>
      <td>3813647</td>
      <td>JOSEPH M. SOUKI (D)<br><br>Speaker Of The House</td>
      <td>JOSEPH M. SOUIKI (D)<br>SPEAKER OF THE HOUSE</td>
      <td>0.365854</td>
      <td>0.048780</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-04dnckn6 (13 rows)</td>
      <td>4545012</td>
      <td>JOSEPH M. SOUKI (D)<br><br>Speaker Of The House</td>
      <td>JOSEPH M. SOUKI<br>SPEAKER OF THE HOUSE</td>
      <td>0.439024</td>
      <td>0.121951</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-06g1jxmr (24 rows)</td>
      <td>183016</td>
      <td>ANDREW POEPOE<br><br>Saiki in '88 Committee</td>
      <td>ANDREW POEPOE<br>SAIKI IN '88 COMMITTEE</td>
      <td>0.405405</td>
      <td>0.027027</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-06g1jxmr (24 rows)</td>
      <td>238505</td>
      <td>WILLIAM DALY<br><br>Voter Contact Services Pres.</td>
      <td>WILLIAM DALY<br>VOTER CONTACT SERVICES PRES.</td>
      <td>0.500000</td>
      <td>0.023810</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-06g1jxmr (24 rows)</td>
      <td>285152</td>
      <td>RICHARD JOUN<br><br>State's Chief Economist</td>
      <td>RICHARD JOUN<br>STATE'S CHIEF ECONOMIST</td>
      <td>0.486486</td>
      <td>0.027027</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-06g1jxmr (24 rows)</td>
      <td>312145</td>
      <td>ALEJANDRA PAJARILLO<br><br>Maunakea Leis & Flowers</td>
      <td>ALEJANDRA PAJARILLO<br>MAUNAKEA LEIS & FLOWERS</td>
      <td>0.386364</td>
      <td>0.022727</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-06g1jxmr (24 rows)</td>
      <td>337271</td>
      <td>SIU NG<br><br>Violet's Lei Stand</td>
      <td>```<br>SIU NG<br>Violet's Lei Stand<br>```</td>
      <td>0.346154</td>
      <td>0.346154</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-06g1jxmr (24 rows)</td>
      <td>345879</td>
      <td>NINA BERGLUND<br><br>Election Live</td>
      <td>```<br>NINA BERGLUND<br>ELECTION LIVE<br>```</td>
      <td>0.678571</td>
      <td>0.321429</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-06g1jxmr (24 rows)</td>
      <td>439907</td>
      <td>GARY O. WALKER (R)</td>
      <td>GARY O. WALKER (R)</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-06g1jxmr (24 rows)</td>
      <td>478645</td>
      <td>MIKE McCARTNEY (D)</td>
      <td>```<br>MIKE MCGARNEY (D)<br>```</td>
      <td>0.611111</td>
      <td>0.555556</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-06g1jxmr (24 rows)</td>
      <td>554655</td>
      <td>GARY O. WALKER (R)</td>
      <td>GARY O. WALKER (R)</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-06g1jxmr (24 rows)</td>
      <td>578779</td>
      <td>MIKE McCARTNEY (D)</td>
      <td>```<br>MIKE MCGARNEY (D)<br>```</td>
      <td>0.611111</td>
      <td>0.555556</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-06g1jxmr (24 rows)</td>
      <td>653520</td>
      <td>GARY O. WALKER (R)</td>
      <td>GARY O. WALKER (R)</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-06g1jxmr (24 rows)</td>
      <td>684885</td>
      <td>MIKE McCARTNEY (D)</td>
      <td>```<br>MIKE MCGARNEY (D)<br>```</td>
      <td>0.611111</td>
      <td>0.555556</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-06g1jxmr (24 rows)</td>
      <td>826527</td>
      <td>KATE STANLEY<br><br>Dukakis Campaign</td>
      <td>KATE STANLEY<br>DUKAKIS CAMPAIGN</td>
      <td>0.466667</td>
      <td>0.033333</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-06g1jxmr (24 rows)</td>
      <td>857524</td>
      <td>MARK SPENGLER<br><br>Bush Campaign</td>
      <td>MARK SPENGLER<br>BUSH CAMPAIGN</td>
      <td>0.392857</td>
      <td>0.035714</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-06g1jxmr (24 rows)</td>
      <td>907140</td>
      <td>EILEEN CHONG<br><br>Fasi Volunteer</td>
      <td>EILEEN CHONG<br>FASI VOLUNTEER</td>
      <td>0.428571</td>
      <td>0.035714</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-06g1jxmr (24 rows)</td>
      <td>942142</td>
      <td>SUSAN ICHINOSE<br><br>Bornhorst Volunteer</td>
      <td>SUSAN ICHINOSE<br>BORNHORST VOLUNTEER</td>
      <td>0.485714</td>
      <td>0.028571</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-06g1jxmr (24 rows)</td>
      <td>959893</td>
      <td>MARK SPENGLER<br><br>Bush Campaign</td>
      <td>MARK SPENGLER<br>BUSH CAMPAIGN</td>
      <td>0.392857</td>
      <td>0.035714</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-06g1jxmr (24 rows)</td>
      <td>1063263</td>
      <td>EILEEN CHONG<br><br>Fasi Volunteer</td>
      <td>EILEEN CHONG<br>FASI VOLUNTEER</td>
      <td>0.428571</td>
      <td>0.035714</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-06g1jxmr (24 rows)</td>
      <td>1132399</td>
      <td>DAN TUTTLE<br><br>Political Analyst</td>
      <td>DAN TUTTLE<br>POLITICAL ANALYST</td>
      <td>0.517241</td>
      <td>0.034483</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-06g1jxmr (24 rows)</td>
      <td>1198765</td>
      <td>DAN BOYLAN<br><br>Professor of History<br><br>West Oahu College</td>
      <td>DAN BOYLAN<br>Professor of History<br>West Oahu College</td>
      <td>0.039216</td>
      <td>0.039216</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-06g1jxmr (24 rows)</td>
      <td>1284751</td>
      <td>DAN TUTTLE<br><br>Political Analyst</td>
      <td>DAN TUTTLE<br>POLITICAL ANALYST</td>
      <td>0.517241</td>
      <td>0.034483</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-06g1jxmr (24 rows)</td>
      <td>1374274</td>
      <td>DAN BOYLAN<br><br>Professor of History<br><br>West Oahu College</td>
      <td>DAN BOYLAN<br>Professor of History<br>West Oahu College</td>
      <td>0.039216</td>
      <td>0.039216</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-06g1jxmr (24 rows)</td>
      <td>1635269</td>
      <td>RICHARD BORRECA<br><br>Government Bureau Chief<br><br>Honolulu Star-Bulletin</td>
      <td>RICHARD BORRECA<br>GOVERNMENT BUREAU CHIEF<br>HONOLULU STAR-BULLETIN</td>
      <td>0.578125</td>
      <td>0.031250</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-06g1jxmr (24 rows)</td>
      <td>1697030</td>
      <td>LESLIE WILCOX<br><br>ELECTION LIVE</td>
      <td>LESLIE WILCOX<br>ELECTION LIVE</td>
      <td>0.035714</td>
      <td>0.035714</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-07gqnm4b (1 rows)</td>
      <td>144378</td>
      <td>CHARLES CLARK<br><br>SUPT. of EDUCATION</td>
      <td>CHARLES CLARK<br>SUPT. OF EDUCATION</td>
      <td>0.090909</td>
      <td>0.030303</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-085hqd9p (28 rows)</td>
      <td>134635</td>
      <td>WARREN PRICE<br><br>State Attorney General</td>
      <td>WARREN PRICE<br>STATE ATTORNEY GENERAL</td>
      <td>0.500000</td>
      <td>0.027778</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-085hqd9p (28 rows)</td>
      <td>207407</td>
      <td>SEN. RON MENOR (D)<br><br>Judiciary Committee Chair</td>
      <td>SEN. RON MENOR (D)<br>JUDICIARY COMMITTEE CHAIR</td>
      <td>0.466667</td>
      <td>0.022222</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-085hqd9p (28 rows)</td>
      <td>251385</td>
      <td>MAJ. MIKE CARVALHO<br><br>HPD Narcotics Division</td>
      <td>MAJ. MIKE GARVALHO<br>HPD NARCOTICS DIVISION</td>
      <td>0.404762</td>
      <td>0.047619</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-085hqd9p (28 rows)</td>
      <td>295529</td>
      <td>WARREN PRICE<br><br>State Attorney General</td>
      <td>WARREN PRICE<br>STATE ATTORNEY GENERAL</td>
      <td>0.500000</td>
      <td>0.027778</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-085hqd9p (28 rows)</td>
      <td>321255</td>
      <td>KELLY DEAN<br><br>Hawaii Public Television</td>
      <td>KELLY DEAN<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.555556</td>
      <td>0.027778</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-085hqd9p (28 rows)</td>
      <td>360127</td>
      <td>SEN. RON MENOR (D)<br><br>Judiciary Committee Chair</td>
      <td>SEN. RON MENOR (D)<br>JUDICIARY COMMITTEE CHAIR</td>
      <td>0.466667</td>
      <td>0.022222</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-085hqd9p (28 rows)</td>
      <td>387020</td>
      <td>DR. BLASE HARRIS<br><br>Psychiatrist</td>
      <td>DR. BLASE HARRIS<br>PSYCHIATRIST</td>
      <td>0.400000</td>
      <td>0.033333</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-085hqd9p (28 rows)</td>
      <td>478645</td>
      <td>AARON PEAK<br><br>Life Foundation</td>
      <td>AARON PEAK<br>LIFE FOUNDATION</td>
      <td>0.481481</td>
      <td>0.037037</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-085hqd9p (28 rows)</td>
      <td>494895</td>
      <td>DAN BENT<br><br>US Attorney</td>
      <td>DAN BENT US ATTORNEY</td>
      <td>0.428571</td>
      <td>0.095238</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-085hqd9p (28 rows)</td>
      <td>510511</td>
      <td>NANCY PARTIKA<br><br>Exec. Director<br><br>Governor's Committee on AIDS</td>
      <td>NANCY PARTIKA<br>EXEC. DIRECTOR<br>GOVERNOR'S COMMITTEE ON AIDS</td>
      <td>0.508475</td>
      <td>0.033898</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-085hqd9p (28 rows)</td>
      <td>526627</td>
      <td>ANN deMEURERS<br><br>Hawaii Public Television</td>
      <td>ANN DEMEUERS<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.589744</td>
      <td>0.051282</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-085hqd9p (28 rows)</td>
      <td>536770</td>
      <td>AARON PEAK<br><br>Life Foundation</td>
      <td>AARON PEAK<br>LIFE FOUNDATION</td>
      <td>0.481481</td>
      <td>0.037037</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-085hqd9p (28 rows)</td>
      <td>561395</td>
      <td>DAN BENT<br><br>US Attorney</td>
      <td>DAN BENT US ATTORNEY</td>
      <td>0.428571</td>
      <td>0.095238</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-085hqd9p (28 rows)</td>
      <td>579880</td>
      <td>NANCY PARTIKA<br><br>Exec. Director<br><br>Governor's Committee on AIDS</td>
      <td>NANCY PARTIKA<br>EXEC. DIRECTOR<br>GOVERNOR'S COMMITTEE ON AIDS</td>
      <td>0.508475</td>
      <td>0.033898</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-085hqd9p (28 rows)</td>
      <td>622389</td>
      <td>REP. JIM SHON (D)<br><br>Chair, House Health Committee</td>
      <td>REP. JIM SHON (D)<br>Chair, House Health Committee</td>
      <td>0.020833</td>
      <td>0.020833</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-085hqd9p (28 rows)</td>
      <td>673507</td>
      <td>KEITH KANESHIRO<br><br>City Prosecutor</td>
      <td>KEITH KANESHIRO<br>CITY PROSECUTOR</td>
      <td>0.406250</td>
      <td>0.031250</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-085hqd9p (28 rows)</td>
      <td>763397</td>
      <td>KEITH KANESHIRO<br><br>City Prosecutor</td>
      <td>KEITH KANESHIRO<br>CITY PROSECUTOR</td>
      <td>0.406250</td>
      <td>0.031250</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-085hqd9p (28 rows)</td>
      <td>965132</td>
      <td>REP. JIM SHON (D)<br><br>Chair, House Health Committee</td>
      <td>REP. JIM SHON (D)<br>Chair, House Health Committee</td>
      <td>0.020833</td>
      <td>0.020833</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-085hqd9p (28 rows)</td>
      <td>1045012</td>
      <td>CHRISTINE HALL<br><br>Guide Dog User</td>
      <td>```<br>CHRISTINE HALL<br>GUIDE DOG USER<br>```</td>
      <td>0.600000</td>
      <td>0.300000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-085hqd9p (28 rows)</td>
      <td>1091658</td>
      <td>CHRISTINE HALL<br><br>Guide Dog User</td>
      <td>```<br>CHRISTINE HALL<br>GUIDE DOG USER<br>```</td>
      <td>0.600000</td>
      <td>0.300000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-085hqd9p (28 rows)</td>
      <td>1110377</td>
      <td>DR. ALLEN MIYAHARA<br><br>Veterinarian</td>
      <td>```<br>DR. ALLEN MIYAHARA VETERINARIAN<br>```</td>
      <td>0.656250</td>
      <td>0.312500</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-085hqd9p (28 rows)</td>
      <td>1140641</td>
      <td>VERA BENEDEK<br><br>Hawaii Public Television</td>
      <td>VERA BENEDEK<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.526316</td>
      <td>0.026316</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-085hqd9p (28 rows)</td>
      <td>1214381</td>
      <td>JERRY BURRIS<br><br>Honolulu Advertiser</td>
      <td>JERRY BURRIS<br>HONOLULU ADVERTISER</td>
      <td>0.515152</td>
      <td>0.030303</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-085hqd9p (28 rows)</td>
      <td>1241408</td>
      <td>RICHARD BORRECA<br><br>Honolulu Star-Bulletin</td>
      <td>RICHARD BORREGA<br>HONOLU STAR-BULLETIN</td>
      <td>0.487179</td>
      <td>0.102564</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-085hqd9p (28 rows)</td>
      <td>1318886</td>
      <td>JERRY BURRIS<br><br>Honolulu Advertiser</td>
      <td>JERRY BURRIS<br>HONOLULU ADVERTISER</td>
      <td>0.515152</td>
      <td>0.030303</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-085hqd9p (28 rows)</td>
      <td>1358759</td>
      <td>RICHARD BORRECA<br><br>Honolulu Star-Bulletin</td>
      <td>RICHARD BORREGA<br>HONOLU STAR-BULLETIN</td>
      <td>0.487179</td>
      <td>0.102564</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-085hqd9p (28 rows)</td>
      <td>1383650</td>
      <td>JERRY BURRIS<br><br>Honolulu Advertiser</td>
      <td>JERRY BURRIS<br>HONOLULU ADVERTISER</td>
      <td>0.515152</td>
      <td>0.030303</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-085hqd9p (28 rows)</td>
      <td>1506406</td>
      <td>RICHARD BORRECA<br><br>Honolulu Star-Bulletin</td>
      <td>RICHARD BORREGA<br>HONOLU STAR-BULLETIN</td>
      <td>0.487179</td>
      <td>0.102564</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-08v9s5s9 (24 rows)</td>
      <td>101902</td>
      <td>LESLIE WILCOX<br><br>Hawaii Public Television</td>
      <td>LESLIE WILCOX<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.512821</td>
      <td>0.025641</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-08v9s5s9 (24 rows)</td>
      <td>235769</td>
      <td>MIKE O'KIEFFE (R)</td>
      <td>```<br>MIKE O'KIEFFE (R)<br>```</td>
      <td>0.470588</td>
      <td>0.470588</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-08v9s5s9 (24 rows)</td>
      <td>285652</td>
      <td>JAMES DAHLBERG (R)</td>
      <td>JAMES DAHLBERG (R)</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-08v9s5s9 (24 rows)</td>
      <td>389523</td>
      <td>MIKE O'KIEFFE (R)</td>
      <td>MIKE O'KIEFFE (R)</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-08v9s5s9 (24 rows)</td>
      <td>413380</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-08v9s5s9 (24 rows)</td>
      <td>513780</td>
      <td>ANN KOBAYASHI (D)</td>
      <td>ANN KOBAYASHI (D)</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-08v9s5s9 (24 rows)</td>
      <td>573774</td>
      <td>ED CASE (D)</td>
      <td>```<br>ED CASE (D)<br>```</td>
      <td>0.727273</td>
      <td>0.727273</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-08v9s5s9 (24 rows)</td>
      <td>641275</td>
      <td>ANN KOBAYASHI (D)</td>
      <td>ANN KOBAYASHI (D)</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-08v9s5s9 (24 rows)</td>
      <td>691391</td>
      <td>ED CASE (D)</td>
      <td>```<br>ED CASE (D)<br>```</td>
      <td>0.727273</td>
      <td>0.727273</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-08v9s5s9 (24 rows)</td>
      <td>813013</td>
      <td>ED CASE (D)</td>
      <td>ED CASE (D)</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-08v9s5s9 (24 rows)</td>
      <td>951385</td>
      <td>REY GRAULTY (D)</td>
      <td>```<br>REY GRALUTY (D)<br>```</td>
      <td>0.666667</td>
      <td>0.666667</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-08v9s5s9 (24 rows)</td>
      <td>980514</td>
      <td>RICHARD WONG (D)</td>
      <td>RICHARD WONG (D)</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-08v9s5s9 (24 rows)</td>
      <td>1011378</td>
      <td>REY GRAULTY (D)</td>
      <td>```<br>REY GRALUTY (D)<br>```</td>
      <td>0.666667</td>
      <td>0.666667</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-08v9s5s9 (24 rows)</td>
      <td>1040407</td>
      <td>RICHARD WONG (D)</td>
      <td>RICHARD WONG (D)</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-08v9s5s9 (24 rows)</td>
      <td>1093026</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-08v9s5s9 (24 rows)</td>
      <td>1176009</td>
      <td>JERRY BURRIS<br><br>Politics Editor<br><br>Honolulu Advertiser</td>
      <td>JERRY BURRIS<br>POLITICS EDITOR<br>HONOLULU ADVERTISER</td>
      <td>0.600000</td>
      <td>0.040000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-08v9s5s9 (24 rows)</td>
      <td>1250651</td>
      <td>JERRY BURRIS<br><br>Politics Editor<br><br>Honolulu Advertiser</td>
      <td>JERRY BURRIS<br>POLITICS EDITOR<br>HONOLULU ADVERTISER</td>
      <td>0.600000</td>
      <td>0.040000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-08v9s5s9 (24 rows)</td>
      <td>1512779</td>
      <td>KENNETH KUPCHAK<br><br>Kaiser Attorney</td>
      <td>KENNETH KUPCHAK<br>KAISER ATTORNEY</td>
      <td>0.406250</td>
      <td>0.031250</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-08v9s5s9 (24 rows)</td>
      <td>1566033</td>
      <td>PHIL ESTERMANN<br><br>Save Sandy Beach Spokesman</td>
      <td>PHIL ESTERMANN<br>SAVE SANDY BEACH SPOKESMAN</td>
      <td>0.476190</td>
      <td>0.023810</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-08v9s5s9 (24 rows)</td>
      <td>1605772</td>
      <td>DAVID CALLIES<br><br>Land Use Law Expert</td>
      <td>DAVID CALLIES<br>LAND USE LAW EXPERT</td>
      <td>0.382353</td>
      <td>0.029412</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-08v9s5s9 (24 rows)</td>
      <td>1616750</td>
      <td>PHIL ESTERMANN<br><br>Save Sandy Beach Spokesman</td>
      <td>PHIL ESTERMANN<br>SAVE SANDY BEACH SPOKESMAN</td>
      <td>0.476190</td>
      <td>0.023810</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-08v9s5s9 (24 rows)</td>
      <td>1628896</td>
      <td>DAVID CALLIES<br><br>Land Use Law Expert</td>
      <td>DAVID CALLIES<br>LAND USE LAW EXPERT</td>
      <td>0.382353</td>
      <td>0.029412</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-08v9s5s9 (24 rows)</td>
      <td>1664765</td>
      <td>KENNETH KUPCHAK<br><br>Kaiser Attorney</td>
      <td>KENNETH KUPCHAK<br>KAISER ATTORNEY</td>
      <td>0.406250</td>
      <td>0.031250</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-08v9s5s9 (24 rows)</td>
      <td>1681515</td>
      <td>PENNY NAKAMURA<br><br>Hawaii Public Television</td>
      <td>PENNY NAKAMURA<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-10wpzhs0 (15 rows)</td>
      <td>346280</td>
      <td>PIERRE MOULIN<br><br>Pres., Honolulu/Bruyeres<br><br>Friendship Committee</td>
      <td>PIERRE MOULIN<br>PRES., HONOLULU/BRUYERES<br>FRIENDSHIP COMMITTEE</td>
      <td>0.590164</td>
      <td>0.032787</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-10wpzhs0 (15 rows)</td>
      <td>376510</td>
      <td>SANDY HOLCK<br><br>Honolulu City Councilman<br><br>Veteran, 442nd Reg. C T</td>
      <td>SANDY HOLCK<br>HONOLULU CITY COUNCILMAN<br>VETERAN, 442ND REG. C T</td>
      <td>0.500000</td>
      <td>0.032258</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-10wpzhs0 (15 rows)</td>
      <td>525025</td>
      <td>COL. Y. O. KIM<br><br>Veteran, 100th Bn</td>
      <td>COL. Y. O. KIM<br>VETERAN, 100TH BN</td>
      <td>0.303030</td>
      <td>0.030303</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-10wpzhs0 (15 rows)</td>
      <td>557391</td>
      <td>FRANCIS SUGAI<br><br>Veteran, 442nd Reg. C T</td>
      <td>```<br>FRANCIS SUGUI<br>VETERAN, 442ND REG.<br>```</td>
      <td>0.526316</td>
      <td>0.263158</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-10wpzhs0 (15 rows)</td>
      <td>596630</td>
      <td>GERARD DESCHASEAUX<br><br>Bruyeres Councilman<br><br>Pres., Honolulu/Bruyeres Sister Cityship</td>
      <td>GERARD DESCHASEAUX<br>BRUYERES COUNCILMAN<br>PRES., HONOLULU/BRUYERES SISTER CITYSHIP</td>
      <td>0.580247</td>
      <td>0.024691</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-10wpzhs0 (15 rows)</td>
      <td>708141</td>
      <td>ROGER BALLAND<br><br>Prof., French Language School</td>
      <td>ROGER BALLAND<br>Prof., French Language School</td>
      <td>0.022727</td>
      <td>0.022727</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-10wpzhs0 (15 rows)</td>
      <td>789022</td>
      <td>PIERRE SOURIER<br><br>Pres., Assoc. of Underground Forces,<br><br>WW II</td>
      <td>PIERRE SOURIER<br>Pres., Assoc. of Underground Forces,<br>WWII II</td>
      <td>0.067797</td>
      <td>0.067797</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-10wpzhs0 (15 rows)</td>
      <td>904905</td>
      <td>SANDY HOLCK<br><br>Honolulu City Councilman<br><br>Veteran, 442nd Reg. C T</td>
      <td>SANDY HOLCK<br>HONOLULU CITY COUNCILMAN<br>VETERAN, 442ND REG. C T</td>
      <td>0.500000</td>
      <td>0.032258</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-10wpzhs0 (15 rows)</td>
      <td>939506</td>
      <td>JOHN TSUKANO<br><br>Veteran, 100th Bn/442nd Reg. C T</td>
      <td>JOHN TSUKANO<br>VETERAN, 100TH BN/442ND REG. O T</td>
      <td>0.326087</td>
      <td>0.043478</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-10wpzhs0 (15 rows)</td>
      <td>974908</td>
      <td>PIERRE MOULIN<br><br>Pres., Honolulu/Bruyeres<br><br>Friendship Committee</td>
      <td>PIERRE MOULIN<br>PRES., HONOLULU/BRUYERES<br>FRIENDSHIP COMMITTEE</td>
      <td>0.590164</td>
      <td>0.032787</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-10wpzhs0 (15 rows)</td>
      <td>991525</td>
      <td>GERARD DESCHASEAUX<br><br>Bruyeres Councilman<br><br>Pres., Honolulu/Bruyeres Sister Cityship</td>
      <td>GERARD DESCHASEAUX<br>BRUYERES COUNCILMAN<br>PRES., HONOLULU/BRUYERES SISTER CITYSHIP</td>
      <td>0.580247</td>
      <td>0.024691</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-10wpzhs0 (15 rows)</td>
      <td>1010777</td>
      <td>SERGE CARLESSO<br><br>Veteran/Amputee, French Army</td>
      <td>SERGE CARLESSO<br>VETERAN/AMPUTEE, FRENCH ARMY</td>
      <td>0.477273</td>
      <td>0.022727</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-10wpzhs0 (15 rows)</td>
      <td>1140007</td>
      <td>KARL SCHMID<br><br>Veteran, Germany Army</td>
      <td>```<br>KARL SCHMID<br>VETERAN, GERMANY ARMY<br>```</td>
      <td>0.705882</td>
      <td>0.264706</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-10wpzhs0 (15 rows)</td>
      <td>1384518</td>
      <td>TOMMY SCHMID<br><br>Criminology student</td>
      <td>TOMMY SCHMID<br>CRIMINOLOGY STUDENT</td>
      <td>0.545455</td>
      <td>0.030303</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-10wpzhs0 (15 rows)</td>
      <td>1869269</td>
      <td>COL. Y. O. KIM<br><br>Veteran, 100th Bn</td>
      <td>COL. Y. O. KIM<br>VETERAN, 100TH BN</td>
      <td>0.303030</td>
      <td>0.030303</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-12z34w2c (13 rows)</td>
      <td>188155</td>
      <td>GEORGE TAKANE<br><br>HOUSE CLERK</td>
      <td>GEORGE TAKANE HOUSE CLERK</td>
      <td>0.076923</td>
      <td>0.076923</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-12z34w2c (13 rows)</td>
      <td>525759</td>
      <td>JAY LARRIN</td>
      <td>```<br>JAY LARRIN<br>```</td>
      <td>0.800000</td>
      <td>0.800000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-12z34w2c (13 rows)</td>
      <td>686019</td>
      <td>LOYAL GARNER</td>
      <td>```<br>LOYAL GARNER<br>```</td>
      <td>0.666667</td>
      <td>0.666667</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-12z34w2c (13 rows)</td>
      <td>701268</td>
      <td>RICHARD S. H. WONG<br><br>SENATE PRESIDENT</td>
      <td>RICHARD S. H. WONG<br>SENATE PRESIDENT</td>
      <td>0.027778</td>
      <td>0.027778</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-12z34w2c (13 rows)</td>
      <td>790390</td>
      <td>REV. WILLIAM KAINA</td>
      <td>```<br>REV. WILLIAM KAINA<br>```</td>
      <td>0.444444</td>
      <td>0.444444</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-12z34w2c (13 rows)</td>
      <td>1000400</td>
      <td>DAVID WOO<br><br>SENATE CLERK</td>
      <td>DAVID WOO<br>SENATE CLERK</td>
      <td>0.043478</td>
      <td>0.043478</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-12z34w2c (13 rows)</td>
      <td>1176009</td>
      <td>STACY SAKAMOTO<br><br>HAWAII PUBLIC<br><br>TELEVISION</td>
      <td>STACY SAKAMOTO HAWAII PUBLIC TELEVISION</td>
      <td>0.097561</td>
      <td>0.097561</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-12z34w2c (13 rows)</td>
      <td>1269403</td>
      <td>DAVID WOO<br><br>SENATE CLERK</td>
      <td>DAVID WOO<br>SENATE CLERK</td>
      <td>0.043478</td>
      <td>0.043478</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-12z34w2c (13 rows)</td>
      <td>1355389</td>
      <td>HERMAN LUM<br><br>CHIEF JUSTICE<br><br>HAWAII SUPREME COURT</td>
      <td>HERMAN LUM<br>CHIEF JUSTICE<br>HAWAII SUPREME COURT</td>
      <td>0.042553</td>
      <td>0.042553</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-12z34w2c (13 rows)</td>
      <td>1751151</td>
      <td>RICHARD S. H. WONG<br><br>SENATE PRESIDENT</td>
      <td>RICHARD S. H. WONG<br>SENATE PRESIDENT</td>
      <td>0.027778</td>
      <td>0.027778</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-12z34w2c (13 rows)</td>
      <td>2154888</td>
      <td>RICHARD HENDERSON<br><br>MINORITY LEADER</td>
      <td>RICHARD HENDERSON<br>MINORITY LEADER</td>
      <td>0.029412</td>
      <td>0.029412</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-12z34w2c (13 rows)</td>
      <td>2271505</td>
      <td>RICHARD HENDERSON<br><br>MINORITY LEADER</td>
      <td>RICHARD HENDERSON MINORITY LEADER</td>
      <td>0.058824</td>
      <td>0.058824</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-12z34w2c (13 rows)</td>
      <td>2903904</td>
      <td>SOL BRIGHT</td>
      <td>```<br>SOL BRIGHT<br>```</td>
      <td>0.800000</td>
      <td>0.800000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-12z34wcw (27 rows)</td>
      <td>176376</td>
      <td>AMY AGBAYANI<br><br>Campaign Strategist</td>
      <td>AMY AGBAYANI<br>CAMPAIGN STRATEGIST</td>
      <td>0.515152</td>
      <td>0.030303</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-12z34wcw (27 rows)</td>
      <td>190757</td>
      <td>ROLAND KOTANI<br><br>State Representative (D)</td>
      <td>ROLAND KOTANI<br>STATE REPRESENTATIVE (D)</td>
      <td>0.461538</td>
      <td>0.025641</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-12z34wcw (27 rows)</td>
      <td>212646</td>
      <td>YAS KURODA<br><br>Political Scientist</td>
      <td>YAS KURODA<br>POLITICAL SCIENTIST</td>
      <td>0.548387</td>
      <td>0.032258</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-12z34wcw (27 rows)</td>
      <td>264531</td>
      <td>ROLAND KOTANI<br><br>State Representative (D)</td>
      <td>ROLAND KOTANI<br>STATE REPRESENTATIVE (D)</td>
      <td>0.461538</td>
      <td>0.025641</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-12z34wcw (27 rows)</td>
      <td>283650</td>
      <td>YAS KURODA<br><br>Political Scientist</td>
      <td>YAS KURODA<br>POLITICAL SCIENTIST</td>
      <td>0.548387</td>
      <td>0.032258</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-12z34wcw (27 rows)</td>
      <td>305138</td>
      <td>HO`OIPO DeCAMBRA<br><br>Hawaiian Activist</td>
      <td>Ho'opo DeCambra<br>Hawaiian Activist</td>
      <td>0.342857</td>
      <td>0.085714</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-12z34wcw (27 rows)</td>
      <td>335502</td>
      <td>ROLAND KOTANI<br><br>State Representative (D)</td>
      <td>ROLAND KOTANI<br>STATE REPRESENTATIVE (D)</td>
      <td>0.461538</td>
      <td>0.025641</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-12z34wcw (27 rows)</td>
      <td>347281</td>
      <td>AMY AGBAYANI<br><br>Campaign Strategist</td>
      <td>AMY AGBAYANI<br>CAMPAIGN STRATEGIST</td>
      <td>0.515152</td>
      <td>0.030303</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-12z34wcw (27 rows)</td>
      <td>369269</td>
      <td>HO`OIPO DeCAMBRA<br><br>Hawaiian Activist</td>
      <td>Ho'opio DeCambra<br>Hawaiian Activist</td>
      <td>0.342857</td>
      <td>0.114286</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-12z34wcw (27 rows)</td>
      <td>449783</td>
      <td>DAN BOYLAN<br><br>Professor of History<br><br>West Oahu College</td>
      <td>DAN BOYLAN<br>Professor of History<br>West Oahu College</td>
      <td>0.039216</td>
      <td>0.039216</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-12z34wcw (27 rows)</td>
      <td>510511</td>
      <td>DAN TUTTLE<br><br>Political Analyst</td>
      <td>DAN TUTTLE<br>POLITICAL ANALYST</td>
      <td>0.517241</td>
      <td>0.034483</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-12z34wcw (27 rows)</td>
      <td>548782</td>
      <td>DAN BOYLAN<br><br>Professor of History<br><br>West Oahu College</td>
      <td>DAN BOYLAN<br>Professor of History<br>West Oahu College</td>
      <td>0.039216</td>
      <td>0.039216</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-12z34wcw (27 rows)</td>
      <td>589890</td>
      <td>LYNETTE LO TOM<br><br>ELECTION LIVE</td>
      <td>LYNETTE LO TOM<br>ELECTION LIVE</td>
      <td>0.034483</td>
      <td>0.034483</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-12z34wcw (27 rows)</td>
      <td>697898</td>
      <td>DAN TUTTLE<br><br>Political Analyst</td>
      <td>DAN TUTTLE<br>POLITICAL ANALYST</td>
      <td>0.517241</td>
      <td>0.034483</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-12z34wcw (27 rows)</td>
      <td>730531</td>
      <td>DAN BOYLAN<br><br>Professor of History<br><br>West Oahu College</td>
      <td>DAN BOYLAN<br>Professor of History<br>West Oahu College</td>
      <td>0.039216</td>
      <td>0.039216</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-12z34wcw (27 rows)</td>
      <td>1013280</td>
      <td>KITTY DUKAKIS</td>
      <td>KITTY DUKAKIS</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-12z34wcw (27 rows)</td>
      <td>1045512</td>
      <td>JACK RICHARDSON<br><br>Chairman<br><br>Hawaii Democratic Party</td>
      <td>JACK RICHARDSON<br>CHAIRMAN<br>HAWAII DEMOCRATIC PARTY</td>
      <td>0.540000</td>
      <td>0.040000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-12z34wcw (27 rows)</td>
      <td>1068769</td>
      <td>MAUREEN REAGAN</td>
      <td>MAUREEN REAGAN</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-12z34wcw (27 rows)</td>
      <td>1102269</td>
      <td>HOWARD CHONG<br><br>Chairman<br><br>Hawaii Republican Party</td>
      <td>HOWARD CHONG<br>CHAIRMAN HAWAII REPUBLICAN PARTY</td>
      <td>0.595745</td>
      <td>0.063830</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-12z34wcw (27 rows)</td>
      <td>1121755</td>
      <td>ANDRE MARROU<br><br>Vice-Presidential Candidate<br><br>Libertarian Party</td>
      <td>ANDRE MARROU<br>VICE-PRESIDENTIAL CANDIDATE<br>LIBERTIAN PARTY</td>
      <td>0.633333</td>
      <td>0.066667</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-12z34wcw (27 rows)</td>
      <td>1184017</td>
      <td>LESLIE WILCOX<br><br>ELECTION LIVE</td>
      <td>LESLIE WILCOX<br>ELECTION LIVE</td>
      <td>0.035714</td>
      <td>0.035714</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-12z34wcw (27 rows)</td>
      <td>1249149</td>
      <td>MARY GEORGE (R)</td>
      <td>MARY GEORGE (R)</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-12z34wcw (27 rows)</td>
      <td>1330631</td>
      <td>BUD PINKOSH (D)</td>
      <td>```<br>BUD PINKOSH (D)<br>```</td>
      <td>0.533333</td>
      <td>0.533333</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-12z34wcw (27 rows)</td>
      <td>1424024</td>
      <td>MARY GEORGE (R)</td>
      <td>MARY GEORGE (R)</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-12z34wcw (27 rows)</td>
      <td>1454021</td>
      <td>BUD PINKOSH (D)</td>
      <td>```<br>BUD PINKOSH (D)<br>```</td>
      <td>0.533333</td>
      <td>0.533333</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-12z34wcw (27 rows)</td>
      <td>1570771</td>
      <td>RICHARD BORRECA<br><br>Government Bureau Chief<br><br>Honolulu Star-Bulletin</td>
      <td>RICHARD BORRECA<br>GOVERNMENT BUREAU CHIEF<br>HONOLULU STAR-BULLETIN</td>
      <td>0.578125</td>
      <td>0.031250</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-12z34wcw (27 rows)</td>
      <td>1702769</td>
      <td>LESLIE WILCOX<br><br>ELECTION LIVE</td>
      <td>LESLIE WILCOX<br>ELECTION LIVE</td>
      <td>0.035714</td>
      <td>0.035714</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-16c2fsn4 (2 rows)</td>
      <td>138505</td>
      <td>QUENTIN KAWANANAKOA (R)<br><br>House Minority Leader</td>
      <td>QUENTIN KAWANAKOA (R)<br>HOUSE MINORITY LEADER</td>
      <td>0.413043</td>
      <td>0.065217</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-16c2fsn4 (2 rows)</td>
      <td>370504</td>
      <td>QUENTIN KAWANANAKOA (R)<br><br>House Minority Leader</td>
      <td>QUENTIN KAWANAKOA (R)<br>HOUSE MINORITY LEADER</td>
      <td>0.413043</td>
      <td>0.065217</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-16pzgpgh (2 rows)</td>
      <td>123156</td>
      <td>QUENTIN KAWANANAKOA (R)<br><br>House Minority Leader</td>
      <td>QUENTIN KAWANAKOA (R)<br>HOUSE MINORITY LEADER</td>
      <td>0.413043</td>
      <td>0.065217</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-16pzgpgh (2 rows)</td>
      <td>350150</td>
      <td>QUENTIN KAWANANAKOA (R)<br><br>House Minority Leader</td>
      <td>QUENTIN KAWANAKOA (R)<br>HOUSE MINORITY LEADER</td>
      <td>0.413043</td>
      <td>0.065217</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-20ftth6f (29 rows)</td>
      <td>105506</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Edition</td>
      <td>LYNETTE LO TOM HAWAII EDITION</td>
      <td>0.433333</td>
      <td>0.066667</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-20ftth6f (29 rows)</td>
      <td>202135</td>
      <td>PHIL ESTERMANN<br><br>Save Sandy Beach Coalition</td>
      <td>PHIL ESTERMANN<br>SAVE SANDY BEACH COALITION</td>
      <td>0.476190</td>
      <td>0.023810</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-20ftth6f (29 rows)</td>
      <td>230764</td>
      <td>STEVE HIRANO<br><br>Good Neighbors/Good Planning</td>
      <td>STEVE HIRANO<br>GOOD NEIGHBORS / GOOD PLANNING</td>
      <td>0.571429</td>
      <td>0.071429</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-20ftth6f (29 rows)</td>
      <td>248282</td>
      <td>DONNA GOTH<br><br>Land Use Research Foundation<br><br>of Hawaii</td>
      <td>DONNA GOTH<br>LAND USE RESEARCH FOUNDATION OF HAWAII</td>
      <td>0.607843</td>
      <td>0.058824</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-20ftth6f (29 rows)</td>
      <td>301001</td>
      <td>KELLY DEAN<br><br>Hawaii Public Television</td>
      <td>KELLY DEAN<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.555556</td>
      <td>0.027778</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-20ftth6f (29 rows)</td>
      <td>321522</td>
      <td>JOANN YUKIMURA (D)<br><br>Kauai Mayor</td>
      <td>JOANN YUKIMURA (D)<br>KAULI MAYOR</td>
      <td>0.290323</td>
      <td>0.064516</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-20ftth6f (29 rows)</td>
      <td>360027</td>
      <td>REP. EZRA KANOHO (D)<br><br>Lihue/Kapaa</td>
      <td>```<br>REP. EZRA KANOHO (D)<br>LIHUÉ KAPAÁ<br>```</td>
      <td>0.545455</td>
      <td>0.363636</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-20ftth6f (29 rows)</td>
      <td>437504</td>
      <td>GOV. JOHN WAIHEE (D)</td>
      <td>```<br>GOV. JOHN WAIHEE (D)<br>```</td>
      <td>0.400000</td>
      <td>0.400000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-20ftth6f (29 rows)</td>
      <td>494528</td>
      <td>GARY GILL<br><br>Honolulu City Council Member</td>
      <td>GARY GILL<br>HONOLULU CITY COUNCIL MEMBER</td>
      <td>0.564103</td>
      <td>0.025641</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-20ftth6f (29 rows)</td>
      <td>532900</td>
      <td>JOHN RADCLIFFE<br><br>Good Neighbors/Good Planning</td>
      <td>JOHN RADCLIFFE<br>GOOD NEIGHBORS / GOOD PLANNING</td>
      <td>0.545455</td>
      <td>0.068182</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-20ftth6f (29 rows)</td>
      <td>598632</td>
      <td>GARY GILL<br><br>Honolulu City Council Member</td>
      <td>GARY GILL<br>HONOLULU CITY COUNCIL MEMBER</td>
      <td>0.564103</td>
      <td>0.025641</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-20ftth6f (29 rows)</td>
      <td>640774</td>
      <td>JOHN RADCLIFFE<br><br>Good Neighbors/Good Planning</td>
      <td>JOHN RADCLIFFE<br>GOOD NEIGHBORS<br>GOOD PLANNING</td>
      <td>0.522727</td>
      <td>0.045455</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-20ftth6f (29 rows)</td>
      <td>884751</td>
      <td>JOHN RADCLIFFE<br><br>Good Neighbors/Good Planning</td>
      <td>JOHN RADGLIFFE<br>GOOD NEIGHBORS / GOOD PLANNING</td>
      <td>0.568182</td>
      <td>0.090909</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-20ftth6f (29 rows)</td>
      <td>1021755</td>
      <td>MARTHA HULBERT<br><br>Adoption Circle of Hawaii</td>
      <td>MARTHA HULBERT<br>ADOPTION CIRCLE OF HAWAII</td>
      <td>0.487805</td>
      <td>0.024390</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-20ftth6f (29 rows)</td>
      <td>1082883</td>
      <td>TERRY O'CONNELL<br><br>Adoptive Parent</td>
      <td>TERRY O'CONNELL<br>ADOPTIVE PARENT</td>
      <td>0.406250</td>
      <td>0.031250</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-20ftth6f (29 rows)</td>
      <td>1136003</td>
      <td>TERRY YAMAMOTO<br><br>Adoptee</td>
      <td>TERRY YAMAMOTO<br>ADOPTEE</td>
      <td>0.304348</td>
      <td>0.043478</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-20ftth6f (29 rows)</td>
      <td>1183016</td>
      <td>VERA BENEDEK<br><br>Hawaii Public Television</td>
      <td>VERA BENEDEK<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.526316</td>
      <td>0.026316</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-20ftth6f (29 rows)</td>
      <td>1221522</td>
      <td>WILLIE ESPERO<br><br>Honolulu City & County<br><br>Neighborhood Commission</td>
      <td>WILLIE ESPERO<br>HONOLULU CITY & COUNTY<br>NEIGHBORHOOD COMMISSION</td>
      <td>0.596774</td>
      <td>0.032258</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-20ftth6f (29 rows)</td>
      <td>1239006</td>
      <td>BEVERLY KROEGER<br><br>Diamond Head Resident</td>
      <td>BEVERLY KROEGER<br>DIAMOND HEAD RESIDENT</td>
      <td>0.447368</td>
      <td>0.026316</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-20ftth6f (29 rows)</td>
      <td>1264398</td>
      <td>DAN BOYLAN<br><br>Political Columnist<br><br>Honolulu Magazine</td>
      <td>DAN BOYLAN<br>POLITICAL COLUMNIST<br>HONOLULU MAGAZINE</td>
      <td>0.640000</td>
      <td>0.040000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-20ftth6f (29 rows)</td>
      <td>1287154</td>
      <td>ERIC RYAN<br><br>Neighborhood Board Member</td>
      <td>ERIC RYAN<br>NEIGHBORHOOD BOARD MEMBER</td>
      <td>0.583333</td>
      <td>0.027778</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-20ftth6f (29 rows)</td>
      <td>1308141</td>
      <td>ARTHUR ROSS<br><br>Neighborhood Board Chairman</td>
      <td>ARTHUR ROSS<br>NEIGHBORHOOD BOARD CHAIRMAN</td>
      <td>0.575000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-20ftth6f (29 rows)</td>
      <td>1332266</td>
      <td>ANN deMEURERS<br><br>Hawaii Public Television</td>
      <td>ANN DEMEUERS<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.589744</td>
      <td>0.051282</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-20ftth6f (29 rows)</td>
      <td>1363630</td>
      <td>JERRY BURRIS<br><br>Honolulu Advertiser</td>
      <td>JERRY BURRIS<br>HONOLULU ADVERTISER</td>
      <td>0.515152</td>
      <td>0.030303</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-20ftth6f (29 rows)</td>
      <td>1396897</td>
      <td>RICHARD BORRECA<br><br>Honolulu Star-Bulletin</td>
      <td>RICHARD BORREGA<br>HONOLU STAR-BULLETIN</td>
      <td>0.487179</td>
      <td>0.102564</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-20ftth6f (29 rows)</td>
      <td>1512646</td>
      <td>JERRY BURRIS<br><br>Honolulu Advertiser</td>
      <td>JERRY BURRIS<br>HONOLULU ADVERTISER</td>
      <td>0.515152</td>
      <td>0.030303</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-20ftth6f (29 rows)</td>
      <td>1529396</td>
      <td>RICHARD BORRECA<br><br>Honolulu Star-Bulletin</td>
      <td>RICHARD BORREGA<br>HONOLU STAR-BULLETIN</td>
      <td>0.487179</td>
      <td>0.102564</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-20ftth6f (29 rows)</td>
      <td>1640507</td>
      <td>JERRY BURRIS<br><br>Honolulu Advertiser</td>
      <td>JERRY BURRIS<br>HONOLULU ADVERTISER</td>
      <td>0.515152</td>
      <td>0.030303</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-20ftth6f (29 rows)</td>
      <td>1689656</td>
      <td>RICHARD BORRECA<br><br>Honolulu Star-Bulletin</td>
      <td>RICHARD BORREGA<br>HONOLU STAR-BULLETIN</td>
      <td>0.487179</td>
      <td>0.102564</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-22v41rbt (2 rows)</td>
      <td>92759</td>
      <td>KELLI ABE<br><br>TRIFONOVITCH<br><br>Hawaii Public Television</td>
      <td>KELLI ABE<br>TRIFONOVITCH<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.428571</td>
      <td>0.040816</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-22v41rbt (2 rows)</td>
      <td>1445779</td>
      <td>JOHN WAIHEE<br><br>Governor</td>
      <td>JOHN WAIHEE<br>GOVERNOR</td>
      <td>0.380952</td>
      <td>0.047619</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-2683bp5b (14 rows)</td>
      <td>1049383</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-2683bp5b (14 rows)</td>
      <td>1070137</td>
      <td>GOV. JOHN WAIHEE</td>
      <td>```<br>GOV. JOHN WAIHEE<br>```</td>
      <td>0.500000</td>
      <td>0.500000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-2683bp5b (14 rows)</td>
      <td>1113514</td>
      <td>REP. ROMY CACHOLA (D)<br><br>Chair, House Committee on<br><br>Tourism</td>
      <td>REP ROMY CACHOLA (D)<br>Chair, House Committee on Tourism</td>
      <td>0.070175</td>
      <td>0.070175</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-2683bp5b (14 rows)</td>
      <td>1156523</td>
      <td>SEN. MARY-JANE McMURDO (D)</td>
      <td>SEN. MARY-JANE MCMURDO (D)</td>
      <td>0.038462</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-2683bp5b (14 rows)</td>
      <td>1202269</td>
      <td>REP. ROMY CACHOLA (D)<br><br>Chair, House Committee on<br><br>Tourism</td>
      <td>REP: ROMY CACHOLA (D)<br>Chair, House Committee on Tourism</td>
      <td>0.070175</td>
      <td>0.070175</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-2683bp5b (14 rows)</td>
      <td>1230531</td>
      <td>GOV. JOHN WAIHEE</td>
      <td>```<br>GOV. JOHN WAIHEE<br>```</td>
      <td>0.500000</td>
      <td>0.500000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-2683bp5b (14 rows)</td>
      <td>1289022</td>
      <td>REP. ROMY CACHOLA (D)<br><br>Chair, House Committee on<br><br>Tourism</td>
      <td>REP: ROMY CACHOLA (D)<br>Chair, House Committee on Tourism</td>
      <td>0.070175</td>
      <td>0.070175</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-2683bp5b (14 rows)</td>
      <td>1305005</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-2683bp5b (14 rows)</td>
      <td>3253020</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-2683bp5b (14 rows)</td>
      <td>3334268</td>
      <td>FORMER REP. KATE STANLEY</td>
      <td>FORMER REP. KATE STANLEY</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-2683bp5b (14 rows)</td>
      <td>3358759</td>
      <td>SEN. ELOISE YAMASHITA-<br><br>TUNGPALAN (D)<br><br>(Waipahu)</td>
      <td>SEN. ELOISE YAMASHITA- TUNGPALAN (D)<br>WAIPAHU</td>
      <td>0.229167</td>
      <td>0.104167</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-2683bp5b (14 rows)</td>
      <td>3443777</td>
      <td>SEN. ELOISE YAMASHITA-<br><br>TUNGPALAN (D)<br><br>(Waipahu)</td>
      <td>SEN. ELOISE YAMASHITA- TUNGPALAN (D)<br>WAIPAHU</td>
      <td>0.229167</td>
      <td>0.104167</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-2683bp5b (14 rows)</td>
      <td>3480781</td>
      <td>SEN. LEHUA FERNANDES-<br><br>SALLING (D)<br><br>(So. Kauai, Niihau)</td>
      <td>SEN LEHUA FERNANDES<br>SALLING-D<br>(SO: KAUAI, NIHAU)</td>
      <td>0.327273</td>
      <td>0.163636</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-2683bp5b (14 rows)</td>
      <td>3492893</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-300zpg5s (14 rows)</td>
      <td>232399</td>
      <td>DAN BOYLAN<br><br>Hawaii Public Television</td>
      <td>DAN BOYLAN<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.555556</td>
      <td>0.027778</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-300zpg5s (14 rows)</td>
      <td>339406</td>
      <td>Ronald T. Y. Moon<br><br>Chief Justice</td>
      <td>RONALD TY. MOON<br>CHIEF JUSTICE</td>
      <td>0.656250</td>
      <td>0.093750</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-300zpg5s (14 rows)</td>
      <td>515649</td>
      <td>Rep. Dwight Takamine (D)</td>
      <td>Rep. Dwight Takamine (D)</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-300zpg5s (14 rows)</td>
      <td>659259</td>
      <td>Joseph M. Souki (D)<br><br>Speaker of the House</td>
      <td>Joseph M. Souki (D)<br>Speaker of the House</td>
      <td>0.024390</td>
      <td>0.024390</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-300zpg5s (14 rows)</td>
      <td>937905</td>
      <td>Joseph M. Souki (D)<br><br>Speaker of the House</td>
      <td>Joseph M. Souki (D)<br>Speaker of the House</td>
      <td>0.024390</td>
      <td>0.024390</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-300zpg5s (14 rows)</td>
      <td>1064031</td>
      <td>Joseph M. Souki (D)<br><br>Speaker of the House</td>
      <td>Joseph M. Souki (D)<br>Speaker of the House</td>
      <td>0.024390</td>
      <td>0.024390</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-300zpg5s (14 rows)</td>
      <td>1424024</td>
      <td>Joseph M. Souki (D)<br><br>Speaker of the House</td>
      <td>Joseph M. Souki (D)<br>Speaker of the House</td>
      <td>0.024390</td>
      <td>0.024390</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-300zpg5s (14 rows)</td>
      <td>1791525</td>
      <td>Joseph M. Souki (D)<br><br>Speaker of the House</td>
      <td>Joseph M. Souki (D)<br>Speaker of the House</td>
      <td>0.024390</td>
      <td>0.024390</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-300zpg5s (14 rows)</td>
      <td>2158759</td>
      <td>Gene Ward (R)<br><br>House Minority Leader</td>
      <td>Gene Ward (R)<br>House Minority Leader</td>
      <td>0.027778</td>
      <td>0.027778</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-300zpg5s (14 rows)</td>
      <td>2488155</td>
      <td>Gene Ward (R)<br><br>House Minority Leader</td>
      <td>Gene Ward (R)<br>House Minority Leader</td>
      <td>0.027778</td>
      <td>0.027778</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-300zpg5s (14 rows)</td>
      <td>2660260</td>
      <td>Gene Ward (R)<br><br>House Minority Leader</td>
      <td>Gene Ward (R)<br>House Minority Leader</td>
      <td>0.027778</td>
      <td>0.027778</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-300zpg5s (14 rows)</td>
      <td>2846647</td>
      <td>Tom Okamura (D)<br><br>House Majority Leader</td>
      <td>```<br>TOM OKAMURA (D) HOUSE MAJORITY LEADER<br>```</td>
      <td>0.894737</td>
      <td>0.263158</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-300zpg5s (14 rows)</td>
      <td>2965532</td>
      <td>Tom Okamura (D)<br><br>House Majority Leader</td>
      <td>```<br>TOM OKAMURA (D)<br>HOUSE MAJORITY LEADER<br>```</td>
      <td>0.868421</td>
      <td>0.236842</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-300zpg5s (14 rows)</td>
      <td>3279646</td>
      <td>LYNNE WATERS<br><br>Hawaii Public Television</td>
      <td>LYNNE WATERS<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.526316</td>
      <td>0.026316</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns4wm (64 rows)</td>
      <td>55522</td>
      <td>ANNE F. LEE<br><br>President, League of Women<br><br>Voters of Hawaii</td>
      <td>ANNE F. LEE<br>PRESIDENT, LEAGUE OF WOMEN VOTERS OF HAWAII</td>
      <td>0.596491</td>
      <td>0.052632</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns4wm (64 rows)</td>
      <td>181148</td>
      <td>RANDY MOORE<br><br>Moderator</td>
      <td>RANDY MOORE<br>MODERATOR</td>
      <td>0.409091</td>
      <td>0.045455</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns4wm (64 rows)</td>
      <td>318151</td>
      <td>BART FREDO</td>
      <td>```<br>BART FREDO<br>```</td>
      <td>0.800000</td>
      <td>0.800000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns4wm (64 rows)</td>
      <td>335636</td>
      <td>WILLIAM K.<br><br>"BILLY" KUAIWA</td>
      <td>```<br>WILLIAM K. "BILLY" KUAIAWA<br>```</td>
      <td>0.423077</td>
      <td>0.423077</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns4wm (64 rows)</td>
      <td>403403</td>
      <td>PAUL H. SNIDER</td>
      <td>PAUL H. SNIDER</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns4wm (64 rows)</td>
      <td>472906</td>
      <td>JOHN WAIHEE</td>
      <td>JOHN WAIHEE</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns4wm (64 rows)</td>
      <td>529396</td>
      <td>PATSY T. MINK</td>
      <td>PATSY T. MINK</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns4wm (64 rows)</td>
      <td>597130</td>
      <td>TONY<br><br>HODGES</td>
      <td>TONY HODGES</td>
      <td>0.166667</td>
      <td>0.166667</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns4wm (64 rows)</td>
      <td>662396</td>
      <td>CEC HEFTEL</td>
      <td>CEC HEFTEL</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns4wm (64 rows)</td>
      <td>724391</td>
      <td>JERRY BURRIS</td>
      <td>JERRY BURRIS</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns4wm (64 rows)</td>
      <td>759126</td>
      <td>PAUL H. SNIDER</td>
      <td>PAUL H. SNIDER</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns4wm (64 rows)</td>
      <td>827127</td>
      <td>JOHN WAIHEE</td>
      <td>JOHN WAIHEE</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns4wm (64 rows)</td>
      <td>890157</td>
      <td>CEC HEFTEL</td>
      <td>CEC HEFTEL</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns4wm (64 rows)</td>
      <td>925526</td>
      <td>WILLIAM K.<br><br>"BILLY" KUAIWA</td>
      <td>```<br>WILLIAM K. "BILLY" KUAIAWA<br>```</td>
      <td>0.423077</td>
      <td>0.423077</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns4wm (64 rows)</td>
      <td>989156</td>
      <td>TONY<br><br>HODGES</td>
      <td>TONY HODGES</td>
      <td>0.166667</td>
      <td>0.166667</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns4wm (64 rows)</td>
      <td>1053387</td>
      <td>PATSY T. MINK</td>
      <td>PATSY T. MINK</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns4wm (64 rows)</td>
      <td>1132266</td>
      <td>BARBARA TANABE</td>
      <td>```<br>BARBARA TANABE<br>```</td>
      <td>0.571429</td>
      <td>0.571429</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns4wm (64 rows)</td>
      <td>1155155</td>
      <td>WILLIAM K.<br><br>"BILLY" KUAIWA</td>
      <td>```<br>WILLIAM K. "BILLY" KUAIAWA<br>```</td>
      <td>0.423077</td>
      <td>0.423077</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns4wm (64 rows)</td>
      <td>1219520</td>
      <td>PAUL H. SNIDER</td>
      <td>PAUL H. SNIDER</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns4wm (64 rows)</td>
      <td>1305272</td>
      <td>JOHN WAIHEE</td>
      <td>JOHN WAIHEE</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns4wm (64 rows)</td>
      <td>1349650</td>
      <td>PATSY T. MINK</td>
      <td>PATSY T. MINK</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns4wm (64 rows)</td>
      <td>1421021</td>
      <td>BART FREDO</td>
      <td>BART FREDO</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns4wm (64 rows)</td>
      <td>1441642</td>
      <td>TONY<br><br>HODGES</td>
      <td>TONY HODGES</td>
      <td>0.166667</td>
      <td>0.166667</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns4wm (64 rows)</td>
      <td>1506507</td>
      <td>CEC HEFTEL</td>
      <td>CEC HEFTEL</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns4wm (64 rows)</td>
      <td>1575509</td>
      <td>JERRY BURRIS</td>
      <td>JERRY BURRIS</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns4wm (64 rows)</td>
      <td>1591391</td>
      <td>CEC HEFTEL</td>
      <td>```<br>CEC HEFTEL<br>```</td>
      <td>0.800000</td>
      <td>0.800000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns4wm (64 rows)</td>
      <td>1627528</td>
      <td>TONY<br><br>HODGES</td>
      <td>TONY HODGES</td>
      <td>0.166667</td>
      <td>0.166667</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns4wm (64 rows)</td>
      <td>1695529</td>
      <td>BARBARA TANABE</td>
      <td>```<br>BARBARA TANABE<br>```</td>
      <td>0.571429</td>
      <td>0.571429</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns4wm (64 rows)</td>
      <td>1725893</td>
      <td>PATSY T. MINK</td>
      <td>PATSY T. MINK</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns4wm (64 rows)</td>
      <td>1791024</td>
      <td>JOHN WAIHEE</td>
      <td>JOHN WAIHEE</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns4wm (64 rows)</td>
      <td>1835769</td>
      <td>JOHN SIMONDS</td>
      <td>JOHN SIMONDS</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns4wm (64 rows)</td>
      <td>1850250</td>
      <td>PAUL H. SNIDER</td>
      <td>PAUL H. SNIDER</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns4wm (64 rows)</td>
      <td>1918652</td>
      <td>WILLIAM K.<br><br>"BILLY" KUAIWA</td>
      <td>```<br>WILLIAM K. "BILLYY" KUAIAWA<br>```</td>
      <td>0.461538</td>
      <td>0.461538</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns4wm (64 rows)</td>
      <td>1986019</td>
      <td>CEC HEFTEL</td>
      <td>CEC HEFTEL</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns4wm (64 rows)</td>
      <td>2043777</td>
      <td>PAUL H. SNIDER</td>
      <td>PAUL H. SNIDER</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns4wm (64 rows)</td>
      <td>2106907</td>
      <td>WILLIAM K.<br><br>"BILLY" KUAIWA</td>
      <td>```<br>WILLIAM K. "BILLY" KUAIAWA<br>```</td>
      <td>0.423077</td>
      <td>0.423077</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns4wm (64 rows)</td>
      <td>2176777</td>
      <td>TONY<br><br>HODGES</td>
      <td>TONY HODGES</td>
      <td>0.166667</td>
      <td>0.166667</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns4wm (64 rows)</td>
      <td>2240407</td>
      <td>PATSY T. MINK</td>
      <td>PATSY T. MINK</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns4wm (64 rows)</td>
      <td>2307007</td>
      <td>JOHN WAIHEE</td>
      <td>JOHN WAIHEE</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns4wm (64 rows)</td>
      <td>2381882</td>
      <td>BART FREDO</td>
      <td>BART FREDO</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns4wm (64 rows)</td>
      <td>2401635</td>
      <td>PAUL H. SNIDER</td>
      <td>PAUL H. SNIDER</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns4wm (64 rows)</td>
      <td>2462262</td>
      <td>JOHN WAIHEE</td>
      <td>JOHN WAIHEE</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns4wm (64 rows)</td>
      <td>2529029</td>
      <td>JERRY BURRIS</td>
      <td>JERRY BURRIS</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns4wm (64 rows)</td>
      <td>2553153</td>
      <td>PATSY T. MINK</td>
      <td>PATSY T. MINK</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns4wm (64 rows)</td>
      <td>2621021</td>
      <td>TONY<br><br>HODGES</td>
      <td>TONY HODGES</td>
      <td>0.166667</td>
      <td>0.166667</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns4wm (64 rows)</td>
      <td>2691525</td>
      <td>BARBARA TANABE</td>
      <td>```<br>BARBARA TANABE<br>```</td>
      <td>0.571429</td>
      <td>0.571429</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns4wm (64 rows)</td>
      <td>2719753</td>
      <td>CEC HEFTEL</td>
      <td>CEC HEFTEL</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns4wm (64 rows)</td>
      <td>2795395</td>
      <td>WILLIAM K.<br><br>"BILLY" KUAIWA</td>
      <td>```<br>WILLIAM K. "BILLY" KUAIAWA<br>```</td>
      <td>0.423077</td>
      <td>0.423077</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns4wm (64 rows)</td>
      <td>2853020</td>
      <td>JOHN SIMONDS</td>
      <td>JOHN SIMONDS</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns4wm (64 rows)</td>
      <td>2871004</td>
      <td>WILLIAM K.<br><br>"BILLY" KUAIWA</td>
      <td>```<br>WILLIAM K. "BILLY" KUAIAWA<br>```</td>
      <td>0.423077</td>
      <td>0.423077</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns4wm (64 rows)</td>
      <td>2928629</td>
      <td>PATSY T. MINK</td>
      <td>PATSY T. MINK</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns4wm (64 rows)</td>
      <td>3003270</td>
      <td>BART FREDO</td>
      <td>BART FREDO</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns4wm (64 rows)</td>
      <td>3012513</td>
      <td>PAUL H. SNIDER</td>
      <td>PAUL H. SNIDER</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns4wm (64 rows)</td>
      <td>3085519</td>
      <td>TONY<br><br>HODGES</td>
      <td>TONY HODGES</td>
      <td>0.166667</td>
      <td>0.166667</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns4wm (64 rows)</td>
      <td>3158158</td>
      <td>JERRY BURRIS</td>
      <td>JERRY BURRIS</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns4wm (64 rows)</td>
      <td>3192259</td>
      <td>JOHN WAIHEE</td>
      <td>JOHN WAIHEE</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns4wm (64 rows)</td>
      <td>3266266</td>
      <td>CEC HEFTEL</td>
      <td>```<br>CEC HEFTEL<br>```</td>
      <td>0.800000</td>
      <td>0.800000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns4wm (64 rows)</td>
      <td>3334134</td>
      <td>BARBARA TANABE</td>
      <td>```<br>BARBARA TANABE<br>```</td>
      <td>0.571429</td>
      <td>0.571429</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns4wm (64 rows)</td>
      <td>3353253</td>
      <td>PATSY T. MINK</td>
      <td>PATSY T. MINK</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns4wm (64 rows)</td>
      <td>3426026</td>
      <td>PAUL H. SNIDER</td>
      <td>PAUL H. SNIDER</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns4wm (64 rows)</td>
      <td>3509877</td>
      <td>TONY<br><br>HODGES</td>
      <td>TONY HODGES</td>
      <td>0.166667</td>
      <td>0.166667</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns4wm (64 rows)</td>
      <td>3581882</td>
      <td>WILLIAM K.<br><br>"BILLY" KUAIWA</td>
      <td>```<br>WILLIAM K. "BILLY" KUAIAWA<br>```</td>
      <td>0.423077</td>
      <td>0.423077</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns4wm (64 rows)</td>
      <td>3662629</td>
      <td>CEC HEFTEL</td>
      <td>```<br>CEC HEFTEL<br>```</td>
      <td>0.800000</td>
      <td>0.800000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns4wm (64 rows)</td>
      <td>3723156</td>
      <td>JOHN WAIHEE</td>
      <td>JOHN WAIHEE</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns516 (18 rows)</td>
      <td>172906</td>
      <td>JOHN WAIHEE<br><br>DELEGATE, DISTRICT 17B</td>
      <td>JOHN WAIHEE<br>DELEGATE, DISTRICT 17B</td>
      <td>0.028571</td>
      <td>0.028571</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns516 (18 rows)</td>
      <td>203770</td>
      <td>RICHARD KAHLE<br><br>Hawaii Tax Director</td>
      <td>RICHARD KAHLE<br>HAWAII TAX DIRECTOR</td>
      <td>0.441176</td>
      <td>0.029412</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns516 (18 rows)</td>
      <td>235269</td>
      <td>BEN CAYETANO (D)<br><br>Lieutenant Governor</td>
      <td>```<br>BEN CAYETANO (D)<br>LIEUTENANT GOVERNOR<br>```</td>
      <td>0.675676</td>
      <td>0.243243</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns516 (18 rows)</td>
      <td>281148</td>
      <td>REP. MICHAEL LIU (R)<br><br>House Minority Leader</td>
      <td>REP. MICHAEL LIU (R)<br>HOUSE MINORITY LEADER</td>
      <td>0.395349</td>
      <td>0.023256</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns516 (18 rows)</td>
      <td>333634</td>
      <td>REP. FRED HEMMINGS (R)<br><br>Candidate for Governor</td>
      <td>```<br>REP. FRED HEMINGS (R)<br>CANDIDATE FOR GOVERNOR<br>```</td>
      <td>0.608696</td>
      <td>0.217391</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns516 (18 rows)</td>
      <td>367134</td>
      <td>SAM SLOM<br><br>Small Business Hawaii</td>
      <td>SAM SLOM<br>SMALL BUSINESS HAWAII</td>
      <td>0.548387</td>
      <td>0.032258</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns516 (18 rows)</td>
      <td>404905</td>
      <td>SEN. RICHARD WONG (D)<br><br>Senate President</td>
      <td>SEN. RICHARD WONG (D)<br>SENATE PRESIDENT</td>
      <td>0.358974</td>
      <td>0.025641</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns516 (18 rows)</td>
      <td>445512</td>
      <td>CHARLES TOGUCHI<br><br>Superintendent of Education</td>
      <td>Charles Toguchi<br>SUPERINTENDENT OF EDUCATION</td>
      <td>0.818182</td>
      <td>0.022727</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns516 (18 rows)</td>
      <td>461395</td>
      <td>KELLY DEAN<br><br>Hawaii Public Television</td>
      <td>KELLY DEAN<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.555556</td>
      <td>0.027778</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns516 (18 rows)</td>
      <td>547781</td>
      <td>JOHN WAIHEE (D)<br><br>Governor</td>
      <td>JOHN WAIHEE (D) GOVERNOR</td>
      <td>0.360000</td>
      <td>0.080000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns516 (18 rows)</td>
      <td>734768</td>
      <td>JOHN WAIHEE (D)<br><br>Governor</td>
      <td>JOHN WAIHEE (D) GOVERNOR</td>
      <td>0.360000</td>
      <td>0.080000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns516 (18 rows)</td>
      <td>1045646</td>
      <td>JOHN WAIHEE (D)<br><br>Governor</td>
      <td>JOHN WAIHEE (D) GOVERNOR</td>
      <td>0.360000</td>
      <td>0.080000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns516 (18 rows)</td>
      <td>1285519</td>
      <td>FRANCINE KENYON<br><br>Hawaii State Coordinating<br><br>Council on Deafness</td>
      <td>FRANCINE KENYON<br>HAWAII STATE COORDINATING COUNCIL ON DEAFNESS</td>
      <td>0.603175</td>
      <td>0.047619</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns516 (18 rows)</td>
      <td>1348649</td>
      <td>FRANK CHONG<br><br>President<br><br>Hawaii Council of Churches</td>
      <td>FRANK CHONG<br>PRESIDENT<br>HAWAII COUNCIL OF CHURCHES</td>
      <td>0.600000</td>
      <td>0.040000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns516 (18 rows)</td>
      <td>1395529</td>
      <td>JERRY BURRIS<br><br>Honolulu Advertiser</td>
      <td>JERRY BURRIS<br>HONOLULU ADVERTISER</td>
      <td>0.515152</td>
      <td>0.030303</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns516 (18 rows)</td>
      <td>1437771</td>
      <td>RICHARD BORRECA<br><br>Honolulu Star-Bulletin</td>
      <td>RICHARD BORREGA<br>HONOLU STAR-BULLETIN</td>
      <td>0.487179</td>
      <td>0.102564</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns516 (18 rows)</td>
      <td>1543377</td>
      <td>JERRY BURRIS<br><br>Honolulu Advertiser</td>
      <td>JERRY BURRIS<br>HONOLULU ADVERTISER</td>
      <td>0.515152</td>
      <td>0.030303</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns516 (18 rows)</td>
      <td>1618151</td>
      <td>RICHARD BORRECA<br><br>Honolulu Star-Bulletin</td>
      <td>RICHARD BORRECA<br>HONOLU STAR-BULLETIN</td>
      <td>0.461538</td>
      <td>0.076923</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-31qftxh5 (6 rows)</td>
      <td>824391</td>
      <td>Joseph M. Souki (D)<br><br>Speaker of the House</td>
      <td>Joseph M. Souki (D)<br>Speaker of the House</td>
      <td>0.024390</td>
      <td>0.024390</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-31qftxh5 (6 rows)</td>
      <td>993126</td>
      <td>Tom Okamura (D)<br><br>House Majority Leader</td>
      <td>```<br>TOM OKAMURA (D)<br>HOUSE MAJORITY LEADER<br>```</td>
      <td>0.868421</td>
      <td>0.236842</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-31qftxh5 (6 rows)</td>
      <td>1362262</td>
      <td>Gene Ward (R)<br><br>House Minority Leader</td>
      <td>Gene Ward (R)<br>House Minority Leader</td>
      <td>0.027778</td>
      <td>0.027778</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-31qftxh5 (6 rows)</td>
      <td>1543644</td>
      <td>Gene Ward (R)<br><br>House Minority Leader</td>
      <td>Gene Ward (R)<br>House Minority Leader</td>
      <td>0.027778</td>
      <td>0.027778</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-31qftxh5 (6 rows)</td>
      <td>2165766</td>
      <td>Reverend Gary Colton</td>
      <td>REVEREND GARY COLTON</td>
      <td>0.750000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-31qftxh5 (6 rows)</td>
      <td>2307140</td>
      <td>Lynne Waters<br><br>Hawaii Public Television</td>
      <td>Lynne Waters<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.526316</td>
      <td>0.026316</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-34sj3z70 (23 rows)</td>
      <td>343277</td>
      <td>Nina Kealiiwahamana</td>
      <td>Nina Kealiiwahamana</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-34sj3z70 (23 rows)</td>
      <td>398765</td>
      <td>Nina Kealiiwahamana</td>
      <td>Nina Kealiiwahamana</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-34sj3z70 (23 rows)</td>
      <td>423657</td>
      <td>KIMO KAHOANO<br><br>Master of Ceremonies</td>
      <td>KIMO KAHOANO<br>Master of Ceremonies</td>
      <td>0.029412</td>
      <td>0.029412</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-34sj3z70 (23 rows)</td>
      <td>464531</td>
      <td>BENJAMIN J. CAYETANO<br><br>Governor</td>
      <td>BENJAMIN J. CAEYETANO<br>GOVERNOR</td>
      <td>0.300000</td>
      <td>0.066667</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-34sj3z70 (23 rows)</td>
      <td>505506</td>
      <td>DONOVAN GABOYA<br><br>Kapolei Elementary<br><br>(6th Grader)</td>
      <td>DONOVAN GABOYA<br>KAPOLEI ELEMENTARY<br>(6th Grader)</td>
      <td>0.354167</td>
      <td>0.041667</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-34sj3z70 (23 rows)</td>
      <td>652019</td>
      <td>KIMO KAHOANO<br><br>Master of Ceremonies</td>
      <td>KIMO KAHOANO<br>Master of Ceremonies</td>
      <td>0.029412</td>
      <td>0.029412</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-34sj3z70 (23 rows)</td>
      <td>756256</td>
      <td>MAZIE K. HIRONO<br><br>Lt. Governor</td>
      <td>MAZIE K. HIRONO<br>LT. GOVERNOR</td>
      <td>0.310345</td>
      <td>0.034483</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-34sj3z70 (23 rows)</td>
      <td>776877</td>
      <td>MAZIE K. HIRONO<br><br>Lt. Governor</td>
      <td>MAZIE K. HIRONO<br>LT. GOVERNOR</td>
      <td>0.310345</td>
      <td>0.034483</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-34sj3z70 (23 rows)</td>
      <td>967134</td>
      <td>MAZIE K. HIRONO<br><br>Lt. Governor</td>
      <td>MAZIE K. HIRONO<br>LT. GOVERNOR</td>
      <td>0.310345</td>
      <td>0.034483</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-34sj3z70 (23 rows)</td>
      <td>1013280</td>
      <td>MAZIE K. HIRONO<br><br>Lt. Governor</td>
      <td>MAZIE K. HIRONO<br>LT. GOVERNOR</td>
      <td>0.310345</td>
      <td>0.034483</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-34sj3z70 (23 rows)</td>
      <td>1143510</td>
      <td>MAZIE K. HIRONO<br><br>Lt. Governor</td>
      <td>MAZIE K. HIRONO<br>LT. GOVERNOR</td>
      <td>0.310345</td>
      <td>0.034483</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-34sj3z70 (23 rows)</td>
      <td>1169503</td>
      <td>MAZIE K. HIRONO<br><br>Lt. Governor</td>
      <td>MAZIE K. HIRONO<br>LT. GOVERNOR</td>
      <td>0.310345</td>
      <td>0.034483</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-34sj3z70 (23 rows)</td>
      <td>1227895</td>
      <td>DONOVAN GABOYA<br><br>Kapolei Elementary<br><br>(6th Grader)</td>
      <td>DONOVAN GABOYA<br>KAPOLEI ELEMENTARY<br>(6th Grader)</td>
      <td>0.354167</td>
      <td>0.041667</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-34sj3z70 (23 rows)</td>
      <td>1262396</td>
      <td>BENJAMIN J. CAYETANO<br><br>Governor</td>
      <td>BENJAMIN J. CAEYETANO<br>GOVERNOR</td>
      <td>0.300000</td>
      <td>0.066667</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-34sj3z70 (23 rows)</td>
      <td>1310277</td>
      <td>BENJAMIN J. CAYETANO<br><br>Governor</td>
      <td>BENJAMIN J. CAEYETANO<br>GOVERNOR</td>
      <td>0.300000</td>
      <td>0.066667</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-34sj3z70 (23 rows)</td>
      <td>1355389</td>
      <td>BENJAMIN J. CAYETANO<br><br>Governor</td>
      <td>BENJAMIN J. CAEYETANO<br>GOVERNOR</td>
      <td>0.300000</td>
      <td>0.066667</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-34sj3z70 (23 rows)</td>
      <td>1388755</td>
      <td>BENJAMIN J. CAYETANO<br><br>Governor</td>
      <td>BENJAMIN J. CAEYETANO<br>GOVERNOR</td>
      <td>0.300000</td>
      <td>0.066667</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-34sj3z70 (23 rows)</td>
      <td>1503403</td>
      <td>BENJAMIN J. CAYETANO<br><br>Governor</td>
      <td>BENJAMIN–J. CAEYETANO<br>GOVERNOR</td>
      <td>0.333333</td>
      <td>0.100000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-34sj3z70 (23 rows)</td>
      <td>1720888</td>
      <td>BENJAMIN J. CAYETANO<br><br>Governor</td>
      <td>BENJAMIN J. CAYETANO<br>GOVERNOR</td>
      <td>0.266667</td>
      <td>0.033333</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-34sj3z70 (23 rows)</td>
      <td>1904505</td>
      <td>BENJAMIN J. CAYETANO<br><br>Governor</td>
      <td>BENJAMIN J. CAEYETANO<br>GOVERNOR</td>
      <td>0.300000</td>
      <td>0.066667</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-34sj3z70 (23 rows)</td>
      <td>1942509</td>
      <td>KIMO KAHOANO<br><br>Master of Ceremonies</td>
      <td>KIMO KAHOANO<br>Master of Ceremonies</td>
      <td>0.029412</td>
      <td>0.029412</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-34sj3z70 (23 rows)</td>
      <td>1966266</td>
      <td>Reverend Yoshiaki Fujitani</td>
      <td>Reverend Yoshihaki Fujitani</td>
      <td>0.038462</td>
      <td>0.038462</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-34sj3z70 (23 rows)</td>
      <td>2029029</td>
      <td>Reverend Yoshiaki Fujitani</td>
      <td>Reverend Yoshihaki Fujitani</td>
      <td>0.038462</td>
      <td>0.038462</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-35t76n5v (17 rows)</td>
      <td>50517</td>
      <td>LESLIE WILCOX<br><br>ELECTION LIVE</td>
      <td>LESLIE WILCOX<br>ELECTION LIVE</td>
      <td>0.035714</td>
      <td>0.035714</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-35t76n5v (17 rows)</td>
      <td>129630</td>
      <td>JERRY ROTHSTEIN<br><br>Spokesman, Save Hapuna<br><br>Initiative Petition (SHIP) Comm.</td>
      <td>JERRY ROTHSTEIN<br>Spokesman, Save Hapuna<br>Initiative Petition (SHIP) Comm.</td>
      <td>0.027397</td>
      <td>0.027397</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-35t76n5v (17 rows)</td>
      <td>260027</td>
      <td>ROBERT E. BETHEA<br><br>Chairman<br><br>People for a Better Hawaii</td>
      <td>ROBERT E. BETHEA<br>Chairman<br>People for a Better Hawaii</td>
      <td>0.037037</td>
      <td>0.037037</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-35t76n5v (17 rows)</td>
      <td>387654</td>
      <td>JERRY ROTHSTEIN<br><br>Spokesman, Save Hapuna<br><br>Initiative Petition (SHIP) Comm.</td>
      <td>JERRY ROTHSTEIN<br>SPOKESMAN, SAVE HAPUNA<br>INITIATIVE PETITION (SHIP) COMM.</td>
      <td>0.506849</td>
      <td>0.027397</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-35t76n5v (17 rows)</td>
      <td>431031</td>
      <td>ROBERT E. BETHEA<br><br>Chairman<br><br>People for a Better Hawaii</td>
      <td>ROBERT E. BETHEA<br>CHAIRMAN<br>PEOPLE FOR A BETTER HAWAII</td>
      <td>0.518519</td>
      <td>0.037037</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-35t76n5v (17 rows)</td>
      <td>639006</td>
      <td>RAYMOND AKI (R)<br><br>Kauai Mayoral Candidate</td>
      <td>RAYMOND AKI (R)<br>KAUAI MAYORAL CANDIDATE</td>
      <td>0.475000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-35t76n5v (17 rows)</td>
      <td>676009</td>
      <td>JOANN YUKIMURA (D)<br><br>Kauai Mayoral Candidate</td>
      <td>JOANN YUKIMURA (D)<br>KAUAI MAYORAL CANDIDATE</td>
      <td>0.441860</td>
      <td>0.023256</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-35t76n5v (17 rows)</td>
      <td>727628</td>
      <td>RAYMOND AKI (R)<br><br>Kauai Mayoral Candidate</td>
      <td>RAYMOND AKI (R)<br>KAUAI MAYORAL CANDIDATE</td>
      <td>0.475000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-35t76n5v (17 rows)</td>
      <td>752886</td>
      <td>JOANN YUKIMURA (D)<br><br>Kauai Mayoral Candidate</td>
      <td>JOANN YUKIMURA (D)<br>KAUAI MAYORAL CANDIDATE</td>
      <td>0.441860</td>
      <td>0.023256</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-35t76n5v (17 rows)</td>
      <td>832533</td>
      <td>ELROY OSORIO (R)</td>
      <td>```<br>ELROY OSORIO (R)<br>```</td>
      <td>0.500000</td>
      <td>0.500000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-35t76n5v (17 rows)</td>
      <td>918519</td>
      <td>DWIGHT TAKAMINE (D)</td>
      <td>DWIGHT TAKAMINE (D)</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-35t76n5v (17 rows)</td>
      <td>1017651</td>
      <td>ELROY OSORIO (R)</td>
      <td>```<br>ELROY OSORIO (R)<br>```</td>
      <td>0.500000</td>
      <td>0.500000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-35t76n5v (17 rows)</td>
      <td>1082649</td>
      <td>DWIGHT TAKAMINE (D)</td>
      <td>DWIGHT TAKAMINE (D)</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-35t76n5v (17 rows)</td>
      <td>1258258</td>
      <td>FRANK FASI (R)</td>
      <td>```<br>FRANK FASI (R)<br>```</td>
      <td>0.571429</td>
      <td>0.571429</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-35t76n5v (17 rows)</td>
      <td>1563397</td>
      <td>JERRY BURRIS<br><br>Politics Editor<br><br>Honolulu Advertiser</td>
      <td>JERRY BURRIS<br>POLITICS EDITOR<br>HONOLULU ADVERTISER</td>
      <td>0.600000</td>
      <td>0.040000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-35t76n5v (17 rows)</td>
      <td>1669136</td>
      <td>JERRY BURRIS<br><br>Politics Editor<br><br>Honolulu Advertiser</td>
      <td>JERRY BURRIS<br>POLITICS EDITOR<br>HONOLULU ADVERTISER</td>
      <td>0.600000</td>
      <td>0.040000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-35t76n5v (17 rows)</td>
      <td>1809142</td>
      <td>LESLIE WILCOX<br><br>ELECTION LIVE</td>
      <td>LESLIE WILCOX<br>ELECTION LIVE</td>
      <td>0.035714</td>
      <td>0.035714</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-37vmd00k (6 rows)</td>
      <td>73774</td>
      <td>NINO J. MARTIN</td>
      <td>NINO J. MARTIN</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-37vmd00k (6 rows)</td>
      <td>235269</td>
      <td>GEORGE STAUFFER<br><br>PRES. STAUFFER & SONS<br><br>WISCONSIN</td>
      <td>GEORGE STAUFFER<br>PRES. STAUFFER & SONS<br>WISCONSIN</td>
      <td>0.040816</td>
      <td>0.040816</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-37vmd00k (6 rows)</td>
      <td>727628</td>
      <td>GEORGE STAUFFER<br><br>PRES. STAUFFER & SONS<br><br>WISCONSIN</td>
      <td>GEORGE STAUFFER<br>PRES. STAUFFER & SONS<br>WISCONSIN</td>
      <td>0.040816</td>
      <td>0.040816</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-37vmd00k (6 rows)</td>
      <td>943010</td>
      <td>JOHN PYLES<br><br>OWNER, HICKORY FARMS, HAWAII</td>
      <td>JOHN PYLES<br>OWNER, HICKORY FARMS, HAWAII</td>
      <td>0.025000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-37vmd00k (6 rows)</td>
      <td>1417751</td>
      <td>JOHN PYLES</td>
      <td>JOHN PYLES</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-37vmd00k (6 rows)</td>
      <td>1512279</td>
      <td>GEORGE STAUFFER</td>
      <td>GEORGE STAUFFER</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-37vmd093 (40 rows)</td>
      <td>88889</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-37vmd093 (40 rows)</td>
      <td>119253</td>
      <td>JOHN WAIHEE (D)<br><br>Governor</td>
      <td>JOHN WAIHEE (D)<br>GOVERNOR</td>
      <td>0.320000</td>
      <td>0.040000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-37vmd093 (40 rows)</td>
      <td>174775</td>
      <td>Rep. SAMUEL LEE (D)<br><br>Vice Chairman<br><br>House Education Committee</td>
      <td>Rep. Samuel Lee (D)<br>Vice Chairman<br>House Education Committee</td>
      <td>0.147541</td>
      <td>0.032787</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-37vmd093 (40 rows)</td>
      <td>185886</td>
      <td>Sen. BERTRAND<br><br>KOBAYASHI (D)<br><br>Chairman, Senate Education Committee</td>
      <td>```<br>SEN. BERTRAND KOBAYASHI (D)<br>CHAIRMAN, SENATE EDUCATION COMMITTEE<br>```</td>
      <td>0.621212</td>
      <td>0.166667</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-37vmd093 (40 rows)</td>
      <td>214281</td>
      <td>Rep. ROD TAM (D)<br><br>Chairman<br><br>House Education Committee</td>
      <td>Rep. ROD TAM (D)<br>Chairman<br>House Education Committee</td>
      <td>0.037736</td>
      <td>0.037736</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-37vmd093 (40 rows)</td>
      <td>255255</td>
      <td>Rep. BOB McEACHERN<br><br>Minnesota Legislator</td>
      <td>Rep. Bob McEachern<br>Minnesota Legislator</td>
      <td>0.225000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-37vmd093 (40 rows)</td>
      <td>295529</td>
      <td>Sen. MIKE McCARTNEY (D)<br><br>Vice Chairman<br><br>Senate Education Committee</td>
      <td>Sen. Mike McCartney (D)<br>Vice Chairman<br>Senate Education Committee</td>
      <td>0.166667</td>
      <td>0.030303</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-37vmd093 (40 rows)</td>
      <td>414281</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-37vmd093 (40 rows)</td>
      <td>447648</td>
      <td>EVAN THOMAS<br><br>Common Cause</td>
      <td>EVAN THOMAS<br>COMMON CAUSE</td>
      <td>0.400000</td>
      <td>0.040000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-37vmd093 (40 rows)</td>
      <td>461128</td>
      <td>PATSY T. MINK<br><br>The Public Reporter</td>
      <td>PATSY T. MINK<br>THE PUBLIC REPORTER</td>
      <td>0.441176</td>
      <td>0.029412</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-37vmd093 (40 rows)</td>
      <td>520521</td>
      <td>Sen. MARY GEORGE (R)<br><br>Senate Minority Leader</td>
      <td>SEN. MARY GEORGE (R)<br>SENATE MINORITY LEADER</td>
      <td>0.454545</td>
      <td>0.022727</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-37vmd093 (40 rows)</td>
      <td>546380</td>
      <td>Rep. PETER APO (D)<br><br>House Majority Floor Leader</td>
      <td>Rep. Peter Apo (D)<br>House Majority Floor Leader</td>
      <td>0.148936</td>
      <td>0.021277</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-37vmd093 (40 rows)</td>
      <td>607007</td>
      <td>JOHN WAIHEE (D)<br><br>Governor</td>
      <td>JOHN WAIHEE (D) GOVERNOR</td>
      <td>0.360000</td>
      <td>0.080000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-37vmd093 (40 rows)</td>
      <td>647014</td>
      <td>Rep. ROLAND KOTANI (D)<br><br>Pearl City/Pacific Palisades</td>
      <td>Rep. Roland Kotani (D)<br>Pearl City/Pacific Palisades</td>
      <td>0.211538</td>
      <td>0.019231</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-37vmd093 (40 rows)</td>
      <td>677010</td>
      <td>Sen. ELOISE TUNGPALAN (D)<br><br>Chairman, Senate Culture<br><br>& Arts Committee</td>
      <td>Sen. Eloise Tungpalan (D)<br>Chairman, Senate Culture & Arts Committee</td>
      <td>0.231884</td>
      <td>0.043478</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-37vmd093 (40 rows)</td>
      <td>751652</td>
      <td>T. DAVID WOO, JR.<br><br>Senate Clerk</td>
      <td>T. DAVID WOO, JR.<br>SENATE CLERK</td>
      <td>0.322581</td>
      <td>0.032258</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-37vmd093 (40 rows)</td>
      <td>778779</td>
      <td>Sen. RICK REED (R)<br><br>Senate Minority Floor Leader</td>
      <td>Sen. Rick Reed (R)<br>Senate Minority Floor Leader</td>
      <td>0.145833</td>
      <td>0.020833</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-37vmd093 (40 rows)</td>
      <td>800400</td>
      <td>Sen. GERALD HAGINO (D)<br><br>Senate Majority Leader</td>
      <td>SEN. GERALD HAGINO (D)<br>SENATE MAJORITY LEADER</td>
      <td>0.434783</td>
      <td>0.021739</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-37vmd093 (40 rows)</td>
      <td>849516</td>
      <td>Sen. RUSSELL BLAIR (D)<br><br>Senate Majority Floor Leader</td>
      <td>SEN. RUSSELL BLAIR (D)<br>SENATE MAJORITY FLOOR LEADER</td>
      <td>0.461538</td>
      <td>0.019231</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-37vmd093 (40 rows)</td>
      <td>898532</td>
      <td>Sen. MAMORU YAMASAKI (D)<br><br>Chairman, Senate Ways &<br><br>Means Committee</td>
      <td>Sen. MAMORU YAMASAKI (D)<br>Chairman, Senate Ways & Means Committee</td>
      <td>0.045455</td>
      <td>0.045455</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-37vmd093 (40 rows)</td>
      <td>917885</td>
      <td>Sen. DONNA IKEDA (D)<br><br>Hawaii Kai/Aina Haina</td>
      <td>Sen. Donna Ikeda (D)<br>Hawaii Kai/Aina Haina</td>
      <td>0.209302</td>
      <td>0.023256</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-37vmd093 (40 rows)</td>
      <td>948782</td>
      <td>Rep. DWIGHT TAKAMINE (D)<br><br>North Hilo/Hamakua</td>
      <td>Rep. DWIGHT TAKAMINE (D)<br>NORTH HILO/HAMAKUA</td>
      <td>0.318182</td>
      <td>0.022727</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-37vmd093 (40 rows)</td>
      <td>1001268</td>
      <td>Rep. DAVID IGE (D)<br><br>Chairman, Economic Dev.<br><br>& Hawaiian Affairs Com.</td>
      <td>Rep. David Ige (D)<br>Chairman, Economic Dev. & Hawaiian Affairs Com.</td>
      <td>0.132353</td>
      <td>0.044118</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-37vmd093 (40 rows)</td>
      <td>1041775</td>
      <td>ROBERT FISHMAN<br><br>Chairman, Waikiki<br><br>Convention Center Authority</td>
      <td>ROBERT FISHMAN<br>Chairman, Waikiki Convention Center Authority</td>
      <td>0.048387</td>
      <td>0.048387</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-37vmd093 (40 rows)</td>
      <td>1080013</td>
      <td>Rep. DAVID IGE (D)<br><br>Chairman, Economic Dev.<br><br>& Hawaiian Affairs Com.</td>
      <td>Rep. David Ige (D)<br>Chairman, Economic Dev. & Hawaiian Affairs Com.</td>
      <td>0.132353</td>
      <td>0.044118</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-37vmd093 (40 rows)</td>
      <td>1142009</td>
      <td>Rep. DWIGHT TAKAMINE (D)<br><br>Chairman, House Labor &<br><br>Public Employment Committee</td>
      <td>Rep. DWIGHT TAKAMINE (D)<br>Chairman, House Labor & Public Employment Committee</td>
      <td>0.038462</td>
      <td>0.038462</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-37vmd093 (40 rows)</td>
      <td>1191525</td>
      <td>Sen. DENNIS NAKASATO (D)<br><br>Chairman, Senate Labor<br><br>& Employment Committee</td>
      <td>SEN. DENNIS NAKAKASATO (D)<br>CHAIRMAN, SENATE LABOR & EMPLOYMENT COMMITTEE</td>
      <td>0.555556</td>
      <td>0.069444</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-37vmd093 (40 rows)</td>
      <td>1234501</td>
      <td>Sen. MIKE McCARTNEY (D)<br><br>Kaneohe/Laie</td>
      <td>SEN. MIKE MCARTNEY (D)<br>KANEOHE/LAIE</td>
      <td>0.351351</td>
      <td>0.054054</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-37vmd093 (40 rows)</td>
      <td>1250651</td>
      <td>Sen. LEHUA FERNANDES<br><br>SALLING (D)<br><br>Chairman<br><br>Senate Transportation Committee</td>
      <td>Sen. Lehua Fernandes<br>SALLING (D)<br>Chairman<br>Senate Transportation - Committee</td>
      <td>0.223684</td>
      <td>0.065789</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-37vmd093 (40 rows)</td>
      <td>1295028</td>
      <td>Sen. LEHUA FERNANDES<br><br>SALLING (D)<br><br>Chairman<br><br>Senate Transportation Committee</td>
      <td>Sen. Lehua Fernandes<br>Sailing (D)<br>Chairman<br>Senate Transportation Committee</td>
      <td>0.276316</td>
      <td>0.052632</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-37vmd093 (40 rows)</td>
      <td>1325259</td>
      <td>JOHN LEWIN<br><br>Director<br><br>State Dept. of Health</td>
      <td>JOHN LEWIN<br>DIRECTOR<br>STATE DEPT. OF HEALTH</td>
      <td>0.534884</td>
      <td>0.046512</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-37vmd093 (40 rows)</td>
      <td>1423390</td>
      <td>DAVIANNA McGREGOR<br><br>Malama I Na Kupuna<br><br>O Hawaii Nei</td>
      <td>DAVIANNA MCGREGOR<br>MALAMA I NA KUPUNA<br>O HAWAI NEI</td>
      <td>0.411765</td>
      <td>0.058824</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-37vmd093 (40 rows)</td>
      <td>1463630</td>
      <td>JOHN WAIHEE (D)<br><br>Governor</td>
      <td>JOHN WAIHEE (D)<br>GOVERNOR</td>
      <td>0.320000</td>
      <td>0.040000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-37vmd093 (40 rows)</td>
      <td>1484151</td>
      <td>Sen. MARY GEORGE (R)<br><br>Senate Minority Leader</td>
      <td>SEN. MARY GEORGE (R)<br>SENATE MINORITY LEADER</td>
      <td>0.454545</td>
      <td>0.022727</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-37vmd093 (40 rows)</td>
      <td>1511144</td>
      <td>Rep. MICHAEL LIU (R)<br><br>House Minority Leader</td>
      <td>Rep. Michael Liu (R)<br>House Minority Leader</td>
      <td>0.209302</td>
      <td>0.023256</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-37vmd093 (40 rows)</td>
      <td>1538906</td>
      <td>Sen. RUSSELL BLAIR (D)<br><br>Senate Majority Floor Leader</td>
      <td>SEN. RUSSELL BLAIR (D)<br>SENATE MAJORITY FLOOR LEADER</td>
      <td>0.461538</td>
      <td>0.019231</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-37vmd093 (40 rows)</td>
      <td>1565766</td>
      <td>JERRY BURRIS<br><br>Honolulu Advertiser</td>
      <td>JERRY BURRIS<br>HONOLU ADVERTISER</td>
      <td>0.515152</td>
      <td>0.090909</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-37vmd093 (40 rows)</td>
      <td>1598398</td>
      <td>RICHARD BORRECA<br><br>Honolulu Star-Bulletin</td>
      <td>RICHARD BORRECA<br>HONOLU STAR-BULLETIN</td>
      <td>0.461538</td>
      <td>0.076923</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-37vmd093 (40 rows)</td>
      <td>1664898</td>
      <td>JERRY BURRIS<br><br>Honolulu Advertiser</td>
      <td>JERRY BURRIS<br>HONOLU ADVERTISER</td>
      <td>0.515152</td>
      <td>0.090909</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-37vmd093 (40 rows)</td>
      <td>1687754</td>
      <td>RICHARD BORRECA<br><br>Honolulu Star-Bulletin</td>
      <td>RICHARD BORRECA<br>HONOLU STAR-BULLETIN</td>
      <td>0.461538</td>
      <td>0.076923</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-418kpws1 (14 rows)</td>
      <td>126126</td>
      <td>PETER CARLISLE<br><br>Deputy Prosecutor</td>
      <td>```<br>PETER CARLISLE<br>Deputy Prosecutor<br>```</td>
      <td>0.272727</td>
      <td>0.272727</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-418kpws1 (14 rows)</td>
      <td>180013</td>
      <td>CAPT. WILLIAM ORNELLAS<br><br>Honolulu Police Dept.</td>
      <td>CAPT. WILLIAM ORNELLAS<br>HONOLULU POLICE DEPT.</td>
      <td>0.355556</td>
      <td>0.022222</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-418kpws1 (14 rows)</td>
      <td>194628</td>
      <td>TIMOTHY WALES<br><br>John Howard Association</td>
      <td>TIMOTHY WALES<br>JOHN HOWARD ASSOCIATION</td>
      <td>0.500000</td>
      <td>0.026316</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-418kpws1 (14 rows)</td>
      <td>227761</td>
      <td>ALFRED SUGA<br><br>Deputy Director, DSSH</td>
      <td>```<br>ALFRED SUGA<br>Deputy Director, DSSH<br>```</td>
      <td>0.264706</td>
      <td>0.264706</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-418kpws1 (14 rows)</td>
      <td>241141</td>
      <td>JAMES MAY<br><br>Nat. Assoc. Social Workers</td>
      <td>JAMES MAY<br>NAT. ASSOC. SOCIAL WORKERS</td>
      <td>0.486486</td>
      <td>0.027027</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-418kpws1 (14 rows)</td>
      <td>597631</td>
      <td>LYNNE WATERS</td>
      <td>LYNNE WATERS</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-418kpws1 (14 rows)</td>
      <td>657524</td>
      <td>HERBERT DIAS<br><br>State Director of Taxation</td>
      <td>```<br>HERBERT DIAS<br>STATE DIRECTOR OF TAXATION<br>```</td>
      <td>0.725000</td>
      <td>0.225000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-418kpws1 (14 rows)</td>
      <td>702503</td>
      <td>KENT KEITH<br><br>Director, DPED</td>
      <td>```<br>KENT KEITH<br>DIRECTOR, DPED<br>```</td>
      <td>0.615385</td>
      <td>0.346154</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-418kpws1 (14 rows)</td>
      <td>751018</td>
      <td>JIM WATTS<br><br>Chamber of Commerce</td>
      <td>JIM WATTS<br>Chamber of Commerce</td>
      <td>0.033333</td>
      <td>0.033333</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-418kpws1 (14 rows)</td>
      <td>790157</td>
      <td>TIM SOGGIN<br><br>Hawn. Sugar Planters<br><br>Association</td>
      <td>TIM SOGGIN<br>HAWN. SUGAR PLANTERS ASSOCIATION</td>
      <td>0.600000</td>
      <td>0.066667</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-418kpws1 (14 rows)</td>
      <td>1455889</td>
      <td>SEN. W. BUDDY SOARES</td>
      <td>SEN. W. BUDDY SOARES</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-418kpws1 (14 rows)</td>
      <td>1503003</td>
      <td>SEN. JOSEPH KURODA<br><br>Majority Leader</td>
      <td>SEN. JOSEPH KURUDA<br>MAJORITY LEADER</td>
      <td>0.400000</td>
      <td>0.057143</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-418kpws1 (14 rows)</td>
      <td>1555255</td>
      <td>SEN. W. BUDDY SOARES</td>
      <td>SEN. W. BUDDY SOARES</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-418kpws1 (14 rows)</td>
      <td>1635502</td>
      <td>SEN. JOSEPH KURODA<br><br>Majority Leader</td>
      <td>SEN. JOSEPH KURUDA<br>MAJORITY LEADER</td>
      <td>0.400000</td>
      <td>0.057143</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-41mgqsz7 (11 rows)</td>
      <td>67901</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-41mgqsz7 (11 rows)</td>
      <td>84251</td>
      <td>CHUCK FREEDMAN<br><br>Governor's Director of<br><br>Communication</td>
      <td>CHUCK FREEDMAN<br>GOVERNOR'S DIRECTOR OF COMMUNICATION</td>
      <td>0.603774</td>
      <td>0.056604</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-41mgqsz7 (11 rows)</td>
      <td>130397</td>
      <td>CHUCK FREEDMAN<br><br>Governor's Director of<br><br>Communication</td>
      <td>CHUCK FREEDMAN<br>GOVERNOR'S DIRECTOR OF COMMUNICATION</td>
      <td>0.603774</td>
      <td>0.056604</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-41mgqsz7 (11 rows)</td>
      <td>181515</td>
      <td>SEN. CLAYTON HEE (D)<br><br>Chair, Senate Judiciary<br><br>Committee</td>
      <td>SEN. CLAYTON HEE (D)<br>Chair, Senate Judiciary Committee</td>
      <td>0.053571</td>
      <td>0.053571</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-41mgqsz7 (11 rows)</td>
      <td>235502</td>
      <td>SEN. MAMORU YAMASAKI (D)<br><br>Chair, Senate Ways and means<br><br>Committee</td>
      <td>SEN. MAMORU YAMASAKI (D)<br>Chair, Senate Ways and Means Committee</td>
      <td>0.061538</td>
      <td>0.046154</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-41mgqsz7 (11 rows)</td>
      <td>273907</td>
      <td>SEN. RICK REED (R)</td>
      <td>```<br>SEN. RICK REED (R)<br>```</td>
      <td>0.444444</td>
      <td>0.444444</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-41mgqsz7 (11 rows)</td>
      <td>295262</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-41mgqsz7 (11 rows)</td>
      <td>352152</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-41mgqsz7 (11 rows)</td>
      <td>393894</td>
      <td>WARREN PRICE<br><br>Attorney General</td>
      <td>WARREN PRICE<br>ATTORNEY GENERAL</td>
      <td>0.466667</td>
      <td>0.033333</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-41mgqsz7 (11 rows)</td>
      <td>448015</td>
      <td>REP. ANDREW LEVIN (D)<br><br>Chair, House Committee on<br><br>Hawaiian Affairs</td>
      <td>```<br>REP ANDREW LEVIN (D)<br>Chair, House Committee on Hawaiian Affairs<br>```</td>
      <td>0.181818</td>
      <td>0.181818</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-41mgqsz7 (11 rows)</td>
      <td>534768</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-44bnzxh7 (20 rows)</td>
      <td>108275</td>
      <td>LESLIE WILCOX<br><br>ELECTION LIVE</td>
      <td>LESLIE WILCOX<br>ELECTION LIVE</td>
      <td>0.035714</td>
      <td>0.035714</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-44bnzxh7 (20 rows)</td>
      <td>270904</td>
      <td>JOHN RADCLIFFE<br><br>Former Congressional Candidate</td>
      <td>JOHN RADCLIFFE<br>FORMER CONGRESSIONAL CANDIDATE</td>
      <td>0.565217</td>
      <td>0.021739</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-44bnzxh7 (20 rows)</td>
      <td>347514</td>
      <td>GERRY KEIR<br><br>Managing Editor<br><br>Honolulu Advertiser</td>
      <td>GERRY KEIR<br>MANAGING EDITOR<br>HONOLULU ADVERTISER</td>
      <td>0.625000</td>
      <td>0.041667</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-44bnzxh7 (20 rows)</td>
      <td>422756</td>
      <td>JOHN RADCLIFFE<br><br>Former Congressional Candidate</td>
      <td>JOHN RADCLIFFE<br>FORMER CONGRESSIONAL CANDIDATE</td>
      <td>0.565217</td>
      <td>0.021739</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-44bnzxh7 (20 rows)</td>
      <td>488522</td>
      <td>GERRY KEIR<br><br>Managing Editor<br><br>Honolulu Advertiser</td>
      <td>GERRY KEIR<br>MANAGING EDITOR<br>HONOLULU ADVERTISER</td>
      <td>0.625000</td>
      <td>0.041667</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-44bnzxh7 (20 rows)</td>
      <td>784151</td>
      <td>NINA BERGLUND<br><br>Election Live</td>
      <td>215<br>Campaign Spending Commission<br>Office of the Lieutenant Governor<br>NINA BERGLUND<br>ELECTION LIVE</td>
      <td>2.785714</td>
      <td>2.428571</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-44bnzxh7 (20 rows)</td>
      <td>801635</td>
      <td>DAN TUTTLE<br><br>Political Analyst</td>
      <td>DAN TUTTLE<br>POLITICAL ANALYST</td>
      <td>0.517241</td>
      <td>0.034483</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-44bnzxh7 (20 rows)</td>
      <td>830030</td>
      <td>ANDREW POEPOE<br><br>Co-Chairman<br><br>Saiki in '88 Committee</td>
      <td>ANDREW POEPOE<br>Co-Chairman<br>SAIKI IN '88 COMMITTEE</td>
      <td>0.320000</td>
      <td>0.040000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-44bnzxh7 (20 rows)</td>
      <td>886153</td>
      <td>DONNA TANOUE<br><br>Mary Bitterman<br><br>Campaign Coordinator</td>
      <td>DONNA TANOUE<br>MARY BITTERMAN<br>CAMPAIGN COORDINATOR</td>
      <td>0.600000</td>
      <td>0.040000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-44bnzxh7 (20 rows)</td>
      <td>1003904</td>
      <td>STAN KOKI (R)</td>
      <td>STAN KOKI (R)</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-44bnzxh7 (20 rows)</td>
      <td>1068902</td>
      <td>STAN KOKI (R)</td>
      <td>STAN KOKI (R)</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-44bnzxh7 (20 rows)</td>
      <td>1126527</td>
      <td>CLAYTON HEE (D)</td>
      <td>CLAYTON HEE (D)</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-44bnzxh7 (20 rows)</td>
      <td>1183016</td>
      <td>CLAYTON HEE (D)</td>
      <td>CLAYTON HEE (D)</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-44bnzxh7 (20 rows)</td>
      <td>1217251</td>
      <td>STAN KOKI (R)</td>
      <td>STAN KOKI (R)</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-44bnzxh7 (20 rows)</td>
      <td>1256757</td>
      <td>CLAYTON HEE (D)</td>
      <td>CLAYTON HEE (D)</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-44bnzxh7 (20 rows)</td>
      <td>1417150</td>
      <td>JERRY BURRIS<br><br>Politics Editor<br><br>Honolulu Advertiser</td>
      <td>JERRY BURRIS<br>POLITICS EDITOR<br>HONOLULU ADVERTISER</td>
      <td>0.600000</td>
      <td>0.040000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-44bnzxh7 (20 rows)</td>
      <td>1513647</td>
      <td>JERRY BURRIS<br><br>Politics Editor<br><br>Honolulu Advertiser</td>
      <td>JERRY BURRIS<br>POLITICS EDITOR<br>HONOLULU ADVERTISER</td>
      <td>0.600000</td>
      <td>0.040000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-44bnzxh7 (20 rows)</td>
      <td>1639139</td>
      <td>JERRY BURRIS<br><br>Politics Editor<br><br>Honolulu Advertiser</td>
      <td>JERRY BURRIS<br>POLITICS EDITOR<br>HONOLULU ADVERTISER</td>
      <td>0.600000</td>
      <td>0.040000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-44bnzxh7 (20 rows)</td>
      <td>1816149</td>
      <td>RICHARD BORRECA<br><br>Government Bureau Chief<br><br>Honolulu Star-Bulletin</td>
      <td>RICHARD BORREGA<br>GOVERNMENT BUREAU CHIEF<br>HONOLULU STAR-BULLETIN</td>
      <td>0.593750</td>
      <td>0.046875</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-44bnzxh7 (20 rows)</td>
      <td>1859259</td>
      <td>LESLIE WILCOX<br><br>ELECTION LIVE</td>
      <td>LESLIE WILCOX<br>ELECTION LIVE</td>
      <td>0.035714</td>
      <td>0.035714</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-45q83h0w (7 rows)</td>
      <td>410644</td>
      <td>ANDREW K. POEPOE<br><br>State Representative</td>
      <td>ANDREW K. POEPOE<br>STATE REPRESENTATIVE</td>
      <td>0.473684</td>
      <td>0.026316</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-45q83h0w (7 rows)</td>
      <td>847014</td>
      <td>JOHN T. USHIJIMA<br><br>Senate President</td>
      <td>```<br>JOHN T USHIMA<br>SENATE PRESIDENT<br>```</td>
      <td>0.735294</td>
      <td>0.352941</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-45q83h0w (7 rows)</td>
      <td>1310644</td>
      <td>JOHN T. USHIJIMA<br><br>Senate President</td>
      <td>JOHN T. USHIJIMA<br>SENATE PRESIDENT</td>
      <td>0.411765</td>
      <td>0.029412</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-45q83h0w (7 rows)</td>
      <td>1533033</td>
      <td>JOHN T. USHIJIMA<br><br>Senate President</td>
      <td>```<br>JOHN T. USHIJIMA<br>SENATE PRESIDENT<br>```</td>
      <td>0.647059</td>
      <td>0.264706</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-45q83h0w (7 rows)</td>
      <td>1697764</td>
      <td>WADSWORTH YEE<br><br>State Senator</td>
      <td>WADSWORTH YEE<br>STATE SENATOR</td>
      <td>0.392857</td>
      <td>0.035714</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-45q83h0w (7 rows)</td>
      <td>2267000</td>
      <td>DUKE T. KAWASAKI<br><br>State Senator</td>
      <td>```<br>DUKE T. KAWASAKI<br>STATE SENATOR<br>```</td>
      <td>0.612903</td>
      <td>0.290323</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-45q83h0w (7 rows)</td>
      <td>2358525</td>
      <td>GEORGE R. ARIYOSHI<br><br>Governor</td>
      <td>GEORGE R. ARIYOSHI<br>GOVERNOR</td>
      <td>0.285714</td>
      <td>0.035714</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-46qz65g2 (37 rows)</td>
      <td>98765</td>
      <td>LESLIE WILCOX<br><br>Hawaii Public Television</td>
      <td>LESLIE WILCOX<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.512821</td>
      <td>0.025641</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-46qz65g2 (37 rows)</td>
      <td>221755</td>
      <td>PAM JAASKO<br><br>The Parent Line</td>
      <td>PAM JAASKO<br>THE PARENT LINE</td>
      <td>0.407407</td>
      <td>0.037037</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-46qz65g2 (37 rows)</td>
      <td>243777</td>
      <td>FRED<br><br>Parent</td>
      <td>FRED PARENT</td>
      <td>0.583333</td>
      <td>0.166667</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-46qz65g2 (37 rows)</td>
      <td>264631</td>
      <td>JONATHAN RIETA<br><br>Parent</td>
      <td>JONATHAN RIETA<br>PARENT</td>
      <td>0.272727</td>
      <td>0.045455</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-46qz65g2 (37 rows)</td>
      <td>381782</td>
      <td>MEREDITH MAEDA<br><br>Kailua High Principal</td>
      <td>MEREDITH MAEDA<br>KAILUA HIGH PRINCIPAL</td>
      <td>0.459459</td>
      <td>0.027027</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-46qz65g2 (37 rows)</td>
      <td>405272</td>
      <td>PAM JAASKO<br><br>The Parent Line</td>
      <td>PAM JAASKO<br>THE PARENT LINE</td>
      <td>0.407407</td>
      <td>0.037037</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-46qz65g2 (37 rows)</td>
      <td>448282</td>
      <td>STEPHEN CHOY, PhD<br><br>Psychologist</td>
      <td>STEPHEN CHOY, PHD<br>PSYCHOLOGIST</td>
      <td>0.419355</td>
      <td>0.032258</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-46qz65g2 (37 rows)</td>
      <td>575776</td>
      <td>KEN YAMAMOTO<br><br>Dept. of Education</td>
      <td>KEN YAMAMOTO<br>DEPT. OF EDUCATION</td>
      <td>0.437500</td>
      <td>0.031250</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-46qz65g2 (37 rows)</td>
      <td>727127</td>
      <td>ROBERTA LORENZO<br><br>Toughlove</td>
      <td>ROBERTA LORENZO<br>TOUGHLOVE</td>
      <td>0.346154</td>
      <td>0.038462</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-46qz65g2 (37 rows)</td>
      <td>878779</td>
      <td>KATHI KREINIK<br><br>Parents Anonymous of Hawaii</td>
      <td>KATHI KREINIK<br>PARENTS ANONYMOUS OF HAWAII</td>
      <td>0.523810</td>
      <td>0.023810</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-46qz65g2 (37 rows)</td>
      <td>1049283</td>
      <td>KATHI KREINIK<br><br>Parents Anonymous of Hawaii</td>
      <td>KATHI KREINIK<br>PARENTS ANONYMOUS OF HAWAII</td>
      <td>0.523810</td>
      <td>0.023810</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-46qz65g2 (37 rows)</td>
      <td>1114648</td>
      <td>STEPHEN CHOY, PhD<br><br>Psychologist</td>
      <td>STEPHEN CHOY, PHD<br>PSYCHOLOGIST</td>
      <td>0.419355</td>
      <td>0.032258</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-46qz65g2 (37 rows)</td>
      <td>1267000</td>
      <td>KEN YAMAMOTO<br><br>Dept. of Education</td>
      <td>KEN YAMAMOTO<br>DEPT. OF EDUCATION</td>
      <td>0.437500</td>
      <td>0.031250</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-46qz65g2 (37 rows)</td>
      <td>1377377</td>
      <td>LESLIE WILCOX<br><br>Hawaii Public Television</td>
      <td>LESLIE WILCOX<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.512821</td>
      <td>0.025641</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-46qz65g2 (37 rows)</td>
      <td>1405405</td>
      <td>ROBERTA LORENZO<br><br>Toughlove</td>
      <td>ROBERTA LORENZO<br>TOUGHLOVE</td>
      <td>0.346154</td>
      <td>0.038462</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-46qz65g2 (37 rows)</td>
      <td>1497030</td>
      <td>KATHI KREINIK<br><br>Parents Anonymous of Hawaii</td>
      <td>KATHI KREINIK<br>PARENTS ANONYMOUS OF HAWAII</td>
      <td>0.523810</td>
      <td>0.023810</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-46qz65g2 (37 rows)</td>
      <td>1603904</td>
      <td>STEPHEN CHOY, PhD<br><br>Psychologist</td>
      <td>STEPHEN CHOY, PHD<br>PSYCHOLOGIST</td>
      <td>0.419355</td>
      <td>0.032258</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-46qz65g2 (37 rows)</td>
      <td>1833767</td>
      <td>CHERYL NISHIOKA</td>
      <td>CHERYL NISHIOKA</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-46qz65g2 (37 rows)</td>
      <td>1851385</td>
      <td>SHAUNA CAMACHO</td>
      <td>Shauna Camacho</td>
      <td>0.785714</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-46qz65g2 (37 rows)</td>
      <td>1869636</td>
      <td>PETER AMMERMAN</td>
      <td>```<br>PETER AMMERMAN<br>```</td>
      <td>0.571429</td>
      <td>0.571429</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-46qz65g2 (37 rows)</td>
      <td>1908375</td>
      <td>MIKE INDIE</td>
      <td>```<br>MIKE INDIE<br>```</td>
      <td>0.800000</td>
      <td>0.800000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-46qz65g2 (37 rows)</td>
      <td>1918018</td>
      <td>ERIN BRUNKE</td>
      <td>ERIN BRUNKE</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-46qz65g2 (37 rows)</td>
      <td>1931398</td>
      <td>PENNY GRAY</td>
      <td>PENNY GRAY</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-46qz65g2 (37 rows)</td>
      <td>1939907</td>
      <td>THERESA ELEFANTE</td>
      <td>THERESA ELEFANTE</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-46qz65g2 (37 rows)</td>
      <td>1950751</td>
      <td>MATTHEW PROHM</td>
      <td>MATTHEW PROHM</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-46qz65g2 (37 rows)</td>
      <td>1963897</td>
      <td>ROBIN CRAMER</td>
      <td>ROBIN CRAMER</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-46qz65g2 (37 rows)</td>
      <td>1969636</td>
      <td>MAILE OSHIRO</td>
      <td>```<br>MAILE OSHIRO<br>```</td>
      <td>0.666667</td>
      <td>0.666667</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-46qz65g2 (37 rows)</td>
      <td>2049149</td>
      <td>KEN YAMAMOTO<br><br>Dept. of Education</td>
      <td>KEN YAMAMOTO<br>DEPT. OF EDUCATION</td>
      <td>0.437500</td>
      <td>0.031250</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-46qz65g2 (37 rows)</td>
      <td>2103136</td>
      <td>KATHI KREINIK<br><br>Parents Anonymous of Hawaii</td>
      <td>KATHI KREINIK<br>PARENTS ANONYMOUS OF HAWAII</td>
      <td>0.523810</td>
      <td>0.023810</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-46qz65g2 (37 rows)</td>
      <td>2217384</td>
      <td>ROBERTA LORENZO<br><br>Toughlove</td>
      <td>ROBERTA LORENZO<br>TOUGHLOVE</td>
      <td>0.346154</td>
      <td>0.038462</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-46qz65g2 (37 rows)</td>
      <td>2659760</td>
      <td>ROBERTA LORENZO<br><br>Toughlove</td>
      <td>ROBERTA LORENZO<br>TOUGHLOVE</td>
      <td>0.346154</td>
      <td>0.038462</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-46qz65g2 (37 rows)</td>
      <td>2794127</td>
      <td>KEN YAMAMOTO<br><br>Dept. of Education</td>
      <td>KEN YAMAMOTO<br>DEPT. OF EDUCATION</td>
      <td>0.437500</td>
      <td>0.031250</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-46qz65g2 (37 rows)</td>
      <td>2845279</td>
      <td>KATHI KREINIK<br><br>Parents Anonymous of Hawaii</td>
      <td>KATHI KREINIK<br>PARENTS ANONYMOUS OF HAWAII</td>
      <td>0.523810</td>
      <td>0.023810</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-46qz65g2 (37 rows)</td>
      <td>3143143</td>
      <td>STEPHEN CHOY, PhD<br><br>Psychologist</td>
      <td>STEPHEN CHOY, PHD<br>PSYCHOLOGIST</td>
      <td>0.419355</td>
      <td>0.032258</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-46qz65g2 (37 rows)</td>
      <td>3298398</td>
      <td>KATHI KREINIK<br><br>Parents Anonymous of Hawaii</td>
      <td>KATHI KREINIK<br>PARENTS ANONYMOUS OF HAWAII</td>
      <td>0.523810</td>
      <td>0.023810</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-46qz65g2 (37 rows)</td>
      <td>3365265</td>
      <td>ROBERTA LORENZO<br><br>Toughlove</td>
      <td>ROBERTA LORENZO<br>TOUGHLOVE</td>
      <td>0.346154</td>
      <td>0.038462</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-46qz65g2 (37 rows)</td>
      <td>3601768</td>
      <td>LESLIE WILCOX<br><br>"Dialog"</td>
      <td>```<br>LESLIE WILCOX "DIALOG"<br>```</td>
      <td>0.652174</td>
      <td>0.434783</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-48sbchm7 (13 rows)</td>
      <td>97397</td>
      <td>LESLIE WILCOX<br><br>Hawaii Public Television</td>
      <td>LESLIE WILCOX<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.512821</td>
      <td>0.025641</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-48sbchm7 (13 rows)</td>
      <td>175876</td>
      <td>JONATHAN DENNIS<br><br>Director, The New Zealand<br><br>Film Archive</td>
      <td>JONATHAN DENNIS<br>DIRECTOR, THE NEW ZEALAND FILM ARCHIVE</td>
      <td>0.517857</td>
      <td>0.053571</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-48sbchm7 (13 rows)</td>
      <td>581381</td>
      <td>WITARINA HARRIS</td>
      <td>WITARINA HARRIS</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-48sbchm7 (13 rows)</td>
      <td>955255</td>
      <td>WITARINA HARRIS</td>
      <td>WITARINA HARRIS</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-48sbchm7 (13 rows)</td>
      <td>1054021</td>
      <td>KEKUNI BLAISDELL, MD</td>
      <td>KEKUNI BLAISDELL, MD</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-48sbchm7 (13 rows)</td>
      <td>1086253</td>
      <td>CHARLES KENN</td>
      <td>```<br>CHARLES KENN<br>```</td>
      <td>0.666667</td>
      <td>0.666667</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-48sbchm7 (13 rows)</td>
      <td>1404404</td>
      <td>JONATHAN DENNIS<br><br>Director, The New Zealand<br><br>Film Archive</td>
      <td>JONATHAN DENNIS<br>DIRECTOR, THE NEW ZEALAND FILM/ARCHIVE</td>
      <td>0.535714</td>
      <td>0.071429</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-48sbchm7 (13 rows)</td>
      <td>1684151</td>
      <td>CHARLES KENN</td>
      <td>CHARLES KENN</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-48sbchm7 (13 rows)</td>
      <td>2502769</td>
      <td>WITARINA HARRIS</td>
      <td>WITARINA HARRIS</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-48sbchm7 (13 rows)</td>
      <td>2540774</td>
      <td>JONATHAN DENNIS<br><br>Director, The New Zealand<br><br>Film Archive</td>
      <td>JONATHAN DENNIS<br>DIRECTOR<br>THE NEW ZEALAND<br>FILM ARCHIVE</td>
      <td>0.535714</td>
      <td>0.071429</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-48sbchm7 (13 rows)</td>
      <td>2834501</td>
      <td>KEKUNI BLAISDELL, MD</td>
      <td>KEKUNI BLASDELL, MD</td>
      <td>0.050000</td>
      <td>0.050000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-48sbchm7 (13 rows)</td>
      <td>2848882</td>
      <td>CHARLES KENN</td>
      <td>```<br>CHARLES KENN<br>```</td>
      <td>0.666667</td>
      <td>0.666667</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-48sbchm7 (13 rows)</td>
      <td>3286520</td>
      <td>JONATHAN DENNIS<br><br>Director, The New Zealand<br><br>Film Archive</td>
      <td>JONATHAN DENNIS<br>DIRECTOR<br>THE NEW ZEALAND<br>FILM ARCHIVE</td>
      <td>0.535714</td>
      <td>0.071429</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-49t1g691 (14 rows)</td>
      <td>85886</td>
      <td>JOE MOOR<br><br>CHANNEL 2 NEWS</td>
      <td>JOE MOORE<br>CHANNEL 2 NEWS</td>
      <td>0.041667</td>
      <td>0.041667</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-49t1g691 (14 rows)</td>
      <td>155022</td>
      <td>GERRY KEIR<br><br>HONOLULU ADVERTISER<br><br>MANAGING EDITOR</td>
      <td>GERRY KEIR<br>HONOLU ADVERTISER<br>MANAGING EDITOR</td>
      <td>0.083333</td>
      <td>0.083333</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-49t1g691 (14 rows)</td>
      <td>237004</td>
      <td>MARY BITTERMAN<br><br>CONGRESSIONAL CANDIDATE</td>
      <td>MARY BITTERMAN<br>CONGRESSIONAL CANDIDATE</td>
      <td>0.025641</td>
      <td>0.025641</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-49t1g691 (14 rows)</td>
      <td>296129</td>
      <td>BLASE HARRIS<br><br>CONGRESSIONAL CANDIDATE</td>
      <td>BLASE HARRIS<br>CONGRESSIONAL CANDIDATE</td>
      <td>0.027027</td>
      <td>0.027027</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-49t1g691 (14 rows)</td>
      <td>358158</td>
      <td>PATRICIA SAIKI<br><br>CONGRESSIONAL CANDIDATE</td>
      <td>PATRICIA SAIKI<br>CONGRESSIONAL CANDIDATE</td>
      <td>0.025641</td>
      <td>0.025641</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-49t1g691 (14 rows)</td>
      <td>440007</td>
      <td>ANNE HARPHAM<br><br>HONOLULU ADVERTISER</td>
      <td>ANNE HARPHAM<br>HONOLULU ADVERTISER</td>
      <td>0.030303</td>
      <td>0.030303</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-49t1g691 (14 rows)</td>
      <td>1032766</td>
      <td>BARBARA MARSHALL<br><br>CHANNEL 2 NEWS</td>
      <td>```<br>BARBARA MARSHALL<br>CHANNEL 2 NEWS<br>```</td>
      <td>0.281250</td>
      <td>0.281250</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-49t1g691 (14 rows)</td>
      <td>1345512</td>
      <td>ANDY YAMAGUCHI<br><br>HONOLULU ADVERTISER</td>
      <td>ANDY YAMAGUCHI<br>HONOLULU ADVERTISER</td>
      <td>0.028571</td>
      <td>0.028571</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-49t1g691 (14 rows)</td>
      <td>1677644</td>
      <td>PATRICIA SAIKI<br><br>CONGRESSIONAL CANDIDATE</td>
      <td>PATRICIA SAIKI<br>CONGRESSIONAL CANDIDATE</td>
      <td>0.025641</td>
      <td>0.025641</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-49t1g691 (14 rows)</td>
      <td>1907007</td>
      <td>MARY BITTERMAN<br><br>CONGRESSIONAL CANDIDATE</td>
      <td>MARY BITTERMAN<br>CONGRESSIONAL CANDIDATE</td>
      <td>0.025641</td>
      <td>0.025641</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-49t1g691 (14 rows)</td>
      <td>2140007</td>
      <td>BLASE HARRIS<br><br>CONGRESSIONAL CANDIDATE</td>
      <td>BLASE HARRIS<br>CONGRESSIONAL ALL CANDIDATE</td>
      <td>0.135135</td>
      <td>0.135135</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-49t1g691 (14 rows)</td>
      <td>3046380</td>
      <td>TRAVIS TOM<br><br>CLASS OF 1989</td>
      <td>TRAVIS TOM<br>CLASS OF 1989</td>
      <td>0.040000</td>
      <td>0.040000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-49t1g691 (14 rows)</td>
      <td>3454521</td>
      <td>JUSTINE ADAMS<br><br>CLASS OF 1990</td>
      <td>JUSTINE ADAMS<br>CLASS OF 1990</td>
      <td>0.035714</td>
      <td>0.035714</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-49t1g691 (14 rows)</td>
      <td>3688755</td>
      <td>BLASE HARRIS<br><br>CONGRESSIONAL CANDIDATE</td>
      <td>BLASE HARRIS<br>CONGRESSIONAL CANDIDATE</td>
      <td>0.027027</td>
      <td>0.027027</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-51vdnjgb (15 rows)</td>
      <td>792125</td>
      <td>Norman Mizuguchi (D)<br><br>Senate President</td>
      <td>NORMAN MIZUGUCHI (D)<br>SENATE PRESIDENT</td>
      <td>0.710526</td>
      <td>0.026316</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-51vdnjgb (15 rows)</td>
      <td>839640</td>
      <td>Reverend Alan Urasaki<br><br>Aiea Hongwanji Church</td>
      <td>Reverend Alan Urasaki<br>Aiea Hongwanji Church</td>
      <td>0.022727</td>
      <td>0.022727</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-51vdnjgb (15 rows)</td>
      <td>926527</td>
      <td>Reverend Alan Urasaki<br><br>Aiea Hongwanji Church</td>
      <td>Reverend Alan Urasaki<br>Aiea Hongwanji Church</td>
      <td>0.022727</td>
      <td>0.022727</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-51vdnjgb (15 rows)</td>
      <td>1162896</td>
      <td>Norman Mizuguchi (D)<br><br>Senate President</td>
      <td>NORMAN MIZUGUCHI (D)<br>SENATE PRESIDENT</td>
      <td>0.710526</td>
      <td>0.026316</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-51vdnjgb (15 rows)</td>
      <td>1229396</td>
      <td>Norman Mizuguchi (D)<br><br>Senate President</td>
      <td>NORMAN MIZUGUCHI (D)<br>SENATE PRESIDENT</td>
      <td>0.710526</td>
      <td>0.026316</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-51vdnjgb (15 rows)</td>
      <td>1336403</td>
      <td>Norman Mizuguchi (D)<br><br>Senate President</td>
      <td>NORMAN MIZUGUCHI (D)<br>SENATE PRESIDENT</td>
      <td>0.710526</td>
      <td>0.026316</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-51vdnjgb (15 rows)</td>
      <td>1558025</td>
      <td>Norman Mizuguchi (D)<br><br>Senate President</td>
      <td>NORMAN MIZUGUCHI (D)<br>SENATE PRESIDENT</td>
      <td>0.710526</td>
      <td>0.026316</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-51vdnjgb (15 rows)</td>
      <td>1846880</td>
      <td>Norman Mizuguchi (D)<br><br>Senate President</td>
      <td>NORMAN MIZUGUCHI (D)<br>SENATE PRESIDENT</td>
      <td>0.710526</td>
      <td>0.026316</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-51vdnjgb (15 rows)</td>
      <td>2025626</td>
      <td>Norman Mizuguchi (D)<br><br>Senate President</td>
      <td>NORMAN MIZUGUCHI (D)<br>SENATE PRESIDENT</td>
      <td>0.710526</td>
      <td>0.026316</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-51vdnjgb (15 rows)</td>
      <td>2139006</td>
      <td>Michael Liu (R)<br><br>Senate Minority Leader</td>
      <td>MICHAEL LIU (R)<br>SENATE-MINORITY LEADER</td>
      <td>0.692308</td>
      <td>0.051282</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-51vdnjgb (15 rows)</td>
      <td>2238906</td>
      <td>Michael Liu (R)<br><br>Senate Minority Leader</td>
      <td>MICHAEL LIU (R)<br>SENATE MINORITY LEADER</td>
      <td>0.666667</td>
      <td>0.025641</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-51vdnjgb (15 rows)</td>
      <td>2362896</td>
      <td>Michael Liu (R)<br><br>Senate Minority Leader</td>
      <td>MICHAEL LIU (R)<br>SENATE MINORITY LEADER</td>
      <td>0.666667</td>
      <td>0.025641</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-51vdnjgb (15 rows)</td>
      <td>3050384</td>
      <td>Dan Boylan<br><br>Hawaii Public Television</td>
      <td>Dan Boylan<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.555556</td>
      <td>0.027778</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-51vdnjgb (15 rows)</td>
      <td>3282282</td>
      <td>Joseph M. Souki (D)<br><br>Speaker of the House</td>
      <td>Joseph M. Souki (D)<br>Speaker of the House</td>
      <td>0.024390</td>
      <td>0.024390</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-51vdnjgb (15 rows)</td>
      <td>3656757</td>
      <td>Joseph M. Souki (D)<br><br>Speaker of the House</td>
      <td>Joseph M. Souki (D)<br>Speaker of the House</td>
      <td>0.024390</td>
      <td>0.024390</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>101902</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>172406</td>
      <td>SEN. ROBERT HERKES (R)</td>
      <td>SEN. ROBERT HERKES (R)</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>196129</td>
      <td>SEN. RON MENOR (D)</td>
      <td>```<br>SEN. RON MENOR (D)<br>```</td>
      <td>0.444444</td>
      <td>0.444444</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>256890</td>
      <td>SEN. MARY-JANE McMURDO (D)</td>
      <td>SEN. MARY-JANE MCMURDO (D)</td>
      <td>0.038462</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>277778</td>
      <td>SEN. JAMES AKI (D)</td>
      <td>SEN. JAMES AKI (D)</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>297764</td>
      <td>SEN. RICHARD WONG (D)</td>
      <td>SEN. RICHARD WONG (D)</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>318652</td>
      <td>TOM SELLECK</td>
      <td>```<br>TOM SELLECK<br>```</td>
      <td>0.727273</td>
      <td>0.727273</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>365032</td>
      <td>TOM SELLECK</td>
      <td>```<br>TOM SELLECK<br>```</td>
      <td>0.727273</td>
      <td>0.727273</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>415516</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>466767</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>481515</td>
      <td>SEN. NORMAN MIZUGUCHI (D)<br><br>Chair, Senate Education<br><br>Committee</td>
      <td>SEN. NORMAN MIZUGUCHI (D)<br>Chair, Senate Education Committee</td>
      <td>0.049180</td>
      <td>0.049180</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>516283</td>
      <td>REP. ROD TAM (D)<br><br>Chair, House Education<br><br>Committee</td>
      <td>```<br>REP ROD TAM (D)<br>Chair, House Education Committee<br>```</td>
      <td>0.235294</td>
      <td>0.235294</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>609276</td>
      <td>REP. ROD TAM (D)<br><br>Chair, House Education<br><br>Committee</td>
      <td>```<br>REP ROD TAM (D)<br>Chair, House Education Committee<br>```</td>
      <td>0.235294</td>
      <td>0.235294</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>638505</td>
      <td>SEN. NORMAN MIZUGUCHI (D)<br><br>Chair, Senate Education<br><br>Committee</td>
      <td>SEN. NORMAN MIZUGUCHI (D)<br>Chair, Senate Education Committee</td>
      <td>0.049180</td>
      <td>0.049180</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>671505</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>739907</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>759259</td>
      <td>GOV. JOHN WAIHEE</td>
      <td>```<br>GOV. JOHN WAIHEE<br>```</td>
      <td>0.500000</td>
      <td>0.500000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>823657</td>
      <td>GOV. JOHN WAIHEE</td>
      <td>```<br>GOVS. JOHN WAIHEE<br>```</td>
      <td>0.562500</td>
      <td>0.562500</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>908275</td>
      <td>GOV. JOHN WAIHEE</td>
      <td>```<br>GOV. JOHN WAIHEE<br>```</td>
      <td>0.500000</td>
      <td>0.500000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>939506</td>
      <td>DONNIS THOMPSON<br><br>Chair, YWCA Leaderluncheon</td>
      <td>DONNIS THOMPSON<br>Chair, YWCA Leaderluncheon</td>
      <td>0.023256</td>
      <td>0.023256</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>1009643</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>DEPARTMENT OF AGRICULTURE<br>STATE OF HAWAII<br>ANIMAL INDUSTRIES<br>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>2.000000</td>
      <td>1.525000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>1018519</td>
      <td>MICHAEL BIRD<br><br>Dog Owner</td>
      <td>MICHAEL BIRD<br>DOG OWNER</td>
      <td>0.304348</td>
      <td>0.043478</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>1063764</td>
      <td>JEFFREY PAUL</td>
      <td>JEFFERY PAUL</td>
      <td>0.166667</td>
      <td>0.166667</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>1152152</td>
      <td>BRUCE ANDERSON<br><br>State Health Department</td>
      <td>BRUCE ANDERSON<br>STATE HEALTH DEPARTMENT</td>
      <td>0.487179</td>
      <td>0.025641</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>1174141</td>
      <td>REP. VIRGINIA ISBELL (D)</td>
      <td>```<br>REP VIRGINIA ISBELL (D)<br>```</td>
      <td>0.375000</td>
      <td>0.375000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>1226627</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>1296129</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>1318018</td>
      <td>MAJOR HERBERT OKEMURA<br><br>Honolulu Police Department</td>
      <td>MAJOR HERBERT OKEMURA<br>HONOLU POLICE DEPARTMENT</td>
      <td>0.448980</td>
      <td>0.061224</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>1338405</td>
      <td>EARL MATSUOKA<br><br>Model State Advisory Group</td>
      <td>EARL MATSUOKA<br>MODEL STATE ADVISORY GROUP</td>
      <td>0.487805</td>
      <td>0.024390</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>1420254</td>
      <td>MAJOR HERBERT OKEMURA<br><br>Honolulu Police Department</td>
      <td>MAJOR HERBERT OKEMURA<br>HONOLU POLICE DEPARTMENT</td>
      <td>0.448980</td>
      <td>0.061224</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>1445512</td>
      <td>SEN. CLAYTON HEE (D)<br><br>Chair, Judiciary Committee</td>
      <td>```<br>SEN. CLAYTON HEE (D)<br>CHAIR, JUDICIARY COMMITTEE<br>```</td>
      <td>0.604167</td>
      <td>0.187500</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>1468135</td>
      <td>EARL MATSUOKA<br><br>Model State Advisory Group</td>
      <td>EARL MATSUOKA<br>MODEL STATE ADVISORY GROUP</td>
      <td>0.487805</td>
      <td>0.024390</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>1540507</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>1560027</td>
      <td>SEN. ELOISE YAMASHITA<br><br>TUNGPALAN (D)</td>
      <td>```<br>SEN. ELOISE YAMASHITA<br>TUNGPALAN (D)<br>```</td>
      <td>0.250000</td>
      <td>0.250000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>1576777</td>
      <td>SEN. CLAYTON HEE (D)<br><br>Chair, Judiciary Committee</td>
      <td>SEN. CLAYTON HEE (D)<br>Chair, Judiciary Committee</td>
      <td>0.020833</td>
      <td>0.020833</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>1600133</td>
      <td>SEN. STEVE COBB (D)</td>
      <td>SEN. STEVE COBB (D)</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>1622256</td>
      <td>JON VAN DYKE<br><br>ATTORNEY</td>
      <td>JON VAN DYKE<br>ATTORNEY</td>
      <td>0.045455</td>
      <td>0.045455</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>1696630</td>
      <td>SEN. BERTRAND KOBAYASHI (D)<br><br>Chair, Senate Health Committee</td>
      <td>SEN. BERTRAND KOBAYASHI (D)<br>Chair, Senate Health Committee</td>
      <td>0.016949</td>
      <td>0.016949</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>1714014</td>
      <td>REP. JIM SHON (D)<br><br>Chair, House Health Committee</td>
      <td>```<br>REP. JIM SHON (D)<br>Chair, House Health Committee<br>```</td>
      <td>0.187500</td>
      <td>0.187500</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>1759893</td>
      <td>SEN. BERTRAND KOBAYASHI (D)<br><br>Chair, Senate Health Committee</td>
      <td>SEN. BERTRAND KOBAYASHI (D)<br>Chair, Senate Health Committee</td>
      <td>0.016949</td>
      <td>0.016949</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>1787521</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>1842776</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>1852519</td>
      <td>REP. ROBERT BUNDA (D)<br><br>Chair, House Ocean, Marine<br><br>Affairs Committee</td>
      <td>REP<br>ROBERT BUNDA<br>(D)<br>Chair, House Ocean, Marine Affairs Committee</td>
      <td>0.088235</td>
      <td>0.088235</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>1888155</td>
      <td>REP. ROBERT BUNDA (D)<br><br>Chair, House Ocean, Marine<br><br>Affairs Committee</td>
      <td>REP<br>ROBERT BUNDA<br>(D)<br>Chair, House Ocean, Marine Affairs Committee</td>
      <td>0.088235</td>
      <td>0.088235</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>1971638</td>
      <td>MURIEL SETO<br><br>Executive Director<br><br>Hawaii's Thousand Friends</td>
      <td>MURIEL SETO<br>EXECUTIVE DIRECTOR<br>HAWAII'S THOUSAND FRIENDS</td>
      <td>0.620690</td>
      <td>0.034483</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>2064531</td>
      <td>SEN. MALAMA SOLOMON (D)</td>
      <td>```<br>SEN. MALAMA SOLOMON (D)<br>```</td>
      <td>0.347826</td>
      <td>0.347826</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>2103770</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>2158025</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>2171271</td>
      <td>SEN. RUSSELL BLAIR (D)</td>
      <td>```<br>SEN. RUSSELL BLAIR (D)<br>```</td>
      <td>0.363636</td>
      <td>0.363636</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>2210377</td>
      <td>SEN. MARY-JANE McMURDO (D)</td>
      <td>```<br>SEN. MARY - JANE MCMURDO (D)<br>```</td>
      <td>0.423077</td>
      <td>0.384615</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>2235002</td>
      <td>ALAN GODA<br><br>Attorney for Jyutaku Ryutsu<br><br>Site Owners</td>
      <td>ALAN GODA<br>Attorney for JYUTAKU RYUTSU<br>Site Owners</td>
      <td>0.254902</td>
      <td>0.039216</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>2313380</td>
      <td>SEN. RICHARD MATSUURA (D)<br><br>Chair, Senate Agriculture <br><br>Committee</td>
      <td>SEN. RICHARD MATSUURA (D)<br>Chair, Senate Agriculture Committee</td>
      <td>0.046875</td>
      <td>0.046875</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>2347648</td>
      <td>SEN. MALAMA SOLOMON (D)</td>
      <td>SEN. MALAMA SOLOMON (D)</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>2444278</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>2460894</td>
      <td>MIKE PEERENBOOM<br><br>Child Protection Services Worker</td>
      <td>MIKE PEERENBOOM<br>Child Protection Services Worker</td>
      <td>0.020408</td>
      <td>0.020408</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>2513780</td>
      <td>LUANNE MURAKAMI<br><br>Child Protection Services Worker</td>
      <td>LUANNE MURAKAMI<br>Child Protection Services Worker</td>
      <td>0.020408</td>
      <td>0.020408</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>2527127</td>
      <td>SEN. MARY-JANE McMURDO (D)<br><br>Chair, Senate Human Services<br><br>Committee</td>
      <td>```<br>SEN. MARY - JANE MCMURDO (D)<br>Chair, Senate Human Services Committee<br>```</td>
      <td>0.208955</td>
      <td>0.194030</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>2545879</td>
      <td>MIKE PEERENBOOM<br><br>Child Protection Services Worker</td>
      <td>MIKE PEERENBOOM<br>Child Protection Services Worker</td>
      <td>0.020408</td>
      <td>0.020408</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>2567501</td>
      <td>WINONA RUBIN<br><br>Dir., State Department of<br><br>Human Services</td>
      <td>WINONA RUBIN<br>DIR., STATE DEPARTMENT OF HUMAN SERVICES</td>
      <td>0.563636</td>
      <td>0.054545</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>2597631</td>
      <td>MIKE PEERENBOOM<br><br>Child Protection Services Worker</td>
      <td>MIKE PEERENBOOM<br>Child Protection Services Worker</td>
      <td>0.020408</td>
      <td>0.020408</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>2621522</td>
      <td>LUANNE MURAKAMI<br><br>Child Protection Services Worker</td>
      <td>LUANNE MURAKAMI<br>Child Protection Services Worker</td>
      <td>0.020408</td>
      <td>0.020408</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>2640641</td>
      <td>WINONA RUBIN<br><br>Dir., State Department of<br><br>Human Services</td>
      <td>WINONA RUBIN<br>DIR., STATE DEPARTMENT OF HUMAN SERVICES</td>
      <td>0.563636</td>
      <td>0.054545</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>2666533</td>
      <td>STUART McKINLEY<br><br>HGEA</td>
      <td>STUART MCKINLEY HGEA</td>
      <td>0.142857</td>
      <td>0.095238</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>2682282</td>
      <td>SEN. MARY-JANE McMURDO (D)<br><br>Chair, Senate Human Services<br><br>Committee</td>
      <td>```<br>SEN. MARY - JANE MCMURDO (D)<br>Chair, Senate Human Services Committee<br>```</td>
      <td>0.208955</td>
      <td>0.194030</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>2745012</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC<br>TELEVISION</td>
      <td>0.525000</td>
      <td>0.050000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>2787654</td>
      <td>REP. REB BELLINGER (D)</td>
      <td>```<br>REP BELLINGER (D)<br>```</td>
      <td>0.454545</td>
      <td>0.454545</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>2798899</td>
      <td>ROGER ULVELING<br><br>Dir., Dept. of Business &<br><br>Economic Development</td>
      <td>ROGER ULVELING<br>DIR, DEPT. OF BUSINESS & ECONOMIC DEVELOPMENT</td>
      <td>0.555556</td>
      <td>0.063492</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>2823757</td>
      <td>REP. ROMY CACHOLA (D)<br><br>Chair, House Tourism Committee</td>
      <td>REP ROMY GACHOLA (D)<br>Chair, House Tourism Committee</td>
      <td>0.056604</td>
      <td>0.056604</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>2846280</td>
      <td>ROGER ULVELING<br><br>Dir., Dept. of Business &<br><br>Economic Development</td>
      <td>ROGER ULVELING<br>DIR, DEPT. OF BUSINESS & ECONOMIC DEVELOPMENT</td>
      <td>0.555556</td>
      <td>0.063492</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>2869503</td>
      <td>SEN. CLAYTON HEE (D)</td>
      <td>SEN. CLAYTON HEE (D)</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>2926627</td>
      <td>REP. ROMY CACHOLA (D)<br><br>Chair, House Tourism Committee</td>
      <td>REP ROMY CACHOLA (D)<br>Chair, House Tourism Committee</td>
      <td>0.037736</td>
      <td>0.037736</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>2970904</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>3027628</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>3053520</td>
      <td>SEN. MARY-JANE McMURDO (D)<br><br>Vice Chair, Senate Tourism<br><br>Committee</td>
      <td>SEN. MARY - JANE MCMURDO (D)<br>VICE CHAIR, SENATE TOURISM COMMITTEE</td>
      <td>0.492308</td>
      <td>0.076923</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>3114014</td>
      <td>SEN. MILTON HOLT (D)<br><br>Chair, Senate Tourism Committee</td>
      <td>SEN. MILTON HOLT (D)<br>Chair, Senate Tourism Committee</td>
      <td>0.018868</td>
      <td>0.018868</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>3145646</td>
      <td>SEN. STEVE COBB (D)</td>
      <td>```<br>SEN. STEVE COBB (D)<br>```</td>
      <td>0.421053</td>
      <td>0.421053</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>3200901</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>3262029</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>3299032</td>
      <td>MARY SHIN<br><br>Central Merchants Assn. of Waikiki</td>
      <td>MARY SHIN<br>Central Merchants Assn. of Waikiki</td>
      <td>0.022222</td>
      <td>0.022222</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>3344278</td>
      <td>MARY SHIN<br><br>Central Merchants Assn. of Waikiki</td>
      <td>MARY SHIN<br>Central Merchants Assn. of Waikiki</td>
      <td>0.022222</td>
      <td>0.022222</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>3378645</td>
      <td>SEN. CLAYTON HEE (D)<br><br>Chair, Senate Judiciary<br><br>Committee</td>
      <td>SEN. CLAYTON HEE (D)<br>Chair, Senate Judiciary Committee</td>
      <td>0.053571</td>
      <td>0.053571</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>3421655</td>
      <td>REP. FRED HEMMINGS (R)</td>
      <td>```<br>REP. FRED HEMINGS (R)<br>```</td>
      <td>0.409091</td>
      <td>0.409091</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5269pfd1 (83 rows)</td>
      <td>3485519</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-58pc8cvz (17 rows)</td>
      <td>89890</td>
      <td>LESLIE WILCOX<br><br>Hawaii Public Television</td>
      <td>LESLIE WILCOX<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.512821</td>
      <td>0.025641</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-58pc8cvz (17 rows)</td>
      <td>156523</td>
      <td>DAN BOYLAN<br><br>Professor of History<br><br>West Oahu College</td>
      <td>DAN BOYLAN<br>Professor of History<br>West Oahu College</td>
      <td>0.039216</td>
      <td>0.039216</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-58pc8cvz (17 rows)</td>
      <td>241642</td>
      <td>GERALD KATO<br><br>Assignment Editor<br><br>KITV News 4</td>
      <td>GERALD KATO<br>ASSIGNMENT EDITOR<br>KITV NEWS 4</td>
      <td>0.441860</td>
      <td>0.046512</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-58pc8cvz (17 rows)</td>
      <td>318018</td>
      <td>JERRY BURRIS<br><br>Politics Editor<br><br>Honolulu Advertiser</td>
      <td>JERRY BURRIS<br>POLITICS EDITOR<br>HONOLULU ADVERTISER</td>
      <td>0.600000</td>
      <td>0.040000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-58pc8cvz (17 rows)</td>
      <td>500033</td>
      <td>DAN BOYLAN<br><br>Professor of History<br><br>West Oahu College</td>
      <td>DAN BOYLAN<br>Professor of History<br>West Oahu College</td>
      <td>0.039216</td>
      <td>0.039216</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-58pc8cvz (17 rows)</td>
      <td>560027</td>
      <td>JERRY BURRIS<br><br>Politics Editor<br><br>Honolulu Advertiser</td>
      <td>JERRY BURRIS<br>POLITICS EDITOR<br>HONOLULU ADVERTISER</td>
      <td>0.600000</td>
      <td>0.040000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-58pc8cvz (17 rows)</td>
      <td>604271</td>
      <td>RICHARD BORRECA<br><br>Political Bureau Chief<br><br>Honolulu Star-Bulletin</td>
      <td>RICHARD BORRECA<br>POLITICAL BUREAU CHIEF<br>HONOLU STAR-BULLETIN</td>
      <td>0.571429</td>
      <td>0.063492</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-58pc8cvz (17 rows)</td>
      <td>821889</td>
      <td>RICHARD BORRECA<br><br>Political Bureau Chief<br><br>Honolulu Star-Bulletin</td>
      <td>RICHARD BORRECA<br>POLITICAL BUREAU CHIEF<br>HONOLULU STAR-BULLETIN</td>
      <td>0.571429</td>
      <td>0.031746</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-58pc8cvz (17 rows)</td>
      <td>972639</td>
      <td>RICHARD BORRECA<br><br>Political Bureau Chief<br><br>Honolulu Star-Bulletin</td>
      <td>RICHARD BORRECA<br>POLITICAL BUREAU CHIEF<br>HONOLULU STAR-BULLETIN</td>
      <td>0.571429</td>
      <td>0.031746</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-58pc8cvz (17 rows)</td>
      <td>1013146</td>
      <td>JERRY BURRIS<br><br>Politics Editor<br><br>Honolulu Advertiser</td>
      <td>JERRY BURRIS<br>POLITICS EDITOR<br>HONOLULU ADVERTISER</td>
      <td>0.600000</td>
      <td>0.040000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-58pc8cvz (17 rows)</td>
      <td>1087654</td>
      <td>DAN BOYLAN<br><br>Professor of History<br><br>West Oahu College</td>
      <td>DAN BOYLAN<br>Professor of History<br>West Oahu College</td>
      <td>0.039216</td>
      <td>0.039216</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-58pc8cvz (17 rows)</td>
      <td>1269136</td>
      <td>Kelly Dean<br><br>KITV 4 NEWS</td>
      <td>```<br>KITV NEWS<br>KELLY DEAN<br>```</td>
      <td>1.043478</td>
      <td>1.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-58pc8cvz (17 rows)</td>
      <td>1291391</td>
      <td>LYNNE WATERS</td>
      <td>LYNNE WATERS</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-58pc8cvz (17 rows)</td>
      <td>1334401</td>
      <td>KELLY DEAN</td>
      <td>KELLY DEAN</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-58pc8cvz (17 rows)</td>
      <td>1473140</td>
      <td>KELLY DEAN</td>
      <td>KELLY DEAN</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-58pc8cvz (17 rows)</td>
      <td>1535135</td>
      <td>LYNNE WATERS</td>
      <td>LYNNE WATERS</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-58pc8cvz (17 rows)</td>
      <td>1692759</td>
      <td>KELLY DEAN</td>
      <td>KELLY DEAN</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-59c5b5gq (11 rows)</td>
      <td>220254</td>
      <td>DAN BOYLAN<br><br>Hawaii Public Television</td>
      <td>DAN BOYLAN<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.555556</td>
      <td>0.027778</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-59c5b5gq (11 rows)</td>
      <td>327528</td>
      <td>Ronald T. Y. Moon<br><br>Chief Justice</td>
      <td>RONALD TY. MOON<br>CHIEF JUSTICE</td>
      <td>0.656250</td>
      <td>0.093750</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-59c5b5gq (11 rows)</td>
      <td>645779</td>
      <td>Joseph M. Souki (D)<br><br>Speaker of the House</td>
      <td>Joseph M. Souki (D)<br>Speaker of the House</td>
      <td>0.024390</td>
      <td>0.024390</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-59c5b5gq (11 rows)</td>
      <td>924892</td>
      <td>Joseph M. Souki (D)<br><br>Speaker of the House</td>
      <td>Joseph M. Souki (D)<br>Speaker of the House</td>
      <td>0.024390</td>
      <td>0.024390</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-59c5b5gq (11 rows)</td>
      <td>1053654</td>
      <td>Joseph M. Souki (D)<br><br>Speaker of the House</td>
      <td>Joseph M. Souki (D)<br>Speaker of the House</td>
      <td>0.024390</td>
      <td>0.024390</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-59c5b5gq (11 rows)</td>
      <td>1411645</td>
      <td>Joseph M. Souki (D)<br><br>Speaker of the House</td>
      <td>Joseph M. Souki (D)<br>Speaker of the House</td>
      <td>0.024390</td>
      <td>0.024390</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-59c5b5gq (11 rows)</td>
      <td>1779379</td>
      <td>Joseph M. Souki (D)<br><br>Speaker of the House</td>
      <td>Joseph M. Souki (D) Speaker of the House</td>
      <td>0.048780</td>
      <td>0.048780</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-59c5b5gq (11 rows)</td>
      <td>2146146</td>
      <td>Gene Ward (R)<br><br>House Minority Leader</td>
      <td>Gene Ward (R)<br>House Minority Leader</td>
      <td>0.027778</td>
      <td>0.027778</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-59c5b5gq (11 rows)</td>
      <td>2648515</td>
      <td>Gene Ward (R)<br><br>House Minority Leader</td>
      <td>Gene Ward (R)<br>House Minority Leader</td>
      <td>0.027778</td>
      <td>0.027778</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-59c5b5gq (11 rows)</td>
      <td>2831131</td>
      <td>Tom Okamura (D)<br><br>House Majority Leader</td>
      <td>```<br>TOM OKAMURA (D) HOUSE MAJORITY LEADER<br>```</td>
      <td>0.894737</td>
      <td>0.263158</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-59c5b5gq (11 rows)</td>
      <td>2952653</td>
      <td>Tom Okamura (D)<br><br>House Majority Leader</td>
      <td>```<br>TOM OKAMURA (D) HOUSE MAJORITY LEADER<br>```</td>
      <td>0.894737</td>
      <td>0.263158</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n305 (25 rows)</td>
      <td>96129</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Edition</td>
      <td>LYNETTE LO TOM HAWAII EDITION</td>
      <td>0.433333</td>
      <td>0.066667</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n305 (25 rows)</td>
      <td>137504</td>
      <td>MARK HUBBARD<br><br>President<br><br>Kauai Chamber of Commerce</td>
      <td>MARK HUBBARD<br>PRESIDENT<br>KAULI CHAMBER OF COMMERCE</td>
      <td>0.580000</td>
      <td>0.060000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n305 (25 rows)</td>
      <td>173774</td>
      <td>TOM SHIGEMOTO<br><br>Kauai Planning Director</td>
      <td>```<br>TOM SHIGEMOTO<br>KAULI PLANNING DIRECTOR<br>```</td>
      <td>0.710526</td>
      <td>0.263158</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n305 (25 rows)</td>
      <td>228028</td>
      <td>TOM CONTRADES<br><br>Kauai Planning Commission</td>
      <td>```<br>TOM CONTRADES<br>KAULI PLANNING COMMISSION<br>```</td>
      <td>0.725000</td>
      <td>0.250000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n305 (25 rows)</td>
      <td>238505</td>
      <td>ANNETTE CASSIDY<br><br>President<br><br>Thousand Friends of Kauai</td>
      <td>```<br>ANNETTE CASSIDY<br>PRESIDENT<br>THOUSAND FRIENDS OF KAULA<br>```</td>
      <td>0.698113</td>
      <td>0.207547</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n305 (25 rows)</td>
      <td>267267</td>
      <td>TOM CONTRADES<br><br>Kauai Planning Commission</td>
      <td>```<br>TOM CONTRADES<br>KAULI PLANNING COMMISSION<br>```</td>
      <td>0.725000</td>
      <td>0.250000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n305 (25 rows)</td>
      <td>275008</td>
      <td>MARK HUBBARD<br><br>President<br><br>Kauai Chamber of Commerce</td>
      <td>MARK HUBBARD<br>PRESIDENT<br>KAUAL CHAMBER OF COMMERCE</td>
      <td>0.580000</td>
      <td>0.060000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n305 (25 rows)</td>
      <td>327895</td>
      <td>TONY KUNIMURA<br><br>Former Kauai Mayor</td>
      <td>TONY KUNIMURA<br>FORMER KAUAI MAYOR</td>
      <td>0.424242</td>
      <td>0.030303</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n305 (25 rows)</td>
      <td>353387</td>
      <td>ANNETTE CASSIDY<br><br>President<br><br>Thousand Friends of Kauai</td>
      <td>```<br>ANNETTE CASSIDY<br>PRESIDENT<br>THOUSAND FRIENDS OF KAULA<br>```</td>
      <td>0.698113</td>
      <td>0.207547</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n305 (25 rows)</td>
      <td>368001</td>
      <td>MARK HUBBARD<br><br>President<br><br>Kauai Chamber of Commerce</td>
      <td>MARK HUBBARD<br>PRESIDENT<br>KAUAL CHAMBER OF COMMERCE</td>
      <td>0.580000</td>
      <td>0.060000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n305 (25 rows)</td>
      <td>380380</td>
      <td>TONY KUNIMURA<br><br>Former Kauai Mayor</td>
      <td>TONY KUNIMURA<br>FORMER KAUAI MAYOR</td>
      <td>0.424242</td>
      <td>0.030303</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n305 (25 rows)</td>
      <td>416383</td>
      <td>MAXINE CORREA (D)<br><br>Kauai Council Chair</td>
      <td>MAXINE CORREA (D)<br>KAUAI COUNCIL CHAIR</td>
      <td>0.394737</td>
      <td>0.026316</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n305 (25 rows)</td>
      <td>452653</td>
      <td>JOANN YUKIMURA (D)<br><br>Mayor of Kauai</td>
      <td>JOANN YUKIMURA (D)<br>MAYOR OF KAUAI</td>
      <td>0.323529</td>
      <td>0.029412</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n305 (25 rows)</td>
      <td>588021</td>
      <td>JOANN YUKIMURA (D)<br><br>Mayor of Kauai</td>
      <td>JOANN YUKIMURA (D)<br>MAYOR OF KAUAI</td>
      <td>0.323529</td>
      <td>0.029412</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n305 (25 rows)</td>
      <td>723023</td>
      <td>JOANN YUKIMURA (D)<br><br>Mayor of Kauai</td>
      <td>JOANN YUKIMURA (D)<br>MAYOR OF KAUAI</td>
      <td>0.323529</td>
      <td>0.029412</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n305 (25 rows)</td>
      <td>991892</td>
      <td>AMEFIL AGBAYANI<br><br>Chairman<br><br>Civil Rights Commission</td>
      <td>AMEFIL AGABAYANI<br>CHAIRMAN<br>CIVIL RIGHTS COMMISSION</td>
      <td>0.560000</td>
      <td>0.060000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n305 (25 rows)</td>
      <td>1002402</td>
      <td>ELIZABETH FUJIWARA<br><br>Civil Rights Attorney</td>
      <td>ELIZABETH FUJIWARA<br>CIVIL RIGHTS ATTORNEY</td>
      <td>0.414634</td>
      <td>0.024390</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n305 (25 rows)</td>
      <td>1046146</td>
      <td>JOHN KNOREK<br><br>Corporate Attorney</td>
      <td>JOHN KNOREK<br>CORPORATE ATTORNEY</td>
      <td>0.516129</td>
      <td>0.032258</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n305 (25 rows)</td>
      <td>1072272</td>
      <td>ELIZABETH FUJIWARA<br><br>Civil Rights Attorney</td>
      <td>ELIZABETH FUJIWARA<br>CIVIL RIGHTS ATTORNEY</td>
      <td>0.414634</td>
      <td>0.024390</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n305 (25 rows)</td>
      <td>1103904</td>
      <td>LINDA TSEU<br><br>Executive Director<br><br>Civil Rights Commission</td>
      <td>Linda Tseu<br>Executive Director<br>Civil Rights Commission</td>
      <td>0.163636</td>
      <td>0.036364</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n305 (25 rows)</td>
      <td>1156890</td>
      <td>VERA BENEDEK<br><br>Hawaii Public Television</td>
      <td>VERA BENEDEK<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.526316</td>
      <td>0.026316</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n305 (25 rows)</td>
      <td>1168402</td>
      <td>AMEFIL AGBAYANI<br><br>Chairman<br><br>Civil Rights Commission</td>
      <td>AMEFIL AGABAYANI<br>CHAIRMAN<br>CIVIL RIGHTS COMMISSION</td>
      <td>0.560000</td>
      <td>0.060000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n305 (25 rows)</td>
      <td>1259760</td>
      <td>RICHARD BORRECA<br><br>Honolulu Star-Bulletin</td>
      <td>RICHARD BORREGA<br>HONOLU STAR-BULLETIN</td>
      <td>0.487179</td>
      <td>0.102564</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n305 (25 rows)</td>
      <td>1444278</td>
      <td>JERRY BURRIS<br><br>Honolulu Advertiser</td>
      <td>JERRY BURRIS<br>HONOLULU ADVERTISER</td>
      <td>0.515152</td>
      <td>0.030303</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n305 (25 rows)</td>
      <td>1454154</td>
      <td>RICHARD BORRECA<br><br>Honolulu Star-Bulletin</td>
      <td>RICHARD BORREGA<br>HONOLU STAR-BULLETIN</td>
      <td>0.487179</td>
      <td>0.102564</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>62629</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>83383</td>
      <td>REP. BRIAN TANIGUCHI (D)</td>
      <td>```<br>REP. BRIAN TANIGUCHI (D)<br>```</td>
      <td>0.333333</td>
      <td>0.333333</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>137137</td>
      <td>REP. BRIAN TANIGUCHI (D)</td>
      <td>```<br>REP. BRIAN TANIGUCHI (D)<br>```</td>
      <td>0.333333</td>
      <td>0.333333</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>169770</td>
      <td>SEN. MAMORU YAMASAKI (D)</td>
      <td>```<br>SEN. MAMORU YAMASAKI (D)<br>```</td>
      <td>0.333333</td>
      <td>0.333333</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>233267</td>
      <td>SEN. MAMORU YAMASAKI (D)</td>
      <td>```<br>SEN. MAMORU YAMASAKI (D)<br>```</td>
      <td>0.333333</td>
      <td>0.333333</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>253520</td>
      <td>REP. BRIAN TANIGUCHI (D)</td>
      <td>```<br>REP. BRIAN TANIGUCHI (D)<br>```</td>
      <td>0.333333</td>
      <td>0.333333</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>297631</td>
      <td>SEN. MAMORU YAMASAKI (D)</td>
      <td>```<br>SEN. MAMORU YAMASAKI (D)<br>```</td>
      <td>0.333333</td>
      <td>0.333333</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>315015</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>379012</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>390257</td>
      <td>SEN. RUSSELL BLAIR (D)<br><br>Chair, Government Operations<br><br>Committee</td>
      <td>SEN. RUSSELL BLAIR (D)<br>Chair, Government Operations Committee</td>
      <td>0.047619</td>
      <td>0.047619</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>435769</td>
      <td>SEN. RUSSELL BLAIR (D)<br><br>Chair, Government Operations<br><br>Committee</td>
      <td>SEN. RUSSELL BLAIR (D)<br>Chair, Government Operations Committee</td>
      <td>0.047619</td>
      <td>0.047619</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>477377</td>
      <td>REBECCA SENUTOVITCH<br><br>American Association of<br><br>University Women</td>
      <td>REBECCA SENUTOVITCH<br>AMERICAN ASSOCIATION OF UNIVERSITY WOMEN</td>
      <td>0.564516</td>
      <td>0.048387</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>505138</td>
      <td>BUCK BUCHWACH<br><br>Honolulu Advertiser</td>
      <td>BUCK BUCHWACH<br>HONOLU ADVERTISER</td>
      <td>0.500000</td>
      <td>0.088235</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>529530</td>
      <td>G. A. "RED" MORRIS</td>
      <td>G.A. "Red" Morris</td>
      <td>0.444444</td>
      <td>0.055556</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>547781</td>
      <td>JANICE WOLF<br><br>Admin. Director State Judiciary</td>
      <td>JANICE WOLF<br>Admin. Director<br>State Judiciary</td>
      <td>0.045455</td>
      <td>0.045455</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>578278</td>
      <td>JAY SCHARF<br><br>Common Cause Hawaii</td>
      <td>JAY SCHARF<br>COMMON CAUSE HAWAII</td>
      <td>0.483871</td>
      <td>0.032258</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>603003</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>654021</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>675008</td>
      <td>DANTE CARPENTER<br><br>Hawaii County Mayor</td>
      <td>DANTE CARPENTER<br>HAWAII COUNTY MAYOR</td>
      <td>0.416667</td>
      <td>0.027778</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>697264</td>
      <td>HANNIBAL TAVARES<br><br>Maui County Mayor</td>
      <td>HANNIBAL TAVARES<br>MAUI COUNTY MAYOR</td>
      <td>0.371429</td>
      <td>0.028571</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>706006</td>
      <td>SPENCER KALANI SCHUTTE<br><br>Hawaii County Councilmember</td>
      <td>SPENCER KALANI SCHUTTE<br>HAWAII COUNTY COUNCILMEMBER</td>
      <td>0.450980</td>
      <td>0.019608</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>742876</td>
      <td>JOSEPH CONANT<br><br>Dir., State Housing Finance<br><br>& Development Corp.</td>
      <td>JOSEPH CONANT<br>DIR, STATE HOUSING FINANCE<br>&-DEVELOPMENT CORP.</td>
      <td>0.555556</td>
      <td>0.063492</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>782282</td>
      <td>STANLEY KAWAGUCHI<br><br>Consulting Engineers Council</td>
      <td>STANLEY KAWAGUCHI<br>CONSULTING ENGINEERS COUNCIL</td>
      <td>0.510638</td>
      <td>0.021277</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>797631</td>
      <td>DONNA MERCADO KIM<br><br>Honolulu City Councilmember</td>
      <td>DONNA MERCADO KIM<br>HONOLULU CITY COUNCILMEMBER</td>
      <td>0.500000</td>
      <td>0.021739</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>819520</td>
      <td>JOANN YUKIMURA<br><br>Kauai County Councilmember</td>
      <td>JOANNY YUKIMURA<br>KAUAI COUNTY COUNCILMEMBER</td>
      <td>0.547619</td>
      <td>0.047619</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>848649</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>907641</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>922022</td>
      <td>SEN. RUSSELL BLAIR (D)</td>
      <td>```<br>SEN. RUSSELL BLAIR (D)<br>```</td>
      <td>0.363636</td>
      <td>0.363636</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>942776</td>
      <td>REP. DWIGHT TAKAMINE (D)<br><br>Chair, House Labor Committee</td>
      <td>```<br>REP DWIGHT TAKAMINE (D)<br>Chair, House Labor Committee<br>```</td>
      <td>0.185185</td>
      <td>0.185185</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>965132</td>
      <td>SEN. DENNIS NAKASOTO (D)<br><br>Chair, Senate Labor Committee</td>
      <td>SEN. DENNIS NAKASATO (D)<br>CHAIR, SENATE LABOR COMMITTEE</td>
      <td>0.418182</td>
      <td>0.036364</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>1033267</td>
      <td>SEN. DENNIS NAKASOTO (D)<br><br>Chair, Senate Labor Committee</td>
      <td>SEN. DENNIS NAKASATO (D)<br>CHAIR, SENATE LABOR COMMITTEE</td>
      <td>0.418182</td>
      <td>0.036364</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>1042276</td>
      <td>REP. DWIGHT TAKAMINE (D)<br><br>Chair, House Labor Committee</td>
      <td>```<br>REP: DWIGHT TAKAMINE (D)<br>Chair, House Labor Committee<br>```</td>
      <td>0.185185</td>
      <td>0.185185</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>1116383</td>
      <td>REP. DWIGHT TAKAMINE (D)<br><br>Chair, House Labor Committee</td>
      <td>```<br>REP<br>DWIGHT TAKAMINE<br>(D)<br>Chair House Labor Committee<br>```</td>
      <td>0.240741</td>
      <td>0.240741</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>1135769</td>
      <td>SEN. DENNIS NAKASOTO (D)<br><br>Chair, Senate Labor Committee</td>
      <td>SEN. DENNIS NAKASATO (D)<br>CHAIR, SENATE LABOR COMMITTEE</td>
      <td>0.418182</td>
      <td>0.036364</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>1153654</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>1218652</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>1233033</td>
      <td>REP. PETER APO (D)</td>
      <td>```<br>REP. PETER APO (D)<br>```</td>
      <td>0.444444</td>
      <td>0.444444</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>1363530</td>
      <td>SEN. JAMES AKI (D)<br><br>Chair, Senate Housing Committee</td>
      <td>SEN. JAMES AKI (D)<br>CHAIR, SENATE HOUSING COMMITTEE</td>
      <td>0.470588</td>
      <td>0.019608</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>1449883</td>
      <td>SEN. JAMES AKI (D)<br><br>Chair, Senate Housing Committee</td>
      <td>SEN. JAMES AKI (D)<br>CHAIR, SENATE HOUSING COMMITTEE</td>
      <td>0.470588</td>
      <td>0.019608</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>1468635</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>1524758</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>1555656</td>
      <td>LT. GOV. BEN CAYETANO<br><br>Chief Election Officer</td>
      <td>LT. GOV. BEN CAEYETANO<br>CHIEF ELECTION OFFICER</td>
      <td>0.422222</td>
      <td>0.044444</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>1600000</td>
      <td>GEOFFREY RYAN<br><br>Business Records Corp.</td>
      <td>GEOFFREY RYAN<br>BUSINESS RECORDS CORP.</td>
      <td>0.459459</td>
      <td>0.027027</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>1611778</td>
      <td>MARK LANGER<br><br>American Information Systems<br><br>Corporation</td>
      <td>MARK LANGER<br>AMERICAN INFORMATION SYSTEMS CORPORATION</td>
      <td>0.666667</td>
      <td>0.055556</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>1692125</td>
      <td>LT. GOV. BEN CAYETANO<br><br>Chief Election Officer</td>
      <td>LT. GOV. BEN CAEYETANO<br>CHIEF ELECTION OFFICER</td>
      <td>0.422222</td>
      <td>0.044444</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>1726894</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC: TELEVISION</td>
      <td>0.525000</td>
      <td>0.050000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>1786520</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>1836637</td>
      <td>SEN. MALAMA SOLOMON (D)</td>
      <td>SEN. MALAMA SOLOMON (D)</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>2000400</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>2060027</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>2076009</td>
      <td>SEN. STEVE COBB (D)<br><br>Chair, Senate Consumer<br><br>Protection Committee</td>
      <td>SEN. STEVE COBB (D)<br>Chair, Senate Consumer Protection Committee</td>
      <td>0.046154</td>
      <td>0.046154</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>2154388</td>
      <td>SEN. STEVE COBB (D)<br><br>Chair, Senate Consumer<br><br>Protection Committee</td>
      <td>SEN. STEVE COBB (D)<br>Chair, Senate Consumer Protection Committee</td>
      <td>0.046154</td>
      <td>0.046154</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>2237137</td>
      <td>SEN. STEVE COBB (D)<br><br>Chair, Senate Consumer<br><br>Protection Committee</td>
      <td>SEN. STEVE COBB (D)<br>Chair, Senate Consumer Protection Committee</td>
      <td>0.046154</td>
      <td>0.046154</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>2252653</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>2311879</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>2339273</td>
      <td>SEN. TONY CHANG (D)</td>
      <td>SEN. TONY CHANG (D)</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>2425759</td>
      <td>SEN. RICK REED (R)</td>
      <td>```<br>SEN. RICK REED (R)<br>```</td>
      <td>0.444444</td>
      <td>0.444444</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>2450751</td>
      <td>SEN. ELOISE TUNGPALAN (D)</td>
      <td>SEN. ELOISE TUNGPalan (D)</td>
      <td>0.160000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>2486386</td>
      <td>SEN. TONY CHANG (D)</td>
      <td>SEN. TONY CHANG (D)</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>2506006</td>
      <td>SEN. ELOISE TUNGPALAN (D)</td>
      <td>SEN. ELOISE TUNG'PALAN (D)</td>
      <td>0.040000</td>
      <td>0.040000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>2517150</td>
      <td>SEN. RICK REED (R)</td>
      <td>```<br>SEN. RICK REED (R)<br>```</td>
      <td>0.444444</td>
      <td>0.444444</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>2532132</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>2595762</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>2608876</td>
      <td>SEN. MARY GEORGE (R)<br><br>Senate Minority Leader</td>
      <td>SEN. MARY GEORGE (R)<br>SENATE MINORITY LEADER</td>
      <td>0.409091</td>
      <td>0.022727</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>2623257</td>
      <td>SEN. ELOISE TUNGPALAN (D)</td>
      <td>SEN. ELOISE TUNGAPALAN (D)</td>
      <td>0.040000</td>
      <td>0.040000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>2681281</td>
      <td>SEN. STEVE COBB (D)</td>
      <td>SEN. STEVE COBB (D)</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>2698131</td>
      <td>SEN. ELOISE TUNGPALAN (D)</td>
      <td>SEN. ELOISE TUNGAPALAN (D)</td>
      <td>0.040000</td>
      <td>0.040000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>2785886</td>
      <td>SEN. STEVE COBB (D)</td>
      <td>```<br>SEN. STEVE COBB (D)<br>```</td>
      <td>0.421053</td>
      <td>0.421053</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>2801902</td>
      <td>SEN. MARY GEORGE (R)<br><br>Senate Minority Leader</td>
      <td>SEN. MARY GEORGE (R)<br>SENATE MINORITY LEADER</td>
      <td>0.409091</td>
      <td>0.022727</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>2816149</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>2883517</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>2911144</td>
      <td>REP. HAL JONES (R)</td>
      <td>```<br>REP HAL JONES (R)<br>```</td>
      <td>0.500000</td>
      <td>0.500000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>2934902</td>
      <td>REP. ROBERT BUNDA (D)</td>
      <td>```<br>REP. ROBERT BUNDA (D)<br>```</td>
      <td>0.380952</td>
      <td>0.380952</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>2952519</td>
      <td>REP. EZRA KANOHO (D)</td>
      <td>```<br>REP EZRA KANOHO (D)<br>```</td>
      <td>0.450000</td>
      <td>0.450000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>2973507</td>
      <td>REP. MIKE O'KIEFFE (R)</td>
      <td>```<br>REP. MIKE O'KIEFFE (R)<br>```</td>
      <td>0.363636</td>
      <td>0.363636</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>2984518</td>
      <td>REP. MICHAEL LIU (R)</td>
      <td>```<br>REP. MICHAEL LIU (R)<br>```</td>
      <td>0.400000</td>
      <td>0.400000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>3018252</td>
      <td>REP. HENRY PETERS (D)</td>
      <td>```<br>REP. HENRY PETERS (D)<br>```</td>
      <td>0.380952</td>
      <td>0.380952</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>3035769</td>
      <td>REP. WHITNEY ANDERSON (R)</td>
      <td>```<br>REP WHITNEY ANDERSON (R)<br>```</td>
      <td>0.360000</td>
      <td>0.360000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>3059526</td>
      <td>REP. MICHAEL LIU (R)</td>
      <td>```<br>REP MICHAEL LIU (R)<br>```</td>
      <td>0.450000</td>
      <td>0.450000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>3091758</td>
      <td>REP. WHITNEY ANDERSON (R)</td>
      <td>```<br>REP WHITNEY ANDERSON (R)<br>```</td>
      <td>0.360000</td>
      <td>0.360000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>3125125</td>
      <td>REP. JIM SHON (D)</td>
      <td>```<br>REP JIM SHON (D)<br>```</td>
      <td>0.529412</td>
      <td>0.529412</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>3137638</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>3203403</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>3261261</td>
      <td>REP. MIKE CROZIER (D)</td>
      <td>```<br>REP MIKE CROZIER (D)<br>```</td>
      <td>0.428571</td>
      <td>0.428571</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>3281648</td>
      <td>REP. WHITNEY ANDERSON (R)</td>
      <td>```<br>REP WHITNEY ANDERSON (R)<br>```</td>
      <td>0.360000</td>
      <td>0.360000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>3328629</td>
      <td>SEN. MARY-JANE McMURDO (D)</td>
      <td>SEN. MARY-JANE MCMURDO (D)</td>
      <td>0.038462</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>3359393</td>
      <td>SEN. STEVE COBB (D)</td>
      <td>SEN. STEVE COBB (D)</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>3391024</td>
      <td>SEN. BERTRAND KOBAYASHI (D)</td>
      <td>SEN. BERTRAND KOBAYASHI (D)</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>3411278</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>3459259</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>3466633</td>
      <td>SEN. MALAMA SOLOMON (D)</td>
      <td>SEN. MALAMA SOLOMON (D)</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>3488021</td>
      <td>REP. ANDREW LEVIN (D)<br><br>Chair, House Committee on<br><br>Hawaiian Affairs</td>
      <td>```<br>REP. ANDREW LEVIN (D)<br>Chair, House Committee on Hawaiian Affairs<br>```</td>
      <td>0.166667</td>
      <td>0.166667</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>3526894</td>
      <td>SEN. CLAYTON HEE (D)</td>
      <td>SEN. CLAYTON HEE (D)</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>3569403</td>
      <td>SEN. MALAMA SOLOMON (D)</td>
      <td>SEN. MALAMA SOLOMON (D)</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>3598031</td>
      <td>REP. ANDREW LEVIN (D)<br><br>Chair, House Committee on<br><br>Hawaiian Affairs</td>
      <td>REP. ANDREW LEVIN (D)<br>Chair, House Committee on Hawaiian Affairs</td>
      <td>0.045455</td>
      <td>0.045455</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>3619019</td>
      <td>SEN. CLAYTON HEE (D)</td>
      <td>SEN. CLAYTON HEE (D)</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-62s4n31w (97 rows)</td>
      <td>3705272</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-65h9w6jg (7 rows)</td>
      <td>301502</td>
      <td>GEORGE TAKANE<br><br>HOUSE CLERK</td>
      <td>GEORGE TAKANE<br>HOUSE CLERK</td>
      <td>0.038462</td>
      <td>0.038462</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-65h9w6jg (7 rows)</td>
      <td>410511</td>
      <td>HERMAN LUM<br><br>CHIEF JUSTICE<br><br>HAWAII SUPREME COURT</td>
      <td>```<br>HERMAN LUM<br>CHIEF JUSTICE<br>HAWAII SUPREME COURT<br>```</td>
      <td>0.212766</td>
      <td>0.212766</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-65h9w6jg (7 rows)</td>
      <td>842643</td>
      <td>HENRY H. PETERS<br><br>SPEAKER OF THE HOUSE</td>
      <td>HENRY H. PETERS<br>SPEAKER OF THE HOUSE</td>
      <td>0.027027</td>
      <td>0.027027</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-65h9w6jg (7 rows)</td>
      <td>1601134</td>
      <td>HENRY H. PETERS<br><br>SPEAKER OF THE HOUSE</td>
      <td>HENRY H. PETERS<br>SPEAKER OF THE HOUSE</td>
      <td>0.027027</td>
      <td>0.027027</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-65h9w6jg (7 rows)</td>
      <td>2169403</td>
      <td>MARSHALL IGE<br><br>VICE-SPEAKER<br><br>HOUSE</td>
      <td>MARSHALL IGE VICE-SPEAKER HOUSE</td>
      <td>0.121212</td>
      <td>0.121212</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-65h9w6jg (7 rows)</td>
      <td>2219653</td>
      <td>BARBARA MARUMOTO<br><br>MINORITY LEADER</td>
      <td>```<br>BARBARA MARUMOTO MINORITY LEADER<br>```</td>
      <td>0.303030</td>
      <td>0.303030</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-65h9w6jg (7 rows)</td>
      <td>2422389</td>
      <td>BARBARA MARUMOTO<br><br>MINORITY LEADER</td>
      <td>```<br>BARBARA MARUMOOTO MINORITY LEADER<br>```</td>
      <td>0.333333</td>
      <td>0.333333</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-65v6x41w (18 rows)</td>
      <td>250150</td>
      <td>CHARLES TOGUCHI<br><br>Superintendent<br><br>Dept. of Education</td>
      <td>```<br>CHARLES TOGUCHI<br>SUPERINTENDENT<br>DEPT. OF EDUCATION<br>```</td>
      <td>0.705882</td>
      <td>0.196078</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-65v6x41w (18 rows)</td>
      <td>1138639</td>
      <td>LYNNE WATERS<br><br>KHET</td>
      <td>LYNNE WATERS KHÉT</td>
      <td>0.166667</td>
      <td>0.166667</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-65v6x41w (18 rows)</td>
      <td>1179646</td>
      <td>Rep. DANIEL KIHANO</td>
      <td>Rep. Daniel Kihano</td>
      <td>0.555556</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-65v6x41w (18 rows)</td>
      <td>2066266</td>
      <td>LYNNE WATERS<br><br>KHET</td>
      <td>LYNNE WATERS KHÉT</td>
      <td>0.166667</td>
      <td>0.166667</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-65v6x41w (18 rows)</td>
      <td>2292526</td>
      <td>LYNNE WATERS<br><br>KHET</td>
      <td>LYNNE WATERS KHET</td>
      <td>0.111111</td>
      <td>0.111111</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-65v6x41w (18 rows)</td>
      <td>2331031</td>
      <td>Sen. Mary Jane Mcmurdo</td>
      <td>Sen. Mary Jane McMurdo</td>
      <td>0.045455</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-65v6x41w (18 rows)</td>
      <td>2468902</td>
      <td>LYNNE WATERS<br><br>KHET</td>
      <td>LYNNE WATERS<br>KHET</td>
      <td>0.055556</td>
      <td>0.055556</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-65v6x41w (18 rows)</td>
      <td>2484885</td>
      <td>Rep. Hal Jones (R)</td>
      <td>Rep. Hal Jones (R)</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-65v6x41w (18 rows)</td>
      <td>2513780</td>
      <td>Rep. Mike Crozier (D)</td>
      <td>Rep. Mike Crozier (D)</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-65v6x41w (18 rows)</td>
      <td>2553754</td>
      <td>Rep. Whitney Anderson (R)</td>
      <td>Rep. Whitney Anderson (R)</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-65v6x41w (18 rows)</td>
      <td>2590023</td>
      <td>Rep. Emilio Alcon (D)</td>
      <td>Rep. Emilio Alcon (D)</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-65v6x41w (18 rows)</td>
      <td>2620888</td>
      <td>Rep. Mike O'Kieffe (R)</td>
      <td>"FLUORIDATION"<br>Rep. Mike O'Kieffe (R)</td>
      <td>0.681818</td>
      <td>0.681818</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-65v6x41w (18 rows)</td>
      <td>2646647</td>
      <td>Sen. Donna Ikeda (R)</td>
      <td>Sen. Donna Ikeeda (R)</td>
      <td>0.050000</td>
      <td>0.050000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-65v6x41w (18 rows)</td>
      <td>2664131</td>
      <td>Sen. Bert Kobayashi (D)</td>
      <td>```<br>Sen, Bert Kobayashi (D)<br>```</td>
      <td>0.391304</td>
      <td>0.391304</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-65v6x41w (18 rows)</td>
      <td>2722155</td>
      <td>Sen. Steve Cobb (D)</td>
      <td>Sen. Steve Cobb (D)</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-65v6x41w (18 rows)</td>
      <td>2738005</td>
      <td>Sen. Clayton Hee (D)</td>
      <td>Sen. Clayton Hee (D)</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-65v6x41w (18 rows)</td>
      <td>2824024</td>
      <td>Sen. Mamoru Yamasaki (D)</td>
      <td>Sen. Mamoru Yamasaki (D)</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-65v6x41w (18 rows)</td>
      <td>3266133</td>
      <td>Rep. MIKE O'KIEFFE (R)</td>
      <td>Rep. Mike O'Kieffe (R)</td>
      <td>0.363636</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-676t1pd0 (24 rows)</td>
      <td>252886</td>
      <td>CHRIS COOK<br><br>Kauai County Economic<br><br>Development Coordinator</td>
      <td>```<br>CHRIS COOK<br>KAUI COUNTY ECONOMIC<br>DEVELOPMENT COORDINATOR<br>```</td>
      <td>0.793103</td>
      <td>0.189655</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-676t1pd0 (24 rows)</td>
      <td>267134</td>
      <td>KELLY DEAN<br><br>Hawaii Public Television</td>
      <td>KELLY DEAN<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.555556</td>
      <td>0.027778</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-676t1pd0 (24 rows)</td>
      <td>292392</td>
      <td>REP. DAVID IGE (D)<br><br>House Economic<br><br>Development Chair</td>
      <td>REP. DAVID IGE (D)<br>HOUSE ECONOMIC DEVELOPMENT CHAIR</td>
      <td>0.528302</td>
      <td>0.056604</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-676t1pd0 (24 rows)</td>
      <td>401001</td>
      <td>JIM MANKE<br><br>State Information Service Dir.</td>
      <td>```<br>JIM MANKE<br>STATE INFORMATION SERVICE DIR.<br>```</td>
      <td>0.756098</td>
      <td>0.219512</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-676t1pd0 (24 rows)</td>
      <td>481281</td>
      <td>REP. CAROL FUKUNAGA (D)<br><br>House Legislative<br><br>Management Chair</td>
      <td>REP., CAROL FUKUNAGA (D)<br>HOUSE LEGISLATIVE MANAGEMENT CHAIR</td>
      <td>0.516667</td>
      <td>0.066667</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-676t1pd0 (24 rows)</td>
      <td>556256</td>
      <td>DESMOND BYRNE<br><br>Citizen Advocate</td>
      <td>DESMOND BYRNE<br>CITIZEN ADVOCATE</td>
      <td>0.451613</td>
      <td>0.032258</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-676t1pd0 (24 rows)</td>
      <td>664765</td>
      <td>REP. CAROL FUKUNAGA (D)<br><br>House Legislative<br><br>Management Chair</td>
      <td>REP. CAROL FUKUNAGA (D)<br>HOUSE LEGISLATIVE MANAGEMENT CHAIR</td>
      <td>0.500000</td>
      <td>0.050000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-676t1pd0 (24 rows)</td>
      <td>926760</td>
      <td>JESSE OLANOLAN<br><br>Kapaa High School Student</td>
      <td>```<br>JESSE OLANOLAN<br>KAPA'A HIGH SCHOOL STUDENT<br>```</td>
      <td>0.682927</td>
      <td>0.243902</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-676t1pd0 (24 rows)</td>
      <td>979012</td>
      <td>CLARENCE KAONA<br><br>Bus Driver</td>
      <td>CLARENGE KAONA<br>BUS DRIVER</td>
      <td>0.346154</td>
      <td>0.076923</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-676t1pd0 (24 rows)</td>
      <td>1009877</td>
      <td>RUSS THOMAS<br><br>Kapaa High School Teacher</td>
      <td>RUSS THOMAS<br>KAPAA HIGH SCHOOL TEACHER</td>
      <td>0.500000</td>
      <td>0.026316</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-676t1pd0 (24 rows)</td>
      <td>1032766</td>
      <td>EUGENE IMAI<br><br>Department of Education</td>
      <td>EUGENE IMAI<br>DEPARTMENT OF EDUCATION</td>
      <td>0.555556</td>
      <td>0.027778</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-676t1pd0 (24 rows)</td>
      <td>1080781</td>
      <td>CHRIS BRYAN<br><br>Wainiha Parent</td>
      <td>CHRIS BRYAN<br>WAINIHA PARENT</td>
      <td>0.444444</td>
      <td>0.037037</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-676t1pd0 (24 rows)</td>
      <td>1100501</td>
      <td>KELLY DEAN<br><br>Hawaii Public Television</td>
      <td>KELLY DEAN<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.555556</td>
      <td>0.027778</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-676t1pd0 (24 rows)</td>
      <td>1112513</td>
      <td>KAROL HARAGUCHI<br><br>Hanalei Parent</td>
      <td>KAROL HARAGUCHI<br>HANALEI PARENT</td>
      <td>0.387097</td>
      <td>0.032258</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-676t1pd0 (24 rows)</td>
      <td>1124258</td>
      <td>WAYNE WATANABE<br><br>Kapaa High School Principal</td>
      <td>WAYNE WATANABE<br>KAPA'A HIGH SCHOOL PRINCIPAL</td>
      <td>0.511628</td>
      <td>0.046512</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-676t1pd0 (24 rows)</td>
      <td>1205506</td>
      <td>REP. ROD TAM (D)<br><br>House Education Chair</td>
      <td>REP., ROD TAM (D)<br>HOUSE EDUCATION CHAIR</td>
      <td>0.461538</td>
      <td>0.051282</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-676t1pd0 (24 rows)</td>
      <td>1221255</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Edition</td>
      <td>LYNETTE LO TOM HAWAII EDITION</td>
      <td>0.433333</td>
      <td>0.066667</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-676t1pd0 (24 rows)</td>
      <td>1246513</td>
      <td>FRANKLIN ODO, PhD<br><br>Japanese American<br><br>Citizen's League</td>
      <td>FRANKLIN ODO, PHD<br>JAPANESE AMERICAN<br>CITIZEN'S LEAGUE</td>
      <td>0.537037</td>
      <td>0.037037</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-676t1pd0 (24 rows)</td>
      <td>1312012</td>
      <td>JERRY BURRIS<br><br>Honolulu Advertiser</td>
      <td>JERRY BURRIS<br>HONOLULU ADVERTISER</td>
      <td>0.515152</td>
      <td>0.030303</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-676t1pd0 (24 rows)</td>
      <td>1365132</td>
      <td>RICHARD BORRECA<br><br>Honolulu Star-Bulletin</td>
      <td>RICHARD BORREGA<br>HONOLU STAR-BULLETIN</td>
      <td>0.487179</td>
      <td>0.102564</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-676t1pd0 (24 rows)</td>
      <td>1406139</td>
      <td>JERRY BURRIS<br><br>Honolulu Advertiser</td>
      <td>JERRY BURRIS<br>HONOLULU ADVERTISER</td>
      <td>0.515152</td>
      <td>0.030303</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-676t1pd0 (24 rows)</td>
      <td>1425125</td>
      <td>RICHARD BORRECA<br><br>Honolulu Star-Bulletin</td>
      <td>RICHARD BORREGA<br>HONOLU STAR-BULLETIN</td>
      <td>0.487179</td>
      <td>0.102564</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-676t1pd0 (24 rows)</td>
      <td>1546013</td>
      <td>RICHARD BORRECA<br><br>Honolulu Star-Bulletin</td>
      <td>RICHARD BORREGA<br>HONOLU STAR-BULLETIN</td>
      <td>0.487179</td>
      <td>0.102564</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-676t1pd0 (24 rows)</td>
      <td>1691158</td>
      <td>JERRY BURRIS<br><br>Honolulu Advertiser</td>
      <td>JERRY BURRIS<br>HONOLULU ADVERTISER</td>
      <td>0.515152</td>
      <td>0.030303</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-687h4bv1 (34 rows)</td>
      <td>68268</td>
      <td>LESLIE WILCOX<br><br>ELECTION LIVE</td>
      <td>LESLIE WILCOX<br>ELECTION LIVE</td>
      <td>0.035714</td>
      <td>0.035714</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-687h4bv1 (34 rows)</td>
      <td>122256</td>
      <td>FRED HEMMINGS<br><br>Republican</td>
      <td>FRED HEMINGS REPUBLICAN</td>
      <td>0.480000</td>
      <td>0.120000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-687h4bv1 (34 rows)</td>
      <td>185752</td>
      <td>PATSY T. MINK<br><br>Democrat</td>
      <td>PATSY T. MINK DEMOCRAT</td>
      <td>0.391304</td>
      <td>0.086957</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-687h4bv1 (34 rows)</td>
      <td>289022</td>
      <td>FRED HEMMINGS<br><br>Republican</td>
      <td>FRED HEMINGS<br>REPUBLICAN</td>
      <td>0.440000</td>
      <td>0.080000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-687h4bv1 (34 rows)</td>
      <td>423757</td>
      <td>PATSY T. MINK<br><br>Democrat</td>
      <td>PATSY T. MINK DEMOCRAT</td>
      <td>0.391304</td>
      <td>0.086957</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-687h4bv1 (34 rows)</td>
      <td>580514</td>
      <td>MARIA HUSTACE (R)<br><br>Senatorial Candidate</td>
      <td>MARIA HUSTACE (R)<br>SENATORIAL CANDIDATE</td>
      <td>0.461538</td>
      <td>0.025641</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-687h4bv1 (34 rows)</td>
      <td>585018</td>
      <td>KEN SCHOOLLAND (L)<br><br>Senatorial Candidate</td>
      <td>KEN SCHOOLAND (L)<br>SENATORIAL CANDIDATE</td>
      <td>0.475000</td>
      <td>0.050000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-687h4bv1 (34 rows)</td>
      <td>629396</td>
      <td>SPARK MATSUNAGA (D)<br><br>U.S. Senator</td>
      <td>SPARK MATSUNAGA (D)<br>U.S. SENATOR</td>
      <td>0.212121</td>
      <td>0.030303</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-687h4bv1 (34 rows)</td>
      <td>660761</td>
      <td>MARIA HUSTACE (R)<br><br>Senatorial Candidate</td>
      <td>MARIA HUSTACE (R)<br>SENATORIAL CANDIDATE</td>
      <td>0.461538</td>
      <td>0.025641</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-687h4bv1 (34 rows)</td>
      <td>679379</td>
      <td>KEN SCHOOLLAND (L)<br><br>Senatorial Candidate</td>
      <td>KEN SCHOOLAND (L)<br>SENATORIAL CANDIDATE</td>
      <td>0.475000</td>
      <td>0.050000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-687h4bv1 (34 rows)</td>
      <td>701502</td>
      <td>SPARK MATSUNAGA (D)<br><br>U.S. Senator</td>
      <td>SPARK MATSUNAGA (D)<br>U.S. SENATOR</td>
      <td>0.212121</td>
      <td>0.030303</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-687h4bv1 (34 rows)</td>
      <td>748282</td>
      <td>LLOYD JEFFREY MALLAN (L)<br><br>2nd Congressional Candidate</td>
      <td>LLOYD JEFFERY MALLAN (L)<br>2ND CONGRESSIONAL CANDIDATE</td>
      <td>0.471698</td>
      <td>0.056604</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-687h4bv1 (34 rows)</td>
      <td>801134</td>
      <td>BERNARD AKANA (R)<br><br>Mayoral Candidate<br><br>Hawaii County</td>
      <td>```<br>BERNARD AKANA (R)<br>MAYOR CANDIDATE<br>HAWAII COUNTY<br>```</td>
      <td>0.666667</td>
      <td>0.235294</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-687h4bv1 (34 rows)</td>
      <td>822256</td>
      <td>DANTE CARPENTER (D)<br><br>Mayor, Hawaii County</td>
      <td>DANTE CARPENTER (D)<br>MAYOR, HAWAII COUNTY</td>
      <td>0.365854</td>
      <td>0.024390</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-687h4bv1 (34 rows)</td>
      <td>978512</td>
      <td>DOLLY CHING<br><br>Bank of Hawaii</td>
      <td>DOLLY CHING<br>BANK OF HAWAII</td>
      <td>0.407407</td>
      <td>0.037037</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-687h4bv1 (34 rows)</td>
      <td>1014281</td>
      <td>ALLAN KITAGAWA<br><br>Territorial Savings Chairman</td>
      <td>ALLAN KITAGAWA<br>TERRITORIAL SAVINGS CHAIRMAN</td>
      <td>0.545455</td>
      <td>0.022727</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-687h4bv1 (34 rows)</td>
      <td>1030764</td>
      <td>DAN TUTTLE<br><br>Political Analyst</td>
      <td>DAN TUTTLE<br>POLITICAL ANALYST</td>
      <td>0.517241</td>
      <td>0.034483</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-687h4bv1 (34 rows)</td>
      <td>1052519</td>
      <td>NINA BERGLUND<br><br>Election Live</td>
      <td>```<br>NINA BERGLUND<br>ELECTION LIVE<br>```</td>
      <td>0.678571</td>
      <td>0.321429</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-687h4bv1 (34 rows)</td>
      <td>1066900</td>
      <td>BETTE TATUM<br><br>National Federation of <br><br>Independent Business</td>
      <td>BETTE TATUM<br>NATIONAL FEDERATION OF INDEPENDENT BUSINESS</td>
      <td>0.655172</td>
      <td>0.051724</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-687h4bv1 (34 rows)</td>
      <td>1106006</td>
      <td>SAM SLOM<br><br>Paychecks Hawaii</td>
      <td>SAM SLOM<br>PAYCHECKS HAWAII</td>
      <td>0.538462</td>
      <td>0.038462</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-687h4bv1 (34 rows)</td>
      <td>1141008</td>
      <td>NINA BERGLUND<br><br>ELECTION LIVE</td>
      <td>```<br>NINA BERGLUND<br>ELECTION LIVE<br>```</td>
      <td>0.321429</td>
      <td>0.321429</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-687h4bv1 (34 rows)</td>
      <td>1246280</td>
      <td>NINA BERGLUND<br><br>ELECTION LIVE</td>
      <td>```<br>NINA BERGLUND<br>ELECTION LIVE<br>```</td>
      <td>0.321429</td>
      <td>0.321429</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-687h4bv1 (34 rows)</td>
      <td>1352753</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-687h4bv1 (34 rows)</td>
      <td>1361395</td>
      <td>MARY BITTERMAN (D)<br><br>1st Congressional Candidate</td>
      <td>MARY BITTERMAN (D)<br>1ST CONGRESSIONAL CANDIDATE</td>
      <td>0.489362</td>
      <td>0.021277</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-687h4bv1 (34 rows)</td>
      <td>1398265</td>
      <td>PAT SAIKI (R)<br><br>U.S. Representative</td>
      <td>PAT SAKI (R)<br>U.S. REPRESENTATIVE</td>
      <td>0.441176</td>
      <td>0.058824</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-687h4bv1 (34 rows)</td>
      <td>1418752</td>
      <td>MARY BITTERMAN (D)<br><br>1st Congressional Candidate</td>
      <td>MARY BITTERMAN (D)<br>1ST CONGRESSIONAL CANDIDATE</td>
      <td>0.489362</td>
      <td>0.021277</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-687h4bv1 (34 rows)</td>
      <td>1442509</td>
      <td>BLASE HARRIS (L)<br><br>1st Congressional Candidate</td>
      <td>```<br>BLASE HARRIS (L) - 1st Congressional Candidate<br>```</td>
      <td>0.244444</td>
      <td>0.244444</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-687h4bv1 (34 rows)</td>
      <td>1501268</td>
      <td>BLASE HARRIS (L)<br><br>1st Congressional Candidate</td>
      <td>```<br>BLASE HARRIS (L) - 1st Congressional Candidate<br>```</td>
      <td>0.244444</td>
      <td>0.244444</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-687h4bv1 (34 rows)</td>
      <td>1549783</td>
      <td>JERRY BURRIS<br><br>Politics Editor<br><br>Honolulu Advertiser</td>
      <td>JERRY BURRIS<br>POLITICS EDITOR<br>HONOLULU ADVERTISER</td>
      <td>0.600000</td>
      <td>0.040000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-687h4bv1 (34 rows)</td>
      <td>1635636</td>
      <td>RICHARD BORRECA<br><br>Government Bureau Chief<br><br>Honolulu Star-Bulletin</td>
      <td>RICHARD BORREGA<br>GOVERNMENT BUREAU CHIEF<br>HONOLU STAR-BULLETIN</td>
      <td>0.593750</td>
      <td>0.078125</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-687h4bv1 (34 rows)</td>
      <td>1721522</td>
      <td>JERRY BURRIS<br><br>Politics Editor<br><br>Honolulu Advertiser</td>
      <td>JERRY BURRIS<br>POLITICS EDITOR<br>HONOLULU ADVERTISER</td>
      <td>0.600000</td>
      <td>0.040000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-687h4bv1 (34 rows)</td>
      <td>1809276</td>
      <td>RICHARD BORRECA<br><br>Government Bureau Chief<br><br>Honolulu Star-Bulletin</td>
      <td>RICHARD BORRECA<br>GOVERNMENT BUREAU CHIEF<br>HONOLULU STAR-BULLETIN</td>
      <td>0.578125</td>
      <td>0.031250</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-687h4bv1 (34 rows)</td>
      <td>1845779</td>
      <td>JERRY BURRIS<br><br>Politics Editor<br><br>Honolulu Advertiser</td>
      <td>JERRY BURRIS<br>POLITICS EDITOR<br>HONOLULU ADVERTISER</td>
      <td>0.600000</td>
      <td>0.040000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-687h4bv1 (34 rows)</td>
      <td>1864264</td>
      <td>LESLIE WILCOX<br><br>ELECTION LIVE</td>
      <td>LESLIE WILCOX<br>ELECTION LIVE</td>
      <td>0.035714</td>
      <td>0.035714</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-687h4bwr (12 rows)</td>
      <td>2313780</td>
      <td>LYNNE WATERS</td>
      <td>LYNNE WATERS</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-687h4bwr (12 rows)</td>
      <td>2337905</td>
      <td>JOHN HENRY FELIX<br><br>Gubernatorial Candidate (R)</td>
      <td>JOHN HENRY FELIX<br>GUBERNATORIAL CANDIDATE (R)</td>
      <td>0.466667</td>
      <td>0.022222</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-687h4bwr (12 rows)</td>
      <td>2367267</td>
      <td>HANNIBAL TAVARES<br><br>Mayor of Maui</td>
      <td>HANNIBAL TAVARES<br>MAYOR OF MAUI</td>
      <td>0.322581</td>
      <td>0.032258</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-687h4bwr (12 rows)</td>
      <td>2468001</td>
      <td>JOHN HENRY FELIX<br><br>Gubernatorial Candidate (R)</td>
      <td>JOHN HENRY FELIX<br>GUBERNATORIAL CANDIDATE(R)</td>
      <td>0.488889</td>
      <td>0.044444</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-687h4bwr (12 rows)</td>
      <td>2601001</td>
      <td>SEN. MALAMA SOLOMON<br><br>Sen. Agriculture Chair</td>
      <td>SEN. MALAMA SOLOMON<br>SEN. AGRICULTURE CHAIR</td>
      <td>0.395349</td>
      <td>0.023256</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-687h4bwr (12 rows)</td>
      <td>2690657</td>
      <td>SENATOR LEHUA<br><br>FERNANDES-SALLING</td>
      <td>SENATOR LEHUA FERNANDES-SALLING</td>
      <td>0.062500</td>
      <td>0.062500</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-687h4bwr (12 rows)</td>
      <td>3396263</td>
      <td>REP. FRED HEMMINGS, JR.</td>
      <td>REP. FRED HEMINGS, JR.</td>
      <td>0.043478</td>
      <td>0.043478</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-687h4bwr (12 rows)</td>
      <td>3454888</td>
      <td>REP. TERRANCE TOM<br><br>House Judiciary Chair</td>
      <td>REP. TERRANCE TOM<br>HOUSE JUDICIARY CHAIR</td>
      <td>0.425000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-687h4bwr (12 rows)</td>
      <td>3485519</td>
      <td>REP. FRED HEMMINGS, JR.</td>
      <td>REP. FRED HEMMINGS, JR.</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-687h4bwr (12 rows)</td>
      <td>3584518</td>
      <td>REP. FRED HEMMINGS, JR.</td>
      <td>REP. FRED HEMMINGS, JR.</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-687h4bwr (12 rows)</td>
      <td>3672773</td>
      <td>LYNNE WATERS</td>
      <td>LYNNE WATERS</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-687h4bwr (12 rows)</td>
      <td>3714781</td>
      <td>PETER CARLISLE<br><br>Deputy Prosecutor</td>
      <td>```<br>PETER CARLISLE<br>Deputy Prosecutor<br>```</td>
      <td>0.272727</td>
      <td>0.272727</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-69z08szb (5 rows)</td>
      <td>815649</td>
      <td>Valerie Love, Director<br><br>Gain Awareness Through Education<br><br>Atlanta</td>
      <td>Valerie Love, Director<br>Gain Awareness Through Education<br>Atlanta</td>
      <td>0.030769</td>
      <td>0.030769</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-69z08szb (5 rows)</td>
      <td>1465399</td>
      <td>Leonard Lieber, L. C. S. W<br><br>Parents Anonymous</td>
      <td>LEONARD LIEBER, L.C.S. W<br>PARENTS ANONYMOUS</td>
      <td>0.622222</td>
      <td>0.066667</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-69z08szb (5 rows)</td>
      <td>1549783</td>
      <td>Larry Brown<br><br>American Humane Assoc.</td>
      <td>LARRY BROWN<br>AMERICAN HUMANE ASSOC.</td>
      <td>0.714286</td>
      <td>0.028571</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-69z08szb (5 rows)</td>
      <td>1575142</td>
      <td>Linda A. Santos<br><br>Catholic Social<br><br>Service, Honolulu, Hi.</td>
      <td>LINDA A. SANTOS<br>CATHOLIC SOCIAL SERVICE<br>HONOLULU, HI.</td>
      <td>0.714286</td>
      <td>0.089286</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-69z08szb (5 rows)</td>
      <td>1607140</td>
      <td>Jolly K.<br><br>Co-Founder<br><br>Parents Anonymous</td>
      <td>JOLLY K.<br>Co-Founder<br>PARENTS ANONYMOUS</td>
      <td>0.512821</td>
      <td>0.051282</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-69z08t1g (9 rows)</td>
      <td>695896</td>
      <td>Richard Onishi (D)<br><br>House of Representatives, District 2</td>
      <td>Richard Onishi (D)<br>House of Representatives, District 2</td>
      <td>0.017857</td>
      <td>0.017857</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-69z08t1g (9 rows)</td>
      <td>813780</td>
      <td>Governor John Waihee</td>
      <td>Governor John Waihee</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-69z08t1g (9 rows)</td>
      <td>830631</td>
      <td>Mayor Frank Fasi</td>
      <td>```<br>MAYOR FRANK FASI<br>```</td>
      <td>1.187500</td>
      <td>0.500000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-69z08t1g (9 rows)</td>
      <td>846647</td>
      <td>Arlene Kim Ellis<br><br>President, League of Women Voters</td>
      <td>Arlene Kim Ellis<br>President, League of Women Voters</td>
      <td>0.019608</td>
      <td>0.019608</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-69z08t1g (9 rows)</td>
      <td>921255</td>
      <td>Dr. James Mak<br><br>Economics Chair, UH-Manoa</td>
      <td>```<br>Dr. James Mak<br>Economics Chair, UH-Manoa<br>```</td>
      <td>0.225000</td>
      <td>0.225000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-69z08t1g (9 rows)</td>
      <td>1002135</td>
      <td>Russell Kokubun (D)</td>
      <td>RUSSELL KOKUBUN (D)</td>
      <td>0.631579</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-69z08t1g (9 rows)</td>
      <td>1040407</td>
      <td>Stephen Yamashiro (D)</td>
      <td>Stephen Yamashiro (D)</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-69z08t1g (9 rows)</td>
      <td>1167267</td>
      <td>Wendell Kaehuaea (R)</td>
      <td>```<br>WENDELL KAEHAUAEEA (R)<br>```</td>
      <td>1.150000</td>
      <td>0.500000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-69z08t1g (9 rows)</td>
      <td>1194394</td>
      <td>Lorraine Inouye (D)</td>
      <td>Lorraine Inouye (D)</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-720cg5db (15 rows)</td>
      <td>867000</td>
      <td>Sen. Malama Solomon</td>
      <td>Sen. Malama Solomon</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-720cg5db (15 rows)</td>
      <td>927895</td>
      <td>Reverend Chris Eng<br><br>United Church of Christ</td>
      <td>Reverend Chris Eng<br>United Church of Christ</td>
      <td>0.023256</td>
      <td>0.023256</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-720cg5db (15 rows)</td>
      <td>1013780</td>
      <td>Reverend Chris Eng<br><br>United Church of Christ</td>
      <td>Reverend Chris Eng<br>United Church of Christ</td>
      <td>0.023256</td>
      <td>0.023256</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-720cg5db (15 rows)</td>
      <td>1137271</td>
      <td>Paul Kawaguchi<br><br>Senate Chief Clerk</td>
      <td>```<br>PAUL KAWAGUCHI<br>SENATE CHIEF CLERK<br>```</td>
      <td>0.970588</td>
      <td>0.264706</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-720cg5db (15 rows)</td>
      <td>1448515</td>
      <td>Paul Kawaguchi<br><br>Senate Chief Clerk</td>
      <td>Paul Kawaguchi<br>Senate Chief Clerk</td>
      <td>0.029412</td>
      <td>0.029412</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-720cg5db (15 rows)</td>
      <td>1638005</td>
      <td>Ronald T. Y. Moon<br><br>Chief Justice</td>
      <td>RONALD TY. MOON<br>CHIEF JUSTICE</td>
      <td>0.656250</td>
      <td>0.093750</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-720cg5db (15 rows)</td>
      <td>1767134</td>
      <td>Sen. Malama Solomon</td>
      <td>Sen. Malama Solomon</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-720cg5db (15 rows)</td>
      <td>1897898</td>
      <td>Norman Mizuguchi (D)<br><br>Senate President</td>
      <td>NORMAN MIZUGUCHI (D)<br>SENATE PRESIDENT</td>
      <td>0.710526</td>
      <td>0.026316</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-720cg5db (15 rows)</td>
      <td>1985652</td>
      <td>Norman Mizuguchi (D)<br><br>Senate President</td>
      <td>NORMAN MIZUGUCHI (D)<br>SENATE PRESIDENT</td>
      <td>0.710526</td>
      <td>0.026316</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-720cg5db (15 rows)</td>
      <td>2435636</td>
      <td>Norman Mizuguchi (D)<br><br>Senate President</td>
      <td>NORMAN MIZUGUCHI (D)<br>SENATE PRESIDENT</td>
      <td>0.710526</td>
      <td>0.026316</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-720cg5db (15 rows)</td>
      <td>2775008</td>
      <td>Norman Mizuguchi (D)<br><br>Senate President</td>
      <td>Norman Mizuguchi (D)<br>Senate President</td>
      <td>0.026316</td>
      <td>0.026316</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-720cg5db (15 rows)</td>
      <td>2967768</td>
      <td>Whitney Anderson (R)<br><br>Senate Minority Leader</td>
      <td>Whitney Anderson (R) Senate Minority Leader</td>
      <td>0.045455</td>
      <td>0.045455</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-720cg5db (15 rows)</td>
      <td>3313380</td>
      <td>Whitney Anderson (R)<br><br>Senate Minority Leader</td>
      <td>Whitney Anderson (R) Senate Minority Leader</td>
      <td>0.045455</td>
      <td>0.045455</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-720cg5db (15 rows)</td>
      <td>3673507</td>
      <td>DAN BOYLAN<br><br>Hawaii Public Television</td>
      <td>DAN BOYLAN<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.555556</td>
      <td>0.027778</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-720cg5db (15 rows)</td>
      <td>3780514</td>
      <td>Ronald T. Y. Moon<br><br>Chief Justice</td>
      <td>RONALD TY. MOON<br>CHIEF JUSTICE</td>
      <td>0.656250</td>
      <td>0.093750</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-72p5hz3b (17 rows)</td>
      <td>223023</td>
      <td>FRANK FASI (R)<br><br>Honolulu Mayor</td>
      <td>FRANK FASI (R)<br>HONOLULU MAYOR</td>
      <td>0.400000</td>
      <td>0.033333</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-72p5hz3b (17 rows)</td>
      <td>260894</td>
      <td>TOMMY TRASK<br><br>I-L-W-U Regional Director</td>
      <td>```<br>TOMMY TRASK<br>II-W-U REGIONAL DIRECTOR<br>```</td>
      <td>0.657895</td>
      <td>0.289474</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-72p5hz3b (17 rows)</td>
      <td>319152</td>
      <td>CHRIS HART<br><br>Maui Planning Director</td>
      <td>CHRIS HART<br>MAUI PLANNING DIRECTOR</td>
      <td>0.529412</td>
      <td>0.029412</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-72p5hz3b (17 rows)</td>
      <td>364765</td>
      <td>HANNIBAL TAVARES (R)<br><br>Maui Mayor</td>
      <td>```<br>HANNIBAL TAVARES (R)<br>MAUI MAYOR<br>```</td>
      <td>0.500000</td>
      <td>0.281250</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-72p5hz3b (17 rows)</td>
      <td>417150</td>
      <td>CHRIS HART<br><br>Maui Planning Director</td>
      <td>CHRIS HART<br>MAUI PLANNING DIRECTOR</td>
      <td>0.529412</td>
      <td>0.029412</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-72p5hz3b (17 rows)</td>
      <td>452019</td>
      <td>COLIN CAMERON<br><br>President<br><br>Maui Land and Pineapple Co.</td>
      <td>GOLIN CAMERON<br>PRESIDENT<br>MAUL LAND AND PINEAPPLE CO.</td>
      <td>0.547170</td>
      <td>0.075472</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-72p5hz3b (17 rows)</td>
      <td>554521</td>
      <td>ARNOLD MORGADO, JR. (D)<br><br>Chair, Honolulu City Council</td>
      <td>ARNOLD MORGADO, JR. (D)<br>Chair, Honolulu City Council</td>
      <td>0.018868</td>
      <td>0.018868</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-72p5hz3b (17 rows)</td>
      <td>631265</td>
      <td>ARNOLD MORGADO, JR. (D)<br><br>Chair, Honolulu City Council</td>
      <td>ARNOLD MORGADO, JR. (D)<br>Chair, Honolulu City Council</td>
      <td>0.018868</td>
      <td>0.018868</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-72p5hz3b (17 rows)</td>
      <td>878879</td>
      <td>ARNOLD MORGADO, JR. (D)<br><br>Chair, Honolulu City Council</td>
      <td>ARNOLD MORGADO, JR. (D)<br>Chair, Honolulu City Council</td>
      <td>0.018868</td>
      <td>0.018868</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-72p5hz3b (17 rows)</td>
      <td>1050517</td>
      <td>JOANNE KAPOLOLA<br><br>Welfare Recipient</td>
      <td>JOANNE KAPOLA<br>WELFARE RECIPIENT</td>
      <td>0.500000</td>
      <td>0.088235</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-72p5hz3b (17 rows)</td>
      <td>1125259</td>
      <td>AH QUON McELRATH<br><br>Welfare Advocate</td>
      <td>AH QUON MCELRATH<br>WELFARE ADVOCATE</td>
      <td>0.441176</td>
      <td>0.029412</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-72p5hz3b (17 rows)</td>
      <td>1150250</td>
      <td>MARALYN KURSHALS<br><br>Human Rights Advocate</td>
      <td>MARALYN KURSHALS<br>HUMAN RIGHTS ADVOCATE</td>
      <td>0.435897</td>
      <td>0.025641</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-72p5hz3b (17 rows)</td>
      <td>1183383</td>
      <td>WINONA RUBIN<br><br>State Human Services Director</td>
      <td>WINONA RUBIN<br>STATE HUMAN SERVICES DIRECTOR</td>
      <td>0.534884</td>
      <td>0.023256</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-72p5hz3b (17 rows)</td>
      <td>1288522</td>
      <td>JERRY BURRIS<br><br>Honolulu Advertiser</td>
      <td>JERRY BURRIS<br>HONOLULU ADVERTISER</td>
      <td>0.515152</td>
      <td>0.030303</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-72p5hz3b (17 rows)</td>
      <td>1342276</td>
      <td>RICHARD BORRECA<br><br>Honolulu Star-Bulletin</td>
      <td>RICHARD BORREGA<br>HONOLU STAR-BULLETIN</td>
      <td>0.487179</td>
      <td>0.102564</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-72p5hz3b (17 rows)</td>
      <td>1477277</td>
      <td>JERRY BURRIS<br><br>Honolulu Advertiser</td>
      <td>JERRY BURRIS<br>HONOLULU ADVERTISER</td>
      <td>0.515152</td>
      <td>0.030303</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-72p5hz3b (17 rows)</td>
      <td>1491158</td>
      <td>RICHARD BORRECA<br><br>Honolulu Star-Bulletin</td>
      <td>RICHARD BORREGA<br>HONOLU STAR-BULLETIN</td>
      <td>0.487179</td>
      <td>0.102564</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-73pvmmnz (24 rows)</td>
      <td>145879</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Edition</td>
      <td>LYNETTE LO TOM HAWAII EDITION</td>
      <td>0.433333</td>
      <td>0.066667</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-73pvmmnz (24 rows)</td>
      <td>242009</td>
      <td>JEREMY HARRIS<br><br>Honolulu Managing Director</td>
      <td>JEREMY HARRIS<br>HONOLULU MANAGING DIRECTOR</td>
      <td>0.536585</td>
      <td>0.024390</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-73pvmmnz (24 rows)</td>
      <td>255255</td>
      <td>Rep. PAUL OSHIRO (D)<br><br>Transportation Comm. Chair</td>
      <td>Rep. Paul Oshiro (D)<br>Transportation Comm. Chair</td>
      <td>0.187500</td>
      <td>0.020833</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-73pvmmnz (24 rows)</td>
      <td>310143</td>
      <td>JEREMY HARRIS<br><br>Honolulu Managing Director</td>
      <td>JEREMY HARRIS<br>HONOLU MANAGING DIRECTOR</td>
      <td>0.536585</td>
      <td>0.073171</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-73pvmmnz (24 rows)</td>
      <td>349516</td>
      <td>DAVID KAHANU (D)<br><br>Honolulu City<br><br>Council Member</td>
      <td>DAVID KAHANU (D)<br>HONOLULU CITY COUNCIL MEMBER</td>
      <td>0.510638</td>
      <td>0.063830</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-73pvmmnz (24 rows)</td>
      <td>393260</td>
      <td>DAVID KAHANU (D)<br><br>Honolulu City<br><br>Council Member</td>
      <td>DAVID KAHANU (D)<br>HONOLULU CITY COUNCIL MEMBER</td>
      <td>0.510638</td>
      <td>0.063830</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-73pvmmnz (24 rows)</td>
      <td>407274</td>
      <td>Rep. PAUL OSHIRO (D)<br><br>Transportation Comm. Chair</td>
      <td>Rep. Paul Oshiro (D)<br>Transportation Comm. Chair</td>
      <td>0.187500</td>
      <td>0.020833</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-73pvmmnz (24 rows)</td>
      <td>441642</td>
      <td>Sen. MARY-JANE McMURDO<br><br>(D) Waikiki-Moiliili</td>
      <td>SEN. MARY - JANE MCMURDO<br>(D) WAINKI-MOILII</td>
      <td>0.431818</td>
      <td>0.159091</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-73pvmmnz (24 rows)</td>
      <td>454888</td>
      <td>KELLY DEAN<br><br>Hawaii Public Television</td>
      <td>KELLY DEAN<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.555556</td>
      <td>0.027778</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-73pvmmnz (24 rows)</td>
      <td>608642</td>
      <td>JERRY BURRIS<br><br>Honolulu Advertiser</td>
      <td>JERRY BURRIS<br>HONOLULU ADVERTISER</td>
      <td>0.515152</td>
      <td>0.030303</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-73pvmmnz (24 rows)</td>
      <td>650517</td>
      <td>RICHARD BORRECA<br><br>Honolulu Star-Bulletin</td>
      <td>RICHARD BORREGA<br>HONOLU STAR-BULLETIN</td>
      <td>0.487179</td>
      <td>0.102564</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-73pvmmnz (24 rows)</td>
      <td>696263</td>
      <td>BARBARA MARSHALL<br><br>TV-2 News</td>
      <td>BARBARA MARSHALL<br>TV-2 NEWS</td>
      <td>0.148148</td>
      <td>0.037037</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-73pvmmnz (24 rows)</td>
      <td>730397</td>
      <td>GERALD KATO<br><br>KGMB News</td>
      <td>GERALD KATO<br>KGMB NEWS</td>
      <td>0.181818</td>
      <td>0.045455</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-73pvmmnz (24 rows)</td>
      <td>811278</td>
      <td>RICHARD BORRECA<br><br>Honolulu Star-Bulletin</td>
      <td>RICHARD BORREGA<br>HONOLU STAR-BULLETIN</td>
      <td>0.487179</td>
      <td>0.102564</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-73pvmmnz (24 rows)</td>
      <td>838505</td>
      <td>JERRY BURRIS<br><br>Honolulu Advertiser</td>
      <td>JERRY BURRIS<br>HONOLULU ADVERTISER</td>
      <td>0.515152</td>
      <td>0.030303</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-73pvmmnz (24 rows)</td>
      <td>864765</td>
      <td>GERALD KATO<br><br>KGMB News</td>
      <td>GERALD KATO<br>KGMB NEWS</td>
      <td>0.181818</td>
      <td>0.045455</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-73pvmmnz (24 rows)</td>
      <td>1040774</td>
      <td>BARBARA MARSHALL<br><br>TV-2 News</td>
      <td>```<br>BARBARA MARSHALL<br>TV-2 NEWS<br>```</td>
      <td>0.444444</td>
      <td>0.333333</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-73pvmmnz (24 rows)</td>
      <td>1136270</td>
      <td>RICHARD BORRECA<br><br>Honolulu Star-Bulletin</td>
      <td>RICHARD BORREGA<br>HONOLU STAR-BULLETIN</td>
      <td>0.487179</td>
      <td>0.102564</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-73pvmmnz (24 rows)</td>
      <td>1168001</td>
      <td>JERRY BURRIS<br><br>Honolulu Advertiser</td>
      <td>JERRY BURRIS<br>HONOLULU ADVERTISER</td>
      <td>0.515152</td>
      <td>0.030303</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-73pvmmnz (24 rows)</td>
      <td>1254254</td>
      <td>GERALD KATO<br><br>KGMB News</td>
      <td>GERALD KATO<br>KGMB NEWS</td>
      <td>0.181818</td>
      <td>0.045455</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-73pvmmnz (24 rows)</td>
      <td>1438772</td>
      <td>GERALD KATO<br><br>KGMB News</td>
      <td>GERALD KATO<br>KGMB NEWS</td>
      <td>0.181818</td>
      <td>0.045455</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-73pvmmnz (24 rows)</td>
      <td>1573507</td>
      <td>BARBARA MARSHALL<br><br>TV-2 News</td>
      <td>```<br>BARBARA MARSHALL<br>TV-2 NEWS<br>```</td>
      <td>0.444444</td>
      <td>0.333333</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-73pvmmnz (24 rows)</td>
      <td>1635402</td>
      <td>GERALD KATO<br><br>KGMB News</td>
      <td>GERALD KATO<br>KGMB NEWS</td>
      <td>0.181818</td>
      <td>0.045455</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-73pvmmnz (24 rows)</td>
      <td>1672272</td>
      <td>RICHARD BORRECA<br><br>Honolulu Star-Bulletin</td>
      <td>RICHARD BORREGA<br>HONOLU STAR-BULLETIN</td>
      <td>0.487179</td>
      <td>0.102564</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-752fr61c (29 rows)</td>
      <td>154755</td>
      <td>RICHARD KELLEY<br><br>Outrigger Hotels</td>
      <td>RICHARD KELLEY<br>OUTRIGGER HOTELS</td>
      <td>0.437500</td>
      <td>0.031250</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-752fr61c (29 rows)</td>
      <td>167401</td>
      <td>DUDLEY PRATT<br><br>Hawaiian Electric Industries</td>
      <td>DUDLEY PRATT<br>HAWAIIAN ELECTRIC INDUSTRIES</td>
      <td>0.571429</td>
      <td>0.023810</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-752fr61c (29 rows)</td>
      <td>205772</td>
      <td>JOSEPH MAGALDI<br><br>Honolulu Deputy<br><br>Transportation Director</td>
      <td>JOSEPH MAGALDI<br>HONOLULU DEPUTY<br>TRANSPORTATION DIRECTOR</td>
      <td>0.607143</td>
      <td>0.035714</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-752fr61c (29 rows)</td>
      <td>217518</td>
      <td>GARY GILL (D)<br><br>Honolulu City Council<br><br>Transportation Chairman</td>
      <td>GARY GILL (D)<br>HONOLULU CITY COUNCIL<br>TRANSPORTATION CHAIRMAN</td>
      <td>0.622951</td>
      <td>0.032787</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-752fr61c (29 rows)</td>
      <td>257758</td>
      <td>CLIFF SLATER<br><br>Committee on<br><br>Sensible Transit (C.O.S.T.)</td>
      <td>CLIFF SLATER<br>COMMITTEE ON SENSIBLE TRANSIT<br>(COST)</td>
      <td>0.563636</td>
      <td>0.145455</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-752fr61c (29 rows)</td>
      <td>297531</td>
      <td>AMAR SAPPAL<br><br>Honolulu Rapid Transit <br><br>Administrator</td>
      <td>AMAR SAPPAL<br>HONOLULU RAPID TRANSIT ADMINISTRATOR</td>
      <td>0.627451</td>
      <td>0.058824</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-752fr61c (29 rows)</td>
      <td>305772</td>
      <td>JOSEPH MAGALDI<br><br>Honolulu Deputy<br><br>Transportation Director</td>
      <td>JOSEPH MAGALDI<br>HONOLULU DEPUTY<br>TRANSPORTATION DIRECTOR</td>
      <td>0.607143</td>
      <td>0.035714</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-752fr61c (29 rows)</td>
      <td>322256</td>
      <td>GARY GILL (D)<br><br>Honolulu City Council<br><br>Transportation Chairman</td>
      <td>GARY GILL (D)<br>HONOLULU CITY COUNCIL<br>TRANSPORTATION CHAIRMAN</td>
      <td>0.622951</td>
      <td>0.032787</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-752fr61c (29 rows)</td>
      <td>351151</td>
      <td>CLIFF SLATER<br><br>Committee on<br><br>Sensible Transit (C.O.S.T.)</td>
      <td>CLIFF SLATER<br>COMMITTEE ON SENSIBLE TRANSIT<br>(G.O.S.T.)</td>
      <td>0.509091</td>
      <td>0.090909</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-752fr61c (29 rows)</td>
      <td>457391</td>
      <td>JEREMY HARRIS<br><br>Managing Director<br><br>City & County of Honolulu</td>
      <td>JEREMY HARRIS<br>MANAGING DIRECTOR<br>CITY & COUNTY OF HONOLULU</td>
      <td>0.559322</td>
      <td>0.033898</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-752fr61c (29 rows)</td>
      <td>486386</td>
      <td>ED HIRATA<br><br>State Transportation Director</td>
      <td>ED HIRATA<br>STATE TRANSPORTATION DIRECTOR</td>
      <td>0.625000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-752fr61c (29 rows)</td>
      <td>581014</td>
      <td>JEREMY HARRIS<br><br>Managing Director<br><br>City & County of Honolulu</td>
      <td>JEREMY HARRIS<br>MANAGING DIRECTOR<br>CITY & COUNTY OF HONOLULU</td>
      <td>0.559322</td>
      <td>0.033898</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-752fr61c (29 rows)</td>
      <td>636136</td>
      <td>ED HIRATA<br><br>State Transportation Director</td>
      <td>ED HIRATA<br>STATE TRANSPORTATION DIRECTOR</td>
      <td>0.625000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-752fr61c (29 rows)</td>
      <td>773907</td>
      <td>JEREMY HARRIS<br><br>Managing Director<br><br>City & County of Honolulu</td>
      <td>JEREMY HARRIS<br>MANAGING DIRECTOR<br>CITY & COUNTY OF HONOLULU</td>
      <td>0.559322</td>
      <td>0.033898</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-752fr61c (29 rows)</td>
      <td>805405</td>
      <td>ED HIRATA<br><br>State Transportation Director</td>
      <td>ED HIRATA<br>STATE TRANSPORTATION DIRECTOR</td>
      <td>0.625000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-752fr61c (29 rows)</td>
      <td>1030531</td>
      <td>SEN. RON MENOR (D)<br><br>Senate Judiciary Chairman</td>
      <td>SEN. RON MENOR (D)<br>SENATE JUDICIARY CHAIRMAN</td>
      <td>0.466667</td>
      <td>0.022222</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-752fr61c (29 rows)</td>
      <td>1055756</td>
      <td>KELLY DEAN<br><br>Hawaii Public Television</td>
      <td>KELLY DEAN<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.555556</td>
      <td>0.027778</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-752fr61c (29 rows)</td>
      <td>1065766</td>
      <td>A. L. HO<br><br>Hawaii Rifle Association</td>
      <td>A.L. HO<br>HAWAII RIFLE ASSOCIATION</td>
      <td>0.617647</td>
      <td>0.058824</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-752fr61c (29 rows)</td>
      <td>1093627</td>
      <td>MAJ. JAMES FEMIA<br><br>Honolulu Police Department</td>
      <td>MAJ. JAMES FEMIA<br>HONOLULU POLICE DEPARTMENT</td>
      <td>0.500000</td>
      <td>0.022727</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-752fr61c (29 rows)</td>
      <td>1112779</td>
      <td>MAJ. JAMES FEMIA<br><br>Honolulu Police Department</td>
      <td>MAJ. JAMES FEMIA<br>HONOLU POLICE DEPARTMENT</td>
      <td>0.500000</td>
      <td>0.068182</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-752fr61c (29 rows)</td>
      <td>1131131</td>
      <td>MYLES SHINSATO<br><br>Hunting Supplies of Hawaii</td>
      <td>MYLES SHINSATO<br>HUNTING SUPPLIES OF HAWAII</td>
      <td>0.500000</td>
      <td>0.023810</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-752fr61c (29 rows)</td>
      <td>1186887</td>
      <td>HO`OIPO DECAMBRA<br><br>American Friends Service<br><br>Committee</td>
      <td>HO'OIPO DECAMBRA<br>AMERICAN FRIENDS SERVICE COMMITTEE</td>
      <td>0.584906</td>
      <td>0.075472</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-752fr61c (29 rows)</td>
      <td>1209643</td>
      <td>GEORGE MASON<br><br>Editor/Publisher<br><br>Pacific Business News</td>
      <td>GEORGE MASON<br>EDITOR / PUBLISHER<br>PACIFIC BUSINESS NEWS</td>
      <td>0.622642</td>
      <td>0.075472</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-752fr61c (29 rows)</td>
      <td>1270904</td>
      <td>JERRY BURRIS<br><br>Honolulu Advertiser</td>
      <td>JERRY BURRIS<br>HONOLULU ADVERTISER</td>
      <td>0.515152</td>
      <td>0.030303</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-752fr61c (29 rows)</td>
      <td>1304404</td>
      <td>RICHARD BORRECA<br><br>Honolulu Star-Bulletin</td>
      <td>RICHARD BORREGA<br>HONOLU STAR-BULLETIN</td>
      <td>0.487179</td>
      <td>0.102564</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-752fr61c (29 rows)</td>
      <td>1365899</td>
      <td>RICHARD BORRECA<br><br>Honolulu Star-Bulletin</td>
      <td>RICHARD BORREGA<br>HONOLU STAR-BULLETIN</td>
      <td>0.487179</td>
      <td>0.102564</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-752fr61c (29 rows)</td>
      <td>1400901</td>
      <td>JERRY BURRIS<br><br>Honolulu Advertiser</td>
      <td>JERRY BURRIS<br>HONOLULU ADVERTISER</td>
      <td>0.515152</td>
      <td>0.030303</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-752fr61c (29 rows)</td>
      <td>1551151</td>
      <td>JERRY BURRIS<br><br>Honolulu Advertiser</td>
      <td>JERRY BURRIS<br>HONOLULU ADVERTISER</td>
      <td>0.515152</td>
      <td>0.030303</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-752fr61c (29 rows)</td>
      <td>1585886</td>
      <td>RICHARD BORRECA<br><br>Honolulu Star-Bulletin</td>
      <td>RICHARD BORREGA<br>HONOLU STAR-BULLETIN</td>
      <td>0.487179</td>
      <td>0.102564</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-773txjbk (33 rows)</td>
      <td>203770</td>
      <td>HOALIKU DRAKE<br><br>Dept. of Hawaiian Homelands<br><br>Director</td>
      <td>HOALIKU DRAKE<br>DEPT. OF HAWAIIAN HOMELANDS<br>DIRECTOR</td>
      <td>0.557692</td>
      <td>0.038462</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-773txjbk (33 rows)</td>
      <td>217885</td>
      <td>NORMA WONG<br><br>Governor's Administrative<br><br>Assistant</td>
      <td>NORMA WONG<br>GOVERNOR'S ADMINISTRATIVE ASSISTANT</td>
      <td>0.666667</td>
      <td>0.062500</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-773txjbk (33 rows)</td>
      <td>229396</td>
      <td>KELLY DEAN<br><br>Hawaii Public Television</td>
      <td>KELLY DEAN<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.555556</td>
      <td>0.027778</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-773txjbk (33 rows)</td>
      <td>238772</td>
      <td>NORMA WONG<br><br>Governor's Administrative<br><br>Assistant</td>
      <td>NORMA WONG<br>GOVERNOR'S ADMINISTRATIVE ASSISTANT</td>
      <td>0.666667</td>
      <td>0.062500</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-773txjbk (33 rows)</td>
      <td>281782</td>
      <td>HOALIKU DRAKE<br><br>Dept. of Hawaiian Homelands<br><br>Director</td>
      <td>HOALIKU DRAKE<br>DEPT. OF HAWAIIAN HOMELANDS DIRECTOR</td>
      <td>0.576923</td>
      <td>0.057692</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-773txjbk (33 rows)</td>
      <td>306773</td>
      <td>BILLIE BEAMER<br><br>Former Dept. of Hawaiian <br><br>Homelands Director</td>
      <td>BILLIE BEAMER<br>FORMER DEPT. OF HAWAIIAN HOMELANDS DIRECTOR</td>
      <td>0.583333</td>
      <td>0.050000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-773txjbk (33 rows)</td>
      <td>369002</td>
      <td>MILILANI TRASK<br><br>Governor, Ka Lahui</td>
      <td>MILILANI<br>TRASK<br>GOVERNOR, KA LAHUI</td>
      <td>0.411765</td>
      <td>0.058824</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-773txjbk (33 rows)</td>
      <td>417751</td>
      <td>FRENCHY DeSOTO<br><br>Trustee<br><br>Office of Hawaiian Affairs</td>
      <td>FRENCHY DESOTO<br>TRUSTEE<br>OFFICE OF HAWAIIAN AFFAIRS</td>
      <td>0.568627</td>
      <td>0.039216</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-773txjbk (33 rows)</td>
      <td>454888</td>
      <td>MILILANI TRASK<br><br>Governor, Ka Lahui</td>
      <td>MILILANI<br>TRASK<br>GOVERNOR, KA LAHUAI</td>
      <td>0.441176</td>
      <td>0.088235</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-773txjbk (33 rows)</td>
      <td>533901</td>
      <td>FRENCHY DeSOTO<br><br>Trustee<br><br>Office of Hawaiian Affairs</td>
      <td>FRENCHY DESOTO<br>TRUSTEE<br>OFFICE OF HAWAIIAN AFFAIRS</td>
      <td>0.568627</td>
      <td>0.039216</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-773txjbk (33 rows)</td>
      <td>612145</td>
      <td>MILILANI TRASK<br><br>Governor, Ka Lahui</td>
      <td>MILILANI<br>TRASK<br>GOVERNOR, KA LAHUI</td>
      <td>0.411765</td>
      <td>0.058824</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-773txjbk (33 rows)</td>
      <td>826760</td>
      <td>EARL ARRUDA<br><br>President<br><br>Hawaii State Teachers Assn.</td>
      <td>EARL ARRUDA<br>PRESIDENT<br>HAWAII STATE TEACHERS ASSN.</td>
      <td>0.568627</td>
      <td>0.039216</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-773txjbk (33 rows)</td>
      <td>881882</td>
      <td>CHARLES TOGUCHI<br><br>Superintendent of Schools</td>
      <td>Charles Toguchi<br>SUPERINTENDENT OF SCHOOLS</td>
      <td>0.809524</td>
      <td>0.023810</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-773txjbk (33 rows)</td>
      <td>939907</td>
      <td>MARY BORD<br><br>Castle High Teacher</td>
      <td>MARY BORD<br>CASTLE HIGH TEACHER</td>
      <td>0.500000</td>
      <td>0.033333</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-773txjbk (33 rows)</td>
      <td>950250</td>
      <td>DEBBI BOLTZ<br><br>Castle High Teacher</td>
      <td>DEBBI BOLTZ<br>CASTLE HIGH TEACHER</td>
      <td>0.468750</td>
      <td>0.031250</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-773txjbk (33 rows)</td>
      <td>967267</td>
      <td>JOHN DOLLY<br><br>Dean, UH College of Education</td>
      <td>JOHN DOLLY<br>DEAN, UH COLLEGE OF EDUCATION</td>
      <td>0.487805</td>
      <td>0.024390</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-773txjbk (33 rows)</td>
      <td>1016517</td>
      <td>SEN. RON MENOR (D)<br><br>Senate Judiciary <br><br>Committee Chair</td>
      <td>SEN. RON MENOR (D)<br>SENATE JUDICIARY COMMITTEE CHAIR</td>
      <td>0.518519</td>
      <td>0.055556</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-773txjbk (33 rows)</td>
      <td>1031899</td>
      <td>D. G. "ANDY" ANDERSON<br><br>Republican Party Chairman</td>
      <td>D.G. "ANDY" ANDERSON<br>REPUBLICAN PARTY CHAIRMAN</td>
      <td>0.458333</td>
      <td>0.041667</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-773txjbk (33 rows)</td>
      <td>1053253</td>
      <td>SEN. RON MENOR (D)<br><br>Senate Judiciary <br><br>Committee Chair</td>
      <td>SEN. RON MENOR (D)<br>SENATE JUDICIARY COMMITTEE CHAIR</td>
      <td>0.518519</td>
      <td>0.055556</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-773txjbk (33 rows)</td>
      <td>1090657</td>
      <td>SEN. RICK REED (R)<br><br>Senate Minority Floor Leader</td>
      <td>SEN. RICK REED (R)<br>SENATE MINORITY FLOOR LEADER</td>
      <td>0.458333</td>
      <td>0.020833</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-773txjbk (33 rows)</td>
      <td>1116149</td>
      <td>SEN. MARY GEORGE (R)<br><br>Senate Minority Leader</td>
      <td>SEN. MARY GEORGE (R)<br>SENATE MINORITY LEADER</td>
      <td>0.409091</td>
      <td>0.022727</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-773txjbk (33 rows)</td>
      <td>1132132</td>
      <td>REP. WHITNEY ANDERSON (R)<br><br>Maunawili-Enchanted Lake</td>
      <td>REP. WHITNEY ANDERSON (R)<br>MAUNAWILI-ENCHANTED LAKES</td>
      <td>0.411765</td>
      <td>0.039216</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-773txjbk (33 rows)</td>
      <td>1160127</td>
      <td>D. G. "ANDY" ANDERSON<br><br>Republican Party Chairman</td>
      <td>D.G. "ANDY" ANDERSON<br>REPUBLICAN PARTY CHAIRMAN</td>
      <td>0.458333</td>
      <td>0.041667</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-773txjbk (33 rows)</td>
      <td>1196129</td>
      <td>JOHN RADCLIFFE<br><br>Good Neighbors-Good Planning</td>
      <td>JOHN RADCLIFFE<br>GOOD NEIGHBORS-GOOD PLANNING</td>
      <td>0.500000</td>
      <td>0.022727</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-773txjbk (33 rows)</td>
      <td>1215282</td>
      <td>PHIL ESTERMANN<br><br>Save Sandy Beach Coalition</td>
      <td>PHIL ESTERMANN<br>SAVE SANDY BEACH COALITION</td>
      <td>0.476190</td>
      <td>0.023810</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-773txjbk (33 rows)</td>
      <td>1232399</td>
      <td>KELLY DEAN<br><br>Hawaii Public Television</td>
      <td>KELLY DEAN<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.555556</td>
      <td>0.027778</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-773txjbk (33 rows)</td>
      <td>1265899</td>
      <td>JEREMY HARRIS<br><br>Honolulu Managing Director</td>
      <td>JEREMY HARRIS<br>HONOLULU MANAGING DIRECTOR</td>
      <td>0.536585</td>
      <td>0.024390</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-773txjbk (33 rows)</td>
      <td>1325392</td>
      <td>FRANK FASI (R)<br><br>Honolulu Mayor</td>
      <td>FRANK FASI(R)<br>HONOLULU MAYOR</td>
      <td>0.433333</td>
      <td>0.066667</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-773txjbk (33 rows)</td>
      <td>1374775</td>
      <td>JERRY BURRIS<br><br>Honolulu Advertiser</td>
      <td>JERRY BURRIS<br>HONOLULU ADVERTISER</td>
      <td>0.515152</td>
      <td>0.030303</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-773txjbk (33 rows)</td>
      <td>1407007</td>
      <td>RICHARD BORRECA<br><br>Honolulu Star-Bulletin</td>
      <td>RICHARD BORREGA<br>HONOLU STAR-BULLETIN</td>
      <td>0.487179</td>
      <td>0.102564</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-773txjbk (33 rows)</td>
      <td>1517651</td>
      <td>RICHARD BORRECA<br><br>Honolulu Star-Bulletin</td>
      <td>RICHARD BORREGA<br>HONOLU STAR-BULLETIN</td>
      <td>0.487179</td>
      <td>0.102564</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-773txjbk (33 rows)</td>
      <td>1567901</td>
      <td>JERRY BURRIS<br><br>Honolulu Advertiser</td>
      <td>JERRY BURRIS<br>HONOLULU ADVERTISER</td>
      <td>0.515152</td>
      <td>0.030303</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-773txjbk (33 rows)</td>
      <td>1667901</td>
      <td>RICHARD BORRECA<br><br>Honolulu Star-Bulletin</td>
      <td>RICHARD BORRECA<br>HONOLU STAR-BULLETIN</td>
      <td>0.461538</td>
      <td>0.076923</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-77fqzf2c (15 rows)</td>
      <td>578278</td>
      <td>NORMAN MIZUGUCHI (D)<br><br>Senate President</td>
      <td>NORMAN MIZUGUCHI (D)<br>SENATE PRESIDENT</td>
      <td>0.368421</td>
      <td>0.026316</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-77fqzf2c (15 rows)</td>
      <td>619653</td>
      <td>CATHY FOY</td>
      <td>CATHY FOY</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-77fqzf2c (15 rows)</td>
      <td>890257</td>
      <td>REVEREND CHRIS ENG<br><br>United Church of Christ</td>
      <td>REVEREND CHRIS ENG<br>UNITED CHURCH OF CHRIST</td>
      <td>0.418605</td>
      <td>0.023256</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-77fqzf2c (15 rows)</td>
      <td>1129530</td>
      <td>PAUL KAWAGUCHI<br><br>Senate Chief Clerk</td>
      <td>PAUL KAWAGUCHI<br>SENATE CHIEF CLERK</td>
      <td>0.411765</td>
      <td>0.029412</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-77fqzf2c (15 rows)</td>
      <td>1223524</td>
      <td>NORMAN MIZUGUCHI (D)<br><br>Senate President</td>
      <td>NORMAN MIZUGUCHI (D)<br>SENATE PRESIDENT</td>
      <td>0.368421</td>
      <td>0.026316</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-77fqzf2c (15 rows)</td>
      <td>1352753</td>
      <td>NORMAN MIZUGUCHI (D)<br><br>Senate President</td>
      <td>NORMAN MIZUGUCHI (D)<br>SENATE PRESIDENT</td>
      <td>0.368421</td>
      <td>0.026316</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-77fqzf2c (15 rows)</td>
      <td>1718385</td>
      <td>NORMAN MIZUGUCHI (D)<br><br>Senate President</td>
      <td>NORMAN MZUGUCHI (D)<br>SENATE PRESIDENT</td>
      <td>0.394737</td>
      <td>0.052632</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-77fqzf2c (15 rows)</td>
      <td>2176643</td>
      <td>WHITNEY ANDERSON (R)<br><br>Senate Minority Leader</td>
      <td>WHITNEY ANDERSON (R)<br>SENATE MINORITY LEADER</td>
      <td>0.409091</td>
      <td>0.022727</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-77fqzf2c (15 rows)</td>
      <td>2498632</td>
      <td>WHITNEY ANDERSON (R)<br><br>Senate Minority Leader</td>
      <td>WHITNEY ANDERSON (R)<br>SENATE MINORITY LEADER</td>
      <td>0.409091</td>
      <td>0.022727</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-77fqzf2c (15 rows)</td>
      <td>2840407</td>
      <td>WHITNEY ANDERSON (R)<br><br>Senate Minority Leader</td>
      <td>WHITNEY ANDERSON (R)<br>SENATE MINORITY LEADER</td>
      <td>0.409091</td>
      <td>0.022727</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-77fqzf2c (15 rows)</td>
      <td>3417885</td>
      <td>DAN BOYLAN<br><br>Hawaii Public Television</td>
      <td>DAN BOYLAN<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.555556</td>
      <td>0.027778</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-77fqzf2c (15 rows)</td>
      <td>3599900</td>
      <td>JOSEPH M. SOUKI (D)<br><br>Speaker Of The House</td>
      <td>JOSEPH M. SOUKI (D)<br>SPEAKER OF THE HOUSE</td>
      <td>0.341463</td>
      <td>0.024390</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-77fqzf2c (15 rows)</td>
      <td>4515015</td>
      <td>JOSEPH M. SOUKI (D)<br><br>Speaker Of The House</td>
      <td>JOSEPH M. SOUKI<br>SPEAKER OF THE HOUSE</td>
      <td>0.439024</td>
      <td>0.121951</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-77fqzf2c (15 rows)</td>
      <td>4695529</td>
      <td>JOSEPH M. SOUKI (D)<br><br>Speaker Of The House</td>
      <td>JOSEPH M. SOUKI<br>(D)<br>SPEAKER OF THE HOUSE</td>
      <td>0.365854</td>
      <td>0.048780</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-77fqzf2c (15 rows)</td>
      <td>5620654</td>
      <td>QUENTIN KAWANANAKOA (R)<br><br>House Minority Leader</td>
      <td>QUENTIN KAWANAKOA (R)<br>HOUSE MINORITY LEADER</td>
      <td>0.413043</td>
      <td>0.065217</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-79v15nz0 (5 rows)</td>
      <td>424157</td>
      <td>JAMES WAKATSUKI<br><br>SPEAKER OF THE HOUSE</td>
      <td>JAMES WAKATSUKI<br>SPEAKER OF HOUSE</td>
      <td>0.135135</td>
      <td>0.135135</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-79v15nz0 (5 rows)</td>
      <td>930764</td>
      <td>JAMES WAKATSUKI<br><br>SPEAKER OF THE HOUSE</td>
      <td>JAMES WAKATSUKI<br>SPEAKER OF HOUSE</td>
      <td>0.135135</td>
      <td>0.135135</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-79v15nz0 (5 rows)</td>
      <td>1336904</td>
      <td>SEN. DUKE KAWASAKI</td>
      <td>```<br>SEN. DUKE KAWAISAKI<br>```</td>
      <td>0.500000</td>
      <td>0.500000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-79v15nz0 (5 rows)</td>
      <td>1720888</td>
      <td>REP. KINAU KAMALII</td>
      <td>```<br>REP. KINAU KAMALII<br>```</td>
      <td>0.444444</td>
      <td>0.444444</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-79v15nz0 (5 rows)</td>
      <td>1840908</td>
      <td>REP. HENRY PETERS</td>
      <td>```<br>REP. HENRY PETERS<br>```</td>
      <td>0.470588</td>
      <td>0.470588</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-805x6k1p (35 rows)</td>
      <td>53654</td>
      <td>CEC HEFTEL</td>
      <td>CEC HEFTEL</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-805x6k1p (35 rows)</td>
      <td>117885</td>
      <td>JOHN WAIHEE</td>
      <td>JOHN WAIHEE</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-805x6k1p (35 rows)</td>
      <td>192392</td>
      <td>PAUL H. SNIDER</td>
      <td>PAUL H. SNIDER</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-805x6k1p (35 rows)</td>
      <td>257024</td>
      <td>TONY<br><br>HODGES</td>
      <td>TONY HODGES</td>
      <td>0.166667</td>
      <td>0.166667</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-805x6k1p (35 rows)</td>
      <td>322256</td>
      <td>PATSY T. MINK</td>
      <td>PATSY T. MINK</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-805x6k1p (35 rows)</td>
      <td>387154</td>
      <td>WILLIAM K.<br><br>"BILLY" KUAIWA</td>
      <td>```<br>WILLIAM K. "BILLY" KUAIAWA<br>```</td>
      <td>0.423077</td>
      <td>0.423077</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-805x6k1p (35 rows)</td>
      <td>451518</td>
      <td>JOHN WAIHEE</td>
      <td>JOHN WAIHEE</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-805x6k1p (35 rows)</td>
      <td>514281</td>
      <td>CEC HEFTEL</td>
      <td>CEC HEFTEL</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-805x6k1p (35 rows)</td>
      <td>570404</td>
      <td>JERRY BURRIS</td>
      <td>JERRY BURRIS</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-805x6k1p (35 rows)</td>
      <td>609877</td>
      <td>CEC HEFTEL</td>
      <td>CEC HEFTEL</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-805x6k1p (35 rows)</td>
      <td>679880</td>
      <td>JOHN WAIHEE</td>
      <td>JOHN WAIHEE</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-805x6k1p (35 rows)</td>
      <td>713647</td>
      <td>PATSY T. MINK</td>
      <td>PATSY T. MINK</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-805x6k1p (35 rows)</td>
      <td>782282</td>
      <td>WILLIAM K.<br><br>"BILLY" KUAIWA</td>
      <td>```<br>WILLIAM K. "BILLY" KUAIAWA<br>```</td>
      <td>0.423077</td>
      <td>0.423077</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-805x6k1p (35 rows)</td>
      <td>846013</td>
      <td>TONY<br><br>HODGES</td>
      <td>TONY HODGES</td>
      <td>0.166667</td>
      <td>0.166667</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-805x6k1p (35 rows)</td>
      <td>910511</td>
      <td>PAUL H. SNIDER</td>
      <td>PAUL H. SNIDER</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-805x6k1p (35 rows)</td>
      <td>974508</td>
      <td>BARBARA TANABE</td>
      <td>```<br>BARBARA TANABE<br>```</td>
      <td>0.571429</td>
      <td>0.571429</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-805x6k1p (35 rows)</td>
      <td>999900</td>
      <td>CEC HEFTEL</td>
      <td>```<br>CEC HEFTEL<br>```</td>
      <td>0.800000</td>
      <td>0.800000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-805x6k1p (35 rows)</td>
      <td>1068635</td>
      <td>TONY<br><br>HODGES</td>
      <td>TONY HODGES</td>
      <td>0.166667</td>
      <td>0.166667</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-805x6k1p (35 rows)</td>
      <td>1134768</td>
      <td>WILLIAM K.<br><br>"BILLY" KUAIWA</td>
      <td>```<br>WILLIAM K. "BILLY" KUAIAWA<br>```</td>
      <td>0.423077</td>
      <td>0.423077</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-805x6k1p (35 rows)</td>
      <td>1193760</td>
      <td>PAUL H. SNIDER</td>
      <td>PAUL H. SNIDER</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-805x6k1p (35 rows)</td>
      <td>1244278</td>
      <td>PATSY T. MINK</td>
      <td>PATSY T. MINK</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-805x6k1p (35 rows)</td>
      <td>1312779</td>
      <td>JOHN WAIHEE</td>
      <td>JOHN WAIHEE</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-805x6k1p (35 rows)</td>
      <td>1378645</td>
      <td>JOHN SIMONDS</td>
      <td>JOHN SIMONDS</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-805x6k1p (35 rows)</td>
      <td>1399032</td>
      <td>TONY<br><br>HODGES</td>
      <td>TONY HODGES</td>
      <td>0.166667</td>
      <td>0.166667</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-805x6k1p (35 rows)</td>
      <td>1466266</td>
      <td>JOHN WAIHEE</td>
      <td>JOHN WAIHEE</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-805x6k1p (35 rows)</td>
      <td>1534902</td>
      <td>PATSY T. MINK</td>
      <td>PATSY T. MINK</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-805x6k1p (35 rows)</td>
      <td>1604404</td>
      <td>WILLIAM K.<br><br>"BILLY" KUAIWA</td>
      <td>```<br>WILLIAM K. "BILLY" KUAIAWA<br>```</td>
      <td>0.423077</td>
      <td>0.423077</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-805x6k1p (35 rows)</td>
      <td>1669002</td>
      <td>PAUL H. SNIDER</td>
      <td>PAUL H. SNIDER</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-805x6k1p (35 rows)</td>
      <td>1737404</td>
      <td>CEC HEFTEL</td>
      <td>```<br>CEC HEFTEL<br>```</td>
      <td>0.800000</td>
      <td>0.800000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-805x6k1p (35 rows)</td>
      <td>1813146</td>
      <td>WILLIAM K.<br><br>"BILLY" KUAIWA</td>
      <td>```<br>WILLIAM K. "BILLY" KUAIAWA<br>```</td>
      <td>0.423077</td>
      <td>0.423077</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-805x6k1p (35 rows)</td>
      <td>1912646</td>
      <td>CEC HEFTEL</td>
      <td>```<br>CEC HEFETEL<br>```</td>
      <td>0.900000</td>
      <td>0.900000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-805x6k1p (35 rows)</td>
      <td>1991758</td>
      <td>JOHN WAIHEE</td>
      <td>JOHN WAIHEE</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-805x6k1p (35 rows)</td>
      <td>2089256</td>
      <td>PATSY T. MINK</td>
      <td>PATSY T. MINK</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-805x6k1p (35 rows)</td>
      <td>2182649</td>
      <td>PAUL H. SNIDER</td>
      <td>PAUL H. SNIDER</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-805x6k1p (35 rows)</td>
      <td>2278879</td>
      <td>TONY<br><br>HODGES</td>
      <td>TONY HODGES</td>
      <td>0.166667</td>
      <td>0.166667</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-83xsjcgk (13 rows)</td>
      <td>841642</td>
      <td>Sen. Malama Solomon</td>
      <td>Sen. Malama Solomon</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-83xsjcgk (13 rows)</td>
      <td>892259</td>
      <td>Reverend Chris Eng<br><br>United Church of Christ</td>
      <td>Reverend Chris Eng<br>United Church of Christ</td>
      <td>0.023256</td>
      <td>0.023256</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-83xsjcgk (13 rows)</td>
      <td>982015</td>
      <td>Reverend Chris Eng<br><br>United Church of Christ</td>
      <td>Reverend Chris Eng<br>United Church of Christ</td>
      <td>0.023256</td>
      <td>0.023256</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-83xsjcgk (13 rows)</td>
      <td>1106640</td>
      <td>Paul Kawaguchi<br><br>Senate Chief Clerk</td>
      <td>```<br>PAUL KAWAGUCHI<br>SENATE CHIEF CLERK<br>```</td>
      <td>0.970588</td>
      <td>0.264706</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-83xsjcgk (13 rows)</td>
      <td>1418519</td>
      <td>Paul Kawaguchi<br><br>Senate Chief Clerk</td>
      <td>PAUL KAWAGUCHI<br>SENATE CHIEF CLERK</td>
      <td>0.735294</td>
      <td>0.029412</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-83xsjcgk (13 rows)</td>
      <td>1608008</td>
      <td>Ronald T. Y. Moon<br><br>Chief Justice</td>
      <td>RONALD TY. MOON<br>CHIEF JUSTICE</td>
      <td>0.656250</td>
      <td>0.093750</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-83xsjcgk (13 rows)</td>
      <td>1864531</td>
      <td>Norman Mizuguchi (D)<br><br>Senate President</td>
      <td>NORMAN MIZUGUCHI (D)<br>SENATE PRESIDENT</td>
      <td>0.710526</td>
      <td>0.026316</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-83xsjcgk (13 rows)</td>
      <td>2405506</td>
      <td>Norman Mizuguchi (D)<br><br>Senate President</td>
      <td>NORMAN MIZUGUCHI (D)<br>SENATE PRESIDENT</td>
      <td>0.710526</td>
      <td>0.026316</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-83xsjcgk (13 rows)</td>
      <td>2748148</td>
      <td>Norman Mizuguchi (D)<br><br>Senate President</td>
      <td>NORMAN MIZUGUCHI (D)<br>SENATE PRESIDENT</td>
      <td>0.710526</td>
      <td>0.026316</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-83xsjcgk (13 rows)</td>
      <td>2939273</td>
      <td>Whitney Anderson (R)<br><br>Senate Minority Leader</td>
      <td>Whitney Anderson (R) Senate Minority Leader</td>
      <td>0.045455</td>
      <td>0.045455</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-83xsjcgk (13 rows)</td>
      <td>3284017</td>
      <td>Whitney Anderson (R)<br><br>Senate Minority Leader</td>
      <td>Whitney Anderson (R) Senate Minority Leader</td>
      <td>0.045455</td>
      <td>0.045455</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-83xsjcgk (13 rows)</td>
      <td>3643510</td>
      <td>DAN BOYLAN<br><br>Hawaii Public Television</td>
      <td>DAN BOYLAN<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.555556</td>
      <td>0.027778</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-83xsjcgk (13 rows)</td>
      <td>3750150</td>
      <td>Ronald T. Y. Moon<br><br>Chief Justice</td>
      <td>RONALD TY. MOON<br>CHIEF JUSTICE</td>
      <td>0.656250</td>
      <td>0.093750</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-881jx2zw (6 rows)</td>
      <td>437638</td>
      <td>WARREN PRICE<br><br>Attorney General</td>
      <td>WARREN PRICE<br>ATTORNEY GENERAL</td>
      <td>0.466667</td>
      <td>0.033333</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-881jx2zw (6 rows)</td>
      <td>559626</td>
      <td>DANTE CARPENTER<br><br>Hawaii County Mayor</td>
      <td>DANTE CARPENTER<br>HAWAII COUNTY MAYOR</td>
      <td>0.416667</td>
      <td>0.027778</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-881jx2zw (6 rows)</td>
      <td>576777</td>
      <td>HANNIBAL TAVARES<br><br>Maui County Mayor</td>
      <td>HANNIBAL TAVARES<br>MAUI COUNTY MAYOR</td>
      <td>0.371429</td>
      <td>0.028571</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-881jx2zw (6 rows)</td>
      <td>1002269</td>
      <td>REP. BRIAN TANIGUCHI (D)<br><br>Chairman - House Committee<br><br>on Higher Education</td>
      <td>REP. BRIAN TANIGUCHI (D)<br>Chairman - House Committee on Higher Education</td>
      <td>0.041096</td>
      <td>0.041096</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-881jx2zw (6 rows)</td>
      <td>1050751</td>
      <td>MOANIKEALA AKAKA<br><br>Trustee<br><br>Office of Hawaiian Affairs</td>
      <td>MOANIKEALA AKAKA<br>TRUSTEE<br>OFFICE OF HAWAIIAN AFFAIRS</td>
      <td>0.528302</td>
      <td>0.037736</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-881jx2zw (6 rows)</td>
      <td>1171905</td>
      <td>REP. ROLAND KOTANI (D)</td>
      <td>```<br>REP - ROLAND KOTANI (D)<br>```</td>
      <td>0.454545</td>
      <td>0.454545</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-88cfz00w (37 rows)</td>
      <td>92125</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-88cfz00w (37 rows)</td>
      <td>152019</td>
      <td>GOVERNOR JOHN WAIHEE</td>
      <td>GOVERNOR JOHN WAIHEE</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-88cfz00w (37 rows)</td>
      <td>181515</td>
      <td>SEN. RICHARD WONG (D)<br><br>Senate President</td>
      <td>SEN. RICHARD WONG (D)<br>SENATE PRESIDENT</td>
      <td>0.358974</td>
      <td>0.025641</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-88cfz00w (37 rows)</td>
      <td>204638</td>
      <td>REP. DANIEL KIHANO (D)<br><br>House Speaker</td>
      <td>REP. DANIEL KIHANO (D)<br>HOUSE SPEAKER</td>
      <td>0.297297</td>
      <td>0.027027</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-88cfz00w (37 rows)</td>
      <td>235636</td>
      <td>SEN. MARY GEORGE (R)<br><br>Senate Minority Leader</td>
      <td>SEN. MARY GEORGE (R)<br>SENATE MINORITY LEADER</td>
      <td>0.409091</td>
      <td>0.022727</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-88cfz00w (37 rows)</td>
      <td>302903</td>
      <td>GOVERNOR JOHN WAIHEE</td>
      <td>GOVERNOR JOHN WAIHEE</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-88cfz00w (37 rows)</td>
      <td>375375</td>
      <td>REP. ROMY CACHOLA (D)<br><br>Chair, House Committee on<br><br>Tourism</td>
      <td>REP ROMY CACHOLA (D)<br>Chair, House Committee on Tourism</td>
      <td>0.070175</td>
      <td>0.070175</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-88cfz00w (37 rows)</td>
      <td>398131</td>
      <td>RAY MALLOY<br><br>Ala Moana/Kakaako<br><br>Neighborhood Board</td>
      <td>RAY MALLOY<br>ALA MOANA / KAKAAKO<br>NEIGHBORHOOD BOARD</td>
      <td>0.632653</td>
      <td>0.081633</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-88cfz00w (37 rows)</td>
      <td>435769</td>
      <td>ROGER ULVELING<br><br>Director, Dept. of Business &<br><br>Economic Development</td>
      <td>ROGER ULVELING<br>DIRECTOR, DEPT. OF BUSINESS & ECONOMIC DEVELOPMENT</td>
      <td>0.582090</td>
      <td>0.044776</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-88cfz00w (37 rows)</td>
      <td>518385</td>
      <td>MARY SHIN<br><br>Merchants' Association</td>
      <td>MARY SHIN<br>MERCHANTS' ASSOCIATION</td>
      <td>0.575758</td>
      <td>0.030303</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-88cfz00w (37 rows)</td>
      <td>558025</td>
      <td>SEN. MILTON HOLT (D)<br><br>Chair, Senate Tourism Committee</td>
      <td>SEN. MILTON HOLT (D)<br>Chair, Senate Tourism Committee</td>
      <td>0.018868</td>
      <td>0.018868</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-88cfz00w (37 rows)</td>
      <td>572639</td>
      <td>REP. WHITNEY ANDERSON (R)</td>
      <td>```<br>REP WHITNEY ANDERSON (R)<br>```</td>
      <td>0.360000</td>
      <td>0.360000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-88cfz00w (37 rows)</td>
      <td>591258</td>
      <td>SEN. CLAYTON HEE (D)</td>
      <td>SEN. CLAYTON HEE (D)</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-88cfz00w (37 rows)</td>
      <td>618385</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-88cfz00w (37 rows)</td>
      <td>702503</td>
      <td>REP. ANDREW LEVIN (D)<br><br>Chair, Water, Land Use<br><br>Dev., & Hawaiian Affairs Com.</td>
      <td>REP ANDREW LEVIN<br>(D) CHAIR, WATER, LAND USE<br>DEV, & HAWAIIAN AFFAIRS COM.</td>
      <td>0.473684</td>
      <td>0.078947</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-88cfz00w (37 rows)</td>
      <td>757257</td>
      <td>SEN. MALAMA SOLOMON (D)</td>
      <td>```<br>SEN. MALAMA SOLOMON (D)<br>```</td>
      <td>0.347826</td>
      <td>0.347826</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-88cfz00w (37 rows)</td>
      <td>796263</td>
      <td>SEN. CLAYTON HEE (D)</td>
      <td>SEN. CLAYTON HEE (D)</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-88cfz00w (37 rows)</td>
      <td>831532</td>
      <td>WARREN PRICE<br><br>Attorney General</td>
      <td>WARREN PRICE<br>ATTORNEY GENERAL</td>
      <td>0.466667</td>
      <td>0.033333</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-88cfz00w (37 rows)</td>
      <td>903136</td>
      <td>SEN. MAMORU YAMASAKI (D)<br><br>Chair, Senate Ways and means<br><br>Committee</td>
      <td>```<br>SEN. MAMORU YAMASAKI (D)<br>Chair, Senate Ways and Means Committee<br>```</td>
      <td>0.184615</td>
      <td>0.169231</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-88cfz00w (37 rows)</td>
      <td>944144</td>
      <td>REP. HARVEY TAJIRI (D)</td>
      <td>```<br>REP HARVEY TAJIRI (D)<br>```</td>
      <td>0.409091</td>
      <td>0.409091</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-88cfz00w (37 rows)</td>
      <td>1021255</td>
      <td>DANTE CARPENTER<br><br>Hawaii County Mayor</td>
      <td>DANTE CARPENTER<br>HAWAII COUNTY MAYOR</td>
      <td>0.416667</td>
      <td>0.027778</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-88cfz00w (37 rows)</td>
      <td>1048282</td>
      <td>SEN. RON MENOR (D)</td>
      <td>SEN. RON MENOR (D)</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-88cfz00w (37 rows)</td>
      <td>1067901</td>
      <td>JOSEPH CONANT<br><br>Director, Housing Finance and<br><br>Development Corporation</td>
      <td>JOSEPH CONANT<br>DIRECTOR, HOUSING FINANCE AND<br>DEVELOPMENT CORPORATION</td>
      <td>0.637681</td>
      <td>0.028986</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-88cfz00w (37 rows)</td>
      <td>1093126</td>
      <td>GOVERNOR JOHN WAIHEE</td>
      <td>```<br>GOVERNOR JOHN WAIHEE<br>```</td>
      <td>0.400000</td>
      <td>0.400000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-88cfz00w (37 rows)</td>
      <td>1189756</td>
      <td>REP. BRIAN TANIGUCHI (D)<br><br>Chairman - House Committee<br><br>on Higher Education</td>
      <td>REP. BRIAN-TANIGUCHI (D)<br>Chairman - House Committee on Higher Education</td>
      <td>0.054795</td>
      <td>0.054795</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-88cfz00w (37 rows)</td>
      <td>1241408</td>
      <td>MOANIKEALA AKAKA<br><br>Trustee<br><br>Office of Hawaiian Affairs</td>
      <td>MOANIKEALA AKAKA<br>TRUSTEE<br>OFFICE OF HAWAIIAN AFFAIRS</td>
      <td>0.528302</td>
      <td>0.037736</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-88cfz00w (37 rows)</td>
      <td>1279780</td>
      <td>SEN. RICHARD MATSUURA (D)<br><br>Chair, Senate Agriculture<br><br>Committee</td>
      <td>```<br>SEN. RICHARD MATSUURA (D)<br>Chair, Senate Agriculture Committee<br>```</td>
      <td>0.174603</td>
      <td>0.174603</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-88cfz00w (37 rows)</td>
      <td>1360894</td>
      <td>SEN. STEVE COBB (D)<br><br>Chair, Senate Consumer<br><br>Protection Committee</td>
      <td>SEN. STEVE COBB (D)<br>Chair, Senate Consumer Protection Committee</td>
      <td>0.046154</td>
      <td>0.046154</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-88cfz00w (37 rows)</td>
      <td>1403136</td>
      <td>SEN. RUSSELL BLAIR (D)</td>
      <td>SEN. RUSSELL BLAIR (D)</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-88cfz00w (37 rows)</td>
      <td>1443277</td>
      <td>REP. DANIEL KIHANO (D)<br><br>House Speaker</td>
      <td>```<br>REP DANIEL KIHANO (D)<br>HOUSE SPEAKER<br>```</td>
      <td>0.540541</td>
      <td>0.270270</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-88cfz00w (37 rows)</td>
      <td>1474508</td>
      <td>SEN. MARY GEORGE (R)<br><br>Senate Minority Leader</td>
      <td>SEN. MARY GEORGE (R)<br>SENATE MINORITY LEADER</td>
      <td>0.409091</td>
      <td>0.022727</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-88cfz00w (37 rows)</td>
      <td>1504505</td>
      <td>GOVERNOR JOHN WAIHEE</td>
      <td>```<br>GOVERNOR JOHN WAIHEE<br>```</td>
      <td>0.400000</td>
      <td>0.400000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-88cfz00w (37 rows)</td>
      <td>1550751</td>
      <td>ROGER ULVELING<br><br>Director, Dept. of Business &<br><br>Economic Development</td>
      <td>ROGER ULVELING<br>DIRECTOR, DEPT. OF BUSINESS & ECONOMIC DEVELOPMENT</td>
      <td>0.582090</td>
      <td>0.044776</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-88cfz00w (37 rows)</td>
      <td>1586753</td>
      <td>REP. MICHAEL LIU (R)<br><br>House Minority Leader</td>
      <td>REP. MICHAEL LIU (R)<br>HOUSE MINORITY LEADER</td>
      <td>0.395349</td>
      <td>0.023256</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-88cfz00w (37 rows)</td>
      <td>1637638</td>
      <td>BETTE TATUM<br><br>Small Business Lobbyist</td>
      <td>BETTE TATUM<br>Small Business Lobbyist</td>
      <td>0.027778</td>
      <td>0.027778</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-88cfz00w (37 rows)</td>
      <td>1658025</td>
      <td>IAN LIND<br><br>Lobbyist</td>
      <td>```<br>IAN LIND Lobbyist<br>```</td>
      <td>0.555556</td>
      <td>0.555556</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-88cfz00w (37 rows)</td>
      <td>1684017</td>
      <td>REP. MICHAEL LIU (R)<br><br>House Minority Leader</td>
      <td>REP. MICHAEL LIU (R)<br>HOUSE MINORITY LEADER</td>
      <td>0.395349</td>
      <td>0.023256</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-89280rcv (19 rows)</td>
      <td>240407</td>
      <td>REP. JOSEPH SOUKI (D)<br><br>House Finance Comm. Chair</td>
      <td>```<br>REP. JOSEPH SOUKI (D)<br>HOUSE FINANCE COMM. CHAIR<br>```</td>
      <td>0.541667</td>
      <td>0.187500</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-89280rcv (19 rows)</td>
      <td>341642</td>
      <td>SEN. LEHUA FERNANDES<br><br>SALLING (D)<br><br>Senate Transportation<br><br>Committee Chair</td>
      <td>SEN. LEHUA FERNANDES<br>SALLING (D)<br>SENATE TRANSPORTATION COMMITTEE CHAIR</td>
      <td>0.465753</td>
      <td>0.054795</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-89280rcv (19 rows)</td>
      <td>396029</td>
      <td>REP. ED BYBEE (D)<br><br>Mokapu-Kailua</td>
      <td>REP. ED BYBEE (D)<br>MOKAPU-KAILUA</td>
      <td>0.343750</td>
      <td>0.031250</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-89280rcv (19 rows)</td>
      <td>406640</td>
      <td>SEN. RUSSELL BLAIR (D)<br><br>Makiki-Ala Moana</td>
      <td>SEN. RUSSELL BLAIR (D)<br>MAKIKI - ALA MOANA</td>
      <td>0.350000</td>
      <td>0.075000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-89280rcv (19 rows)</td>
      <td>425626</td>
      <td>KELLY DEAN<br><br>Hawaii Public Television</td>
      <td>KELLY DEAN<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.555556</td>
      <td>0.027778</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-89280rcv (19 rows)</td>
      <td>451251</td>
      <td>SEN. MIKE COZIER (D)<br><br>Senate Housing<br><br>Committee Chair</td>
      <td>SEN. MIKE COZIER (D)<br>SENATE HOUSING COMMITTEE CHAIR</td>
      <td>0.490566</td>
      <td>0.056604</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-89280rcv (19 rows)</td>
      <td>472139</td>
      <td>SEN. STEVE COBB (D)<br><br>Waialae-Palolo</td>
      <td>SEN. STEVE COBB (D)<br>WAIALAE-PALO</td>
      <td>0.342857</td>
      <td>0.085714</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-89280rcv (19 rows)</td>
      <td>557257</td>
      <td>JERRY BURRIS<br><br>Honolulu Advertiser</td>
      <td>JERRY BURRIS<br>HONOLULU ADVERTISER</td>
      <td>0.515152</td>
      <td>0.030303</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-89280rcv (19 rows)</td>
      <td>607007</td>
      <td>RICHARD BORRECA<br><br>Honolulu Star-Bulletin</td>
      <td>RICHARD BORREGA<br>HONOLU STAR-BULLETIN</td>
      <td>0.487179</td>
      <td>0.102564</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-89280rcv (19 rows)</td>
      <td>692759</td>
      <td>DAN BOYLAN<br><br>Honolulu Magazine</td>
      <td>DAN BOYLAN<br>HONOLU MAGAZINE</td>
      <td>0.517241</td>
      <td>0.103448</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-89280rcv (19 rows)</td>
      <td>772773</td>
      <td>BARBARA MARSHALL<br><br>KHON TV-2</td>
      <td>BARBARA MARSHALL<br>KHON TV-2</td>
      <td>0.037037</td>
      <td>0.037037</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-89280rcv (19 rows)</td>
      <td>933400</td>
      <td>BARBARA MARSHALL<br><br>KHON TV-2</td>
      <td>BARBARA MARSHALL<br>KHON TV-2</td>
      <td>0.037037</td>
      <td>0.037037</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-89280rcv (19 rows)</td>
      <td>1002002</td>
      <td>RICHARD BORRECA<br><br>Honolulu Star-Bulletin</td>
      <td>RICHARD BORREGA<br>HONOLU STAR-BULLETIN</td>
      <td>0.487179</td>
      <td>0.102564</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-89280rcv (19 rows)</td>
      <td>1060127</td>
      <td>JERRY BURRIS<br><br>Honolulu Advertiser</td>
      <td>JERRY BURRIS<br>HONOLULU ADVERTISER</td>
      <td>0.515152</td>
      <td>0.030303</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-89280rcv (19 rows)</td>
      <td>1119753</td>
      <td>DAN BOYLAN<br><br>Honolulu Magazine</td>
      <td>DAN BOYLAN<br>HONOLULU MAGAZINE</td>
      <td>0.517241</td>
      <td>0.034483</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-89280rcv (19 rows)</td>
      <td>1264031</td>
      <td>BARBARA MARSHALL<br><br>KHON TV-2</td>
      <td>BARBARA MARSHALL<br>KHON TV-2</td>
      <td>0.037037</td>
      <td>0.037037</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-89280rcv (19 rows)</td>
      <td>1413146</td>
      <td>JERRY BURRIS<br><br>Honolulu Advertiser</td>
      <td>JERRY BURRIS<br>HONOLULU ADVERTISER</td>
      <td>0.515152</td>
      <td>0.030303</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-89280rcv (19 rows)</td>
      <td>1448882</td>
      <td>DAN BOYLAN<br><br>Honolulu Magazine</td>
      <td>DAN BOYLAN<br>HONOLULU MAGAZINE</td>
      <td>0.517241</td>
      <td>0.034483</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-89280rcv (19 rows)</td>
      <td>1627394</td>
      <td>DAN BOYLAN<br><br>Honolulu Magazine</td>
      <td>DAN BOYLAN<br>HONOLU MAGAZINE</td>
      <td>0.517241</td>
      <td>0.103448</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-902z3dxg (6 rows)</td>
      <td>759760</td>
      <td>AL HARRINGTON</td>
      <td>AL HARRINGTON</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-902z3dxg (6 rows)</td>
      <td>1156890</td>
      <td>DANIEL KIHANO<br><br>Speaker of the House</td>
      <td>DANIEL KIHANO<br>SPEAKER OF THE HOUSE</td>
      <td>0.457143</td>
      <td>0.028571</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-902z3dxg (6 rows)</td>
      <td>1542509</td>
      <td>DANIEL KIHANO<br><br>Speaker of the House</td>
      <td>DANIEL KIHANO<br>SPEAKER OF THE HOUSE</td>
      <td>0.457143</td>
      <td>0.028571</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-902z3dxg (6 rows)</td>
      <td>2059526</td>
      <td>MICHAEL LIU<br><br>Minority Leader</td>
      <td>MICHAEL LIU<br>MINORITY LEADER</td>
      <td>0.464286</td>
      <td>0.035714</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-902z3dxg (6 rows)</td>
      <td>2254388</td>
      <td>MICHAEL LIU<br><br>Minority Leader</td>
      <td>MICHAEL LIU<br>MINORITY LEADER</td>
      <td>0.464286</td>
      <td>0.035714</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-902z3dxg (6 rows)</td>
      <td>3091658</td>
      <td>LYNETTE LO TOM</td>
      <td>LYNETTE LO TOM</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-902z3f8d (2 rows)</td>
      <td>506773</td>
      <td>REP. ANDREW LEVIN (D)<br><br>Chair, Water, Land Use<br><br>Dev., & Hawaiian Affairs Com.</td>
      <td>REP ANDREW LEVIN<br>(D) CHAIR, WATER, LAND USE<br>DEV, & HAWAIIAN AFFAIRS COM.</td>
      <td>0.473684</td>
      <td>0.078947</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-902z3f8d (2 rows)</td>
      <td>628629</td>
      <td>SEN. MALAMA SOLOMON (D)</td>
      <td>```<br>SEN. MALAMA SOLOMON (D)<br>```</td>
      <td>0.347826</td>
      <td>0.347826</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-90dv49tw (1 rows)</td>
      <td>268268</td>
      <td>JOHN WAIHEE<br><br>Governor</td>
      <td>JOHN WAIHEE GOVERNOR</td>
      <td>0.428571</td>
      <td>0.095238</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-913n63kj (32 rows)</td>
      <td>198131</td>
      <td>MAURICE SAPIENZA</td>
      <td>MAURICE SAPIENZA</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-913n63kj (32 rows)</td>
      <td>270270</td>
      <td>KEITH KANESHIRO</td>
      <td>KEITH KANESHIRO</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-913n63kj (32 rows)</td>
      <td>327027</td>
      <td>CHARLES MARSLAND</td>
      <td>CHARLES MARSLAND</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-913n63kj (32 rows)</td>
      <td>423023</td>
      <td>RICHARD BORRECA</td>
      <td>RICHARD BORREGA</td>
      <td>0.066667</td>
      <td>0.066667</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-913n63kj (32 rows)</td>
      <td>446013</td>
      <td>MAURICE SAPIENZA</td>
      <td>MAURICE SAPIENZA</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-913n63kj (32 rows)</td>
      <td>537771</td>
      <td>BART FREDO</td>
      <td>```<br>BART FREDO<br>```</td>
      <td>0.800000</td>
      <td>0.800000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-913n63kj (32 rows)</td>
      <td>563130</td>
      <td>KEITH KANESHIRO</td>
      <td>KEITH KANESHIRO</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-913n63kj (32 rows)</td>
      <td>643277</td>
      <td>LYNETTE LO TOM</td>
      <td>LYNETTE LO TOM</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-913n63kj (32 rows)</td>
      <td>654888</td>
      <td>CHARLES MARSLAND</td>
      <td>CHARLES MARSLAND</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-913n63kj (32 rows)</td>
      <td>787387</td>
      <td>MAURICE SAPIENZA</td>
      <td>MAURICE SAPIENZA</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-913n63kj (32 rows)</td>
      <td>805506</td>
      <td>KEITH KANESHIRO</td>
      <td>KEITH KANESHIRO</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-913n63kj (32 rows)</td>
      <td>835135</td>
      <td>CHARLES MARSLAND</td>
      <td>```<br>CHARLES MARSLAND<br>```</td>
      <td>0.500000</td>
      <td>0.500000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-913n63kj (32 rows)</td>
      <td>879513</td>
      <td>RICHARD BORRECA</td>
      <td>RICHARD BORREGA</td>
      <td>0.066667</td>
      <td>0.066667</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-913n63kj (32 rows)</td>
      <td>899132</td>
      <td>KEITH KANESHIRO</td>
      <td>KEITH KANESHIRO</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-913n63kj (32 rows)</td>
      <td>971004</td>
      <td>BART FREDO</td>
      <td>```<br>BART FREDO<br>```</td>
      <td>0.800000</td>
      <td>0.800000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-913n63kj (32 rows)</td>
      <td>998031</td>
      <td>CHARLES MARSLAND</td>
      <td>```<br>CHARLES MARSLAND<br>```</td>
      <td>0.500000</td>
      <td>0.500000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-913n63kj (32 rows)</td>
      <td>1084885</td>
      <td>LYNETTE LO TOM</td>
      <td>LYNETTE LO TOM</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-913n63kj (32 rows)</td>
      <td>1098532</td>
      <td>MAURICE SAPIENZA</td>
      <td>MAURICE SAPIENZA</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-913n63kj (32 rows)</td>
      <td>1215649</td>
      <td>CHARLES MARSLAND</td>
      <td>```<br>CHARLES MARSLAND<br>```</td>
      <td>0.500000</td>
      <td>0.500000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-913n63kj (32 rows)</td>
      <td>1251151</td>
      <td>MAURICE SAPIENZA</td>
      <td>MAURICE SAPIENZA</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-913n63kj (32 rows)</td>
      <td>1291391</td>
      <td>RICHARD BORRECA</td>
      <td>RICHARD BORREGA</td>
      <td>0.066667</td>
      <td>0.066667</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-913n63kj (32 rows)</td>
      <td>1409276</td>
      <td>BART FREDO</td>
      <td>```<br>BART FREDO<br>```</td>
      <td>0.800000</td>
      <td>0.800000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-913n63kj (32 rows)</td>
      <td>1475142</td>
      <td>LYNETTE LO TOM</td>
      <td>LYNETTE LO TOM</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-913n63kj (32 rows)</td>
      <td>1574641</td>
      <td>CHARLES MARSLAND</td>
      <td>CHARLES MARSLAND</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-913n63kj (32 rows)</td>
      <td>1611144</td>
      <td>MAURICE SAPIENZA</td>
      <td>MAURICE SAPIENZA</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-913n63kj (32 rows)</td>
      <td>2274408</td>
      <td>MAURICE SAPIENZA</td>
      <td>MAURICE SAPIENZA</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-913n63kj (32 rows)</td>
      <td>2587888</td>
      <td>KEITH KANESHIRO</td>
      <td>KEITH KANESHIRO</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-913n63kj (32 rows)</td>
      <td>2884384</td>
      <td>CHARLES MARSLAND</td>
      <td>```<br>CHARLES MARSLAND<br>```</td>
      <td>0.500000</td>
      <td>0.500000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-913n63kj (32 rows)</td>
      <td>3202135</td>
      <td>CHARLES MARSLAND</td>
      <td>CHARLES MARSLAND</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-913n63kj (32 rows)</td>
      <td>3273273</td>
      <td>KEITH KANESHIRO</td>
      <td>KEITH KANESHIRO</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-913n63kj (32 rows)</td>
      <td>3333901</td>
      <td>MAURICE SAPIENZA</td>
      <td>MAURICE SAPIENZA</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-913n63kj (32 rows)</td>
      <td>3400501</td>
      <td>LESLIE WILCOX<br><br>Hawaii Public<br><br>Television</td>
      <td>```<br>LESLIE WILCOX HAWAII PUBLIC TELEVISION<br>```</td>
      <td>0.775000</td>
      <td>0.300000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-91sf7w98 (2 rows)</td>
      <td>648515</td>
      <td>RICHARD WONG<br><br>SENATE PRESIDENT</td>
      <td>RICHARD WONG<br>SENATE PRESIDENT</td>
      <td>0.033333</td>
      <td>0.033333</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-91sf7w98 (2 rows)</td>
      <td>1214014</td>
      <td>WILLIAM RICHARDSON<br><br>CHIEF JUSTICE</td>
      <td>WILLIAM RICHARDSON<br>CHIEF JUSTICE</td>
      <td>0.030303</td>
      <td>0.030303</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-93gxdbd6 (9 rows)</td>
      <td>99132</td>
      <td>LYNETTE LO TOM<br><br>Capitol Spotlight</td>
      <td>LYNETTE LO TOM<br>CAPITOL SPOTLIGHT</td>
      <td>0.454545</td>
      <td>0.030303</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-93gxdbd6 (9 rows)</td>
      <td>142776</td>
      <td>JOHN WAIHEE<br><br>Governor</td>
      <td>JOHN WAIHEE<br>GOVERNOR</td>
      <td>0.380952</td>
      <td>0.047619</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-93gxdbd6 (9 rows)</td>
      <td>339406</td>
      <td>JOHN LEWIN<br><br>Dir., Dept. of Health</td>
      <td>JOHN LEWIN<br>DIR., DEPT. OF HEALTH</td>
      <td>0.393939</td>
      <td>0.030303</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-93gxdbd6 (9 rows)</td>
      <td>476777</td>
      <td>ILIMA PIIANAIA<br><br>Chair<br><br>Hawaiian Homes Commission</td>
      <td>ILIMA PIANIA<br>Chair<br>Hawaiian Homes Commission</td>
      <td>0.083333</td>
      <td>0.083333</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-93gxdbd6 (9 rows)</td>
      <td>618385</td>
      <td>CHARLES TOGUCHI<br><br>Supt., Dept. of Education</td>
      <td>CHARLES TOGUCHI<br>SUPT., DEPT. OF EDUCATION</td>
      <td>0.404762</td>
      <td>0.023810</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-93gxdbd6 (9 rows)</td>
      <td>1086253</td>
      <td>ALBERT SIMONE<br><br>President<br><br>University of Hawaii</td>
      <td>ALBERT SIMONE<br>PRESIDENT<br>UNIVERSITY OF HAWAII</td>
      <td>0.565217</td>
      <td>0.043478</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-93gxdbd6 (9 rows)</td>
      <td>1469136</td>
      <td>ARNOLD MORGADO<br><br>Chair, Honolulu City Council</td>
      <td>ARNOLD MORGADO<br>Chair, Honolulu City Council</td>
      <td>0.022727</td>
      <td>0.022727</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-93gxdbd6 (9 rows)</td>
      <td>1576143</td>
      <td>WILLIAM PATY<br><br>Chair, Dept. of Land &<br><br>Natural Resources</td>
      <td>WILLIAM PATY<br>Chair, Dept. of Land & Natural Resources</td>
      <td>0.054545</td>
      <td>0.054545</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-93gxdbd6 (9 rows)</td>
      <td>1639273</td>
      <td>SENATOR MARY GEORGE<br><br>Minority Leader</td>
      <td>SENATOR MARY GEORGE<br>MINORITY LEADER</td>
      <td>0.361111</td>
      <td>0.027778</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-93gxdbgn (22 rows)</td>
      <td>106907</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Edition</td>
      <td>LYNETTE LO TOM HAWAII EDITION</td>
      <td>0.433333</td>
      <td>0.066667</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-93gxdbgn (22 rows)</td>
      <td>150751</td>
      <td>LT. GOV. BEN CAYETANO (D)</td>
      <td>LT. GOV. BEN CAEYETANO (D)</td>
      <td>0.040000</td>
      <td>0.040000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-93gxdbgn (22 rows)</td>
      <td>155522</td>
      <td>GARY GILL (D)<br><br>Honolulu City Council Member</td>
      <td>GARY GILL (D)<br>HONOLULU CITY COUNCIL MEMBER</td>
      <td>0.511628</td>
      <td>0.023256</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-93gxdbgn (22 rows)</td>
      <td>175509</td>
      <td>LT. GOV. BEN CAYETANO (D)</td>
      <td>LT. GOV. BEN CAEYETANO (D)</td>
      <td>0.040000</td>
      <td>0.040000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-93gxdbgn (22 rows)</td>
      <td>199399</td>
      <td>REP. FRED HEMMINGS (R)<br><br>Republican Candidate<br><br>for Governor</td>
      <td>REP. FRED HEMMINGS (R)<br>Republican Candidate for Governor</td>
      <td>0.051724</td>
      <td>0.051724</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-93gxdbgn (22 rows)</td>
      <td>228896</td>
      <td>GARY GILL (D)<br><br>Honolulu City Council Member</td>
      <td>GARY GILL (D)<br>HONOLULU CITY COUNCIL MEMBER</td>
      <td>0.511628</td>
      <td>0.023256</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-93gxdbgn (22 rows)</td>
      <td>251652</td>
      <td>KELLY DEAN<br><br>Hawaii Public Television</td>
      <td>KELLY DEAN<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.555556</td>
      <td>0.027778</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-93gxdbgn (22 rows)</td>
      <td>265265</td>
      <td>D. G. "ANDY" ANDERSON<br><br>Republican Party Chairman</td>
      <td>D.G. "ANDY" ANDERSON<br>REPUBLICAN PARTY CHAIRMAN</td>
      <td>0.458333</td>
      <td>0.041667</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-93gxdbgn (22 rows)</td>
      <td>304771</td>
      <td>JOHN HENRY FELIX (R)<br><br>Honolulu City Council Member</td>
      <td>JOHN HENRY FELIX (R)<br>HONOLULU CITY COUNCIL MEMBER</td>
      <td>0.440000</td>
      <td>0.020000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-93gxdbgn (22 rows)</td>
      <td>315382</td>
      <td>REP. FRED HEMMINGS (R)<br><br>Republican Candidate<br><br>for Governor</td>
      <td>REP. FRED HEMINGS (R)<br>REPUBLICAN CANDIDATE FOR GOVERNOR</td>
      <td>0.534483</td>
      <td>0.068966</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-93gxdbgn (22 rows)</td>
      <td>361528</td>
      <td>GOV. JOHN WAIHEE (D)</td>
      <td>```<br>GOV. JOHN WAIHEE (D)<br>```</td>
      <td>0.400000</td>
      <td>0.400000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-93gxdbgn (22 rows)</td>
      <td>401268</td>
      <td>ARNOLD MORGADO (D)<br><br>Honolulu City Council Chair</td>
      <td>ARNOLD MORGADO (D)<br>HONOLULU CITY COUNCIL CHAIR</td>
      <td>0.446809</td>
      <td>0.021277</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-93gxdbgn (22 rows)</td>
      <td>429630</td>
      <td>KELLY DEAN<br><br>Hawaii Public Television</td>
      <td>KELLY DEAN<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.555556</td>
      <td>0.027778</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-93gxdbgn (22 rows)</td>
      <td>447014</td>
      <td>JOHN HENRY FELIX (R)<br><br>Honolulu City Council Member</td>
      <td>JOHN HENRY FELIX (R)<br>HONOLULU CITY COUNCIL MEMBER</td>
      <td>0.440000</td>
      <td>0.020000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-93gxdbgn (22 rows)</td>
      <td>453387</td>
      <td>ARNOLD MORGADO (D)<br><br>Honolulu City Council Chair</td>
      <td>ARNOLD MORGADO (D)<br>HONOLULU CITY COUNCIL CHAIR</td>
      <td>0.446809</td>
      <td>0.021277</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-93gxdbgn (22 rows)</td>
      <td>501134</td>
      <td>GOV. JOHN WAIHEE (D)</td>
      <td>```<br>GOV. JOHN WAIHEE (D)<br>```</td>
      <td>0.400000</td>
      <td>0.400000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-93gxdbgn (22 rows)</td>
      <td>520387</td>
      <td>FRANK F. FASI (R)<br><br>Honolulu Mayor</td>
      <td>FRANK F. FASI (R)<br>HONOLULU MAYOR</td>
      <td>0.363636</td>
      <td>0.030303</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-93gxdbgn (22 rows)</td>
      <td>1133767</td>
      <td>JIM BREWER<br><br>LEEDA Organization</td>
      <td>JIM BREWER<br>LEEDA ORGANIZATION</td>
      <td>0.400000</td>
      <td>0.033333</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-93gxdbgn (22 rows)</td>
      <td>1230531</td>
      <td>JERRY BURRIS<br><br>Honolulu Advertiser</td>
      <td>JERRY BURRIS<br>HONOLULU ADVERTISER</td>
      <td>0.515152</td>
      <td>0.030303</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-93gxdbgn (22 rows)</td>
      <td>1245779</td>
      <td>RICHARD BORRECA<br><br>Honolulu Star-Bulletin</td>
      <td>RICHARD BORREGA<br>HONOLU STAR-BULLETIN</td>
      <td>0.487179</td>
      <td>0.102564</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-93gxdbgn (22 rows)</td>
      <td>1436136</td>
      <td>JERRY BURRIS<br><br>Honolulu Advertiser</td>
      <td>JERRY BURRIS<br>HONOLULU ADVERTISER</td>
      <td>0.515152</td>
      <td>0.030303</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-93gxdbgn (22 rows)</td>
      <td>1512279</td>
      <td>RICHARD BORRECA<br><br>Honolulu Star-Bulletin</td>
      <td>RICHARD BORREGA<br>HONOLU STAR-BULLETIN</td>
      <td>0.487179</td>
      <td>0.102564</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-956djsw1 (31 rows)</td>
      <td>148148</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Edition</td>
      <td>LYNETTE LO TOM HAWAII EDITION</td>
      <td>0.433333</td>
      <td>0.066667</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-956djsw1 (31 rows)</td>
      <td>195262</td>
      <td>HENRY FOLEY, Ph.D.<br><br>State Deputy Health Director</td>
      <td>HENRY FOLEY, PH.D.<br>STATE DEPARTMENT HEALTH DIRECTOR</td>
      <td>0.562500</td>
      <td>0.145833</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-956djsw1 (31 rows)</td>
      <td>255756</td>
      <td>MARK DILLEN STITHAM, M.D.<br><br>President, Hawaii<br><br>Psychiatric Society</td>
      <td>MARK DILLEN<br>STITHAM, M.D.<br>PRESIDENT, HAWAII PSYCHIATRIC SOCIETY</td>
      <td>0.507692</td>
      <td>0.061538</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-956djsw1 (31 rows)</td>
      <td>288889</td>
      <td>HENRY FOLEY, Ph.D.<br><br>State Deputy Health Director</td>
      <td>HENRY FOLEY, PH.D.<br>STATE DEPUTY HEALTH DIRECTOR</td>
      <td>0.479167</td>
      <td>0.020833</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-956djsw1 (31 rows)</td>
      <td>318385</td>
      <td>MARK DILLEN STITHAM, M.D.<br><br>President, Hawaii<br><br>Psychiatric Society</td>
      <td>MARK DILLEN<br>STITHAM, M.D.<br>PRESIDENT, HAWAII PSYCHIATRIC SOCIETY</td>
      <td>0.507692</td>
      <td>0.061538</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-956djsw1 (31 rows)</td>
      <td>350017</td>
      <td>KELLY DEAN<br><br>Hawaii Public Television</td>
      <td>KELLY DEAN<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.555556</td>
      <td>0.027778</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-956djsw1 (31 rows)</td>
      <td>362629</td>
      <td>PETER SYBINSKY, Ph.D.<br><br>State Deputy Health Director</td>
      <td>```<br>PETER SYBINSKY, PH.D.<br>STATE DEPARTY HEALTH DIRECTOR<br>```</td>
      <td>0.627451</td>
      <td>0.215686</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-956djsw1 (31 rows)</td>
      <td>388255</td>
      <td>REP. MICHAEL LIU (R)<br><br>House Minority Leader</td>
      <td>REP. MICHAEL LIU (R)<br>HOUSE MINORITY LEADER</td>
      <td>0.395349</td>
      <td>0.023256</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-956djsw1 (31 rows)</td>
      <td>452386</td>
      <td>JOHN HENRY FELIX (R)<br><br>City Council Member</td>
      <td>JOHN HENRY FELIX (R)<br>CITY COUNCIL MEMBER</td>
      <td>0.365854</td>
      <td>0.024390</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-956djsw1 (31 rows)</td>
      <td>488655</td>
      <td>JOHN LEWIN, MD<br><br>Director State Dept. of Health</td>
      <td>JOHN LEWIN, MD<br>DIRECTOR STATE DEPT. OF HEALTH</td>
      <td>0.478261</td>
      <td>0.021739</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-956djsw1 (31 rows)</td>
      <td>531765</td>
      <td>AH QUON McELRATH<br><br>Welfare Advocate</td>
      <td>AH QUON MCELRATH<br>WELFARE ADVOCATE</td>
      <td>0.441176</td>
      <td>0.029412</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-956djsw1 (31 rows)</td>
      <td>559626</td>
      <td>JOHN LEWIN, MD<br><br>Director State Dept. of Health</td>
      <td>JOHN LEWIN, MD<br>DIRECTOR STATE DEPT. OF HEALTH</td>
      <td>0.478261</td>
      <td>0.021739</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-956djsw1 (31 rows)</td>
      <td>620654</td>
      <td>AH QUON McELRATH<br><br>Welfare Advocate</td>
      <td>AH QUON MCELRATH<br>WELFARE ADVOCATE</td>
      <td>0.441176</td>
      <td>0.029412</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-956djsw1 (31 rows)</td>
      <td>719887</td>
      <td>AH QUON McELRATH<br><br>Welfare Advocate</td>
      <td>AH QUON MCELRATH<br>WELFARE ADVOCATE</td>
      <td>0.441176</td>
      <td>0.029412</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-956djsw1 (31 rows)</td>
      <td>766767</td>
      <td>JOHN LEWIN, MD<br><br>Director State Dept. of Health</td>
      <td>JOHN LEWIN, MD<br>DIRECTOR STATE DEPT. OF HEALTH</td>
      <td>0.478261</td>
      <td>0.021739</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-956djsw1 (31 rows)</td>
      <td>985018</td>
      <td>CHRIS JONES<br><br>Aloha Greens Co-chairman</td>
      <td>CHRIS JONES<br>ALOHA GREENS GO-CHAIRMAN</td>
      <td>0.540541</td>
      <td>0.054054</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-956djsw1 (31 rows)</td>
      <td>1042876</td>
      <td>ALAN BURDICK<br><br>Attorney</td>
      <td>```<br>ALAN BURDICK ATTORNEY<br>```</td>
      <td>0.772727</td>
      <td>0.454545</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-956djsw1 (31 rows)</td>
      <td>1096530</td>
      <td>DAN BOYLAN<br><br>Political Analyst</td>
      <td>DAN BOYLAN<br>POLITICAL ANALYST</td>
      <td>0.517241</td>
      <td>0.034483</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-956djsw1 (31 rows)</td>
      <td>1189523</td>
      <td>MARK ALEXANDER<br><br>Supports Convention Center</td>
      <td>MARK ALEXANDER<br>SUPPORTS CONVENTION CENTER</td>
      <td>0.523810</td>
      <td>0.023810</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-956djsw1 (31 rows)</td>
      <td>1194895</td>
      <td>DEBRA WEISS CAGLE<br><br>Opposes Convention Center</td>
      <td>DEBRA WEISS CAGLE<br>OPPOSES CONVENTION CENTER</td>
      <td>0.477273</td>
      <td>0.022727</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-956djsw1 (31 rows)</td>
      <td>1204004</td>
      <td>VIVIAN GORDON<br><br>Opposes Convention Center</td>
      <td>VIVIAN GORDON<br>OPPOSES CONVENTION CENTER</td>
      <td>0.525000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-956djsw1 (31 rows)</td>
      <td>1209510</td>
      <td>ALAN GODA<br><br>First Development</td>
      <td>```<br>ALAN GODA<br>FIRST DEVELOPMENT<br>```</td>
      <td>0.821429</td>
      <td>0.321429</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-956djsw1 (31 rows)</td>
      <td>1230898</td>
      <td>FRANK FASI (R)<br><br>Honolulu Mayor</td>
      <td>FRANK FASI (R)<br>HONOLULU MAYOR</td>
      <td>0.400000</td>
      <td>0.033333</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-956djsw1 (31 rows)</td>
      <td>1243143</td>
      <td>KELLY DEAN<br><br>Hawaii Public Television</td>
      <td>KELLY DEAN<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.555556</td>
      <td>0.027778</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-956djsw1 (31 rows)</td>
      <td>1255656</td>
      <td>CHARLES BAUM<br><br>Neighbors of the Ala Wai</td>
      <td>CHARLES BAUM<br>NEIGHBORS OF THE ALA WAI</td>
      <td>0.473684</td>
      <td>0.026316</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-956djsw1 (31 rows)</td>
      <td>1316283</td>
      <td>LEIGH-WAI DOO (D)<br><br>City Council Member</td>
      <td>LEIGH-WAI DOO (D)<br>CITY COUNCIL MEMBER</td>
      <td>0.394737</td>
      <td>0.026316</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-956djsw1 (31 rows)</td>
      <td>1333901</td>
      <td>ALAN GODA<br><br>First Development</td>
      <td>```<br>ALAN GODA<br>FIRST DEVELOPMENT<br>```</td>
      <td>0.821429</td>
      <td>0.321429</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-956djsw1 (31 rows)</td>
      <td>1361395</td>
      <td>JERRY BURRIS<br><br>Honolulu Advertiser</td>
      <td>JERRY BURRIS<br>HONOLULU ADVERTISER</td>
      <td>0.515152</td>
      <td>0.030303</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-956djsw1 (31 rows)</td>
      <td>1395262</td>
      <td>RICHARD BORRECA<br><br>Honolulu Star-Bulletin</td>
      <td>RICHARD BORRECA<br>HONOLU STAR-BULLETIN</td>
      <td>0.461538</td>
      <td>0.076923</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-956djsw1 (31 rows)</td>
      <td>1469636</td>
      <td>RICHARD BORRECA<br><br>Honolulu Star-Bulletin</td>
      <td>RICHARD BORREGA<br>HONOLU STAR-BULLETIN</td>
      <td>0.487179</td>
      <td>0.102564</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-956djsw1 (31 rows)</td>
      <td>1505138</td>
      <td>JERRY BURRIS<br><br>Honolulu Advertiser</td>
      <td>JERRY BURRIS<br>HONOLULU ADVERTISER</td>
      <td>0.515152</td>
      <td>0.030303</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-988gttgb (10 rows)</td>
      <td>103136</td>
      <td>NORMAN MIZUGUCHI<br><br>Senate President</td>
      <td>NORMAN MIZUGUCHI<br>SENATE PRESIDENT</td>
      <td>0.411765</td>
      <td>0.029412</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-988gttgb (10 rows)</td>
      <td>559026</td>
      <td>NORMAN MIZUGUCHI<br><br>Senate President</td>
      <td>NORMAN MIZUGUCHI<br>SENATE PRESIDENT</td>
      <td>0.411765</td>
      <td>0.029412</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-988gttgb (10 rows)</td>
      <td>988522</td>
      <td>NORMAN MIZUGUCHI<br><br>Senate President</td>
      <td>NORMAN MIZUGUCHI<br>SENATE PRESIDENT</td>
      <td>0.411765</td>
      <td>0.029412</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-988gttgb (10 rows)</td>
      <td>1459893</td>
      <td>WHITNEY ANDERSON<br><br>Senate Minority Leader</td>
      <td>WHITNEY ANDERSON<br>SENATE MINORITY LEADER</td>
      <td>0.450000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-988gttgb (10 rows)</td>
      <td>1892392</td>
      <td>WHITNEY ANDERSON<br><br>Senate Minority Leader</td>
      <td>WHITNEY ANDERSON<br>SENATE MINORITY LEADER</td>
      <td>0.450000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-988gttgb (10 rows)</td>
      <td>2480881</td>
      <td>WHITNEY ANDERSON<br><br>Senate Minority Leader</td>
      <td>WHITNEY ANDERSON<br>SENATE MINORITY LEADER</td>
      <td>0.450000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-988gttgb (10 rows)</td>
      <td>2772005</td>
      <td>CALVIN SAY<br><br>Speaker of the House</td>
      <td>CALVIN SAY<br>SPEAKER OF THE HOUSE</td>
      <td>0.500000</td>
      <td>0.031250</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-988gttgb (10 rows)</td>
      <td>3770404</td>
      <td>CALVIN SAY<br><br>Speaker of the House</td>
      <td>CALVIN SAY<br>SPEAKER OF THE HOUSE</td>
      <td>0.500000</td>
      <td>0.031250</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-988gttgb (10 rows)</td>
      <td>4406273</td>
      <td>BARBARA MARUMOTO<br><br>House Minority Leader</td>
      <td>```<br>BARBARA MARUMOOTO<br>HOUSE MINORITY LEADER<br>```</td>
      <td>0.666667</td>
      <td>0.256410</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-988gttgb (10 rows)</td>
      <td>4781281</td>
      <td>BARBARA MARUMOTO<br><br>House Minority Leader</td>
      <td>BARBARA MARUMOOTO<br>HOUSE MINORITY LEADER</td>
      <td>0.461538</td>
      <td>0.051282</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-988gttpp (22 rows)</td>
      <td>81148</td>
      <td>LESLIE WILCOX<br><br>ELECTION LIVE</td>
      <td>LESLIE WILCOX<br>ELECTION LIVE</td>
      <td>0.035714</td>
      <td>0.035714</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-988gttpp (22 rows)</td>
      <td>169269</td>
      <td>PENNY NAKAMURA<br><br>ELECTION LIVE</td>
      <td>PENNY NAKAMURA<br>ELECTION LIVE</td>
      <td>0.034483</td>
      <td>0.034483</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-988gttpp (22 rows)</td>
      <td>189523</td>
      <td>JERRY ROTHSTEIN<br><br>Hapuna Beach Spokesman</td>
      <td>JERRY ROTHSTEIN<br>HAPUA BEACH SPOKESMAN</td>
      <td>0.461538</td>
      <td>0.051282</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-988gttpp (22 rows)</td>
      <td>308375</td>
      <td>WILLIAM MIELCKE<br><br>Vice-President<br><br>Mauna Kea Properties</td>
      <td>WILLIAM MIELCKE<br>VICE-PRESIDENT<br>MAUNA KEA PROPERTIES</td>
      <td>0.528302</td>
      <td>0.037736</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-988gttpp (22 rows)</td>
      <td>321655</td>
      <td>RUDY LEGASPI<br><br>Hawaii County Clerk</td>
      <td>RUDY LEGASPI<br>HAWAII COUNTY CLERK</td>
      <td>0.454545</td>
      <td>0.030303</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-988gttpp (22 rows)</td>
      <td>349650</td>
      <td>JERRY ROTHSTEIN<br><br>Hapuna Beach Spokesman</td>
      <td>JERRY ROTHSTEIN<br>HAUPUNA BEACH SPOKESMAN</td>
      <td>0.487179</td>
      <td>0.051282</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-988gttpp (22 rows)</td>
      <td>423156</td>
      <td>LYNETTE LO TOM<br><br>ELECTION LIVE</td>
      <td>LYNETTE LO TOM<br>ELECTION LIVE</td>
      <td>0.034483</td>
      <td>0.034483</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-988gttpp (22 rows)</td>
      <td>434134</td>
      <td>ANDREW LEVIN (D)</td>
      <td>ANDREW LEVIN (D)</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-988gttpp (22 rows)</td>
      <td>499633</td>
      <td>ROBERT N. HERKES (R)</td>
      <td>ROBERT N. HERKES (R)</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-988gttpp (22 rows)</td>
      <td>606640</td>
      <td>ANDREW LEVIN (D)</td>
      <td>ANDREW LEVIN (D)</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-988gttpp (22 rows)</td>
      <td>712012</td>
      <td>ROBERT N. HERKES (R)</td>
      <td>ROBERT N. HERKES (R)</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-988gttpp (22 rows)</td>
      <td>931265</td>
      <td>SENA GATES (D)<br><br>Former City Council Candidate</td>
      <td>SENA GATES (D)<br>FORMER CITY COUNCIL CANDIDATE</td>
      <td>0.511111</td>
      <td>0.022222</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-988gttpp (22 rows)</td>
      <td>942376</td>
      <td>EILEEN ANDERSON (D)<br><br>Former Honolulu Mayor</td>
      <td>Eileen Anderson (D)<br>Former Honolulu Mayor</td>
      <td>0.309524</td>
      <td>0.023810</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-988gttpp (22 rows)</td>
      <td>986386</td>
      <td>JACKIE YOUNG<br><br>Hawaii Women's<br><br>Political Caucus</td>
      <td>JACKIE YOUNG<br>HAWAII WOMEN'S POLITICAL CAUCUS</td>
      <td>0.565217</td>
      <td>0.065217</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-988gttpp (22 rows)</td>
      <td>1023156</td>
      <td>EILEEN ANDERSON (D)<br><br>Former Honolulu Mayor</td>
      <td>Eileen Anderson (D)<br>Former Honolulu Mayor</td>
      <td>0.309524</td>
      <td>0.023810</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-988gttpp (22 rows)</td>
      <td>1064264</td>
      <td>SENA GATES (D)<br><br>Former City Council Candidate</td>
      <td>SENA GATES (D)<br>FORMER CITY COUNCIL CANDIDATE</td>
      <td>0.511111</td>
      <td>0.022222</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-988gttpp (22 rows)</td>
      <td>1121021</td>
      <td>LILY OKAMOTO (D)<br><br>Former City Council Candidate</td>
      <td>LILY OKAMOTO (D)<br>FORMER CITY COUNCIL CANDIDATE</td>
      <td>0.489362</td>
      <td>0.021277</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-988gttpp (22 rows)</td>
      <td>1149283</td>
      <td>JACKIE YOUNG<br><br>Hawaii Women's<br><br>Political Caucus</td>
      <td>JACKIE YOUNG<br>HAWAII WOMEN'S POLITICAL CAUCUS</td>
      <td>0.565217</td>
      <td>0.065217</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-988gttpp (22 rows)</td>
      <td>1186019</td>
      <td>JUDY SOBIN (D)<br><br>Former City Council Candidate</td>
      <td>```<br>JUDY SOBIN (D)<br>Former City Council Candidate<br>```</td>
      <td>0.200000</td>
      <td>0.200000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-988gttpp (22 rows)</td>
      <td>1262529</td>
      <td>JUDY SOBIN (D)<br><br>Former City Council Candidate</td>
      <td>```<br>JUDY SOBIN (D)<br>Former City Council Candidate<br>```</td>
      <td>0.200000</td>
      <td>0.200000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-988gttpp (22 rows)</td>
      <td>1453253</td>
      <td>BART FREDO<br><br>"Dialog"</td>
      <td>BART FREDO<br>"DIALOG"</td>
      <td>0.300000</td>
      <td>0.050000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-988gttpp (22 rows)</td>
      <td>1644378</td>
      <td>JERRY BURRIS<br><br>Politics Editor<br><br>Honolulu Advertiser</td>
      <td>JERRY BURRIS<br>POLITICS EDITOR<br>HONOLULU ADVERTISER</td>
      <td>0.600000</td>
      <td>0.040000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-99n2zd03 (3 rows)</td>
      <td>199266</td>
      <td>TOM OKAMURA (D)<br><br>House Majority Leader</td>
      <td>```<br>TOM OKAMURA (D) HOUSE MAJORITY LEADER<br>```</td>
      <td>0.684211</td>
      <td>0.263158</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-99n2zd03 (3 rows)</td>
      <td>638005</td>
      <td>QUENTIN KAWANANAKOA (R)<br><br>House Minority Leader</td>
      <td>QUENTIN KAWANAKOA (R)<br>HOUSE MINORITY LEADER</td>
      <td>0.413043</td>
      <td>0.065217</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-99n2zd03 (3 rows)</td>
      <td>866266</td>
      <td>QUENTIN KAWANANAKOA (R)<br><br>House Minority Leader</td>
      <td>QUENTIN KAWANAKOA (R)<br>HOUSE MINORITY LEADER</td>
      <td>0.413043</td>
      <td>0.065217</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>68902</td>
      <td>GOV. JOHN WAIHEE (D)</td>
      <td>```<br>GOV. JOHN WAIHEE (D)<br>```</td>
      <td>0.400000</td>
      <td>0.400000</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>126026</td>
      <td>GOV. JOHN WAIHEE (D)</td>
      <td>```<br>GOV. JOHN WAIHEE (D)<br>```</td>
      <td>0.400000</td>
      <td>0.400000</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>165766</td>
      <td>REP. MIKE CROZIER (D)</td>
      <td>```<br>REP MIKE CROZIER (D)<br>```</td>
      <td>0.428571</td>
      <td>0.428571</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>202503</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>521889</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>552252</td>
      <td>REP. ANDREW LEVIN (D)</td>
      <td>REP ANDREW LEVIN (D)</td>
      <td>0.047619</td>
      <td>0.047619</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>567501</td>
      <td>SEN. PATSY YOUNG (D)</td>
      <td>```<br>SEN. PATSY YOUNG (D)<br>```</td>
      <td>0.400000</td>
      <td>0.400000</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>596029</td>
      <td>REP. WAYNE METCALF (D)</td>
      <td>```<br>REP WAYNE METCALF (D)<br>```</td>
      <td>0.409091</td>
      <td>0.409091</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>614381</td>
      <td>REP. BRIAN TANIGUCHI (D)</td>
      <td>```<br>REP. BRIAN TANIGUCHI (D)<br>```</td>
      <td>0.333333</td>
      <td>0.333333</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>643010</td>
      <td>SEN. ELOISE YAMASHITA-<br><br>TUNGPALAN (D)</td>
      <td>```<br>SEN. ELOISE YAMASHITA- TUNGPALAN (D)<br>```</td>
      <td>0.270270</td>
      <td>0.270270</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>686386</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>741275</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>814515</td>
      <td>REP. FRED HEMMINGS (R)</td>
      <td>```<br>REP. FRED HEMMINGS (R)<br>```</td>
      <td>0.363636</td>
      <td>0.363636</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>857391</td>
      <td>REP. WHITNEY ANDERSON (R)</td>
      <td>```<br>REP WHITNEY ANDERSON (R)<br>```</td>
      <td>0.360000</td>
      <td>0.360000</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>875876</td>
      <td>REP. MIKE O'KIEFFE (R)</td>
      <td>REP MIKE O'KIEFFE (R)</td>
      <td>0.045455</td>
      <td>0.045455</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>917518</td>
      <td>REP. WHITNEY ANDERSON (R)</td>
      <td>```<br>REP WHITNEY ANDERSON (R)<br>```</td>
      <td>0.360000</td>
      <td>0.360000</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>938772</td>
      <td>REP. MIKE O'KIEFFE (R)</td>
      <td>REP MIKE O'KIEFFE (R)</td>
      <td>0.045455</td>
      <td>0.045455</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>973407</td>
      <td>REP. MIKE CROZIER (D)</td>
      <td>REP MIKE CROZIER (D)</td>
      <td>0.047619</td>
      <td>0.047619</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>1015015</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>1073774</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>1096396</td>
      <td>REP. MAZIE HIRONO (D)<br><br>Chair, Consumer Protection<br><br>Committee</td>
      <td>```<br>REP MAZIE HIRONO (D)<br>Chair, Consumer Protection Committee<br>```</td>
      <td>0.200000</td>
      <td>0.200000</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>1121889</td>
      <td>REP. DAVID IGE (D)</td>
      <td>```<br>REP. DAVID IGE (D)<br>```</td>
      <td>0.444444</td>
      <td>0.444444</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>1172906</td>
      <td>REP. MIKE CROZIER (D)</td>
      <td>```<br>REP MIKE CROZIER (D)<br>```</td>
      <td>0.428571</td>
      <td>0.428571</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>1207641</td>
      <td>REP. MAZIE HIRONO (D)<br><br>Chair, Consumer Protection<br><br>Committee</td>
      <td>```<br>REP MAZIE HIRONO (D)<br>Chair, Consumer Protection Committee<br>```</td>
      <td>0.200000</td>
      <td>0.200000</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>1232533</td>
      <td>REP. MIKE CROZIER (D)</td>
      <td>```<br>REP MIKE CROZIER (D)<br>```</td>
      <td>0.428571</td>
      <td>0.428571</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>1262129</td>
      <td>REP. MAZIE HIRONO (D)<br><br>Chair, Consumer Protection<br><br>Committee</td>
      <td>```<br>REP MAZIE HIRONO (D)<br>Chair, Consumer Protection Committee<br>```</td>
      <td>0.200000</td>
      <td>0.200000</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>1296630</td>
      <td>REP. MIKE CROZIER (D)</td>
      <td>```<br>REP MIKE-CROZIER (D)<br>```</td>
      <td>0.476190</td>
      <td>0.476190</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>1312513</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>1366400</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>1388755</td>
      <td>SEN. MAMORU YAMASAKI (D)<br><br>Chair, Ways and Means<br><br>Committee</td>
      <td>SEN. MAMORU YAMASAKI<br>(D) CHAIR, WAYS AND MEANS COMMITTEE</td>
      <td>0.465517</td>
      <td>0.086207</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>1480647</td>
      <td>SEN. MAMORU YAMASAKI (D)<br><br>Chair, Ways and Means<br><br>Committee</td>
      <td>SEN. MAMORU YAMASAKI<br>(D) CHAIR, WAYS AND MEANS COMMITTEE</td>
      <td>0.465517</td>
      <td>0.086207</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>1522890</td>
      <td>SEN. MAMORU YAMASAKI (D)<br><br>Chair, Ways and Means<br><br>Committee</td>
      <td>SEN. MAMORU YAMASAKI<br>(D) CHAIR, WAYS AND MEANS<br>COMMITTEE</td>
      <td>0.448276</td>
      <td>0.068966</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>1540274</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>1598265</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>1622756</td>
      <td>REP. JOSEPH SOUKI (D)<br><br>Chair, House Finance Committee</td>
      <td>```<br>REP JOSEPH SOUKI (D)<br>Chair, House Finance Committee<br>```</td>
      <td>0.188679</td>
      <td>0.188679</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>1669503</td>
      <td>SEN. MAMORU YAMASAKI (D)<br><br>Chair, Senate Ways and Means<br><br>Committee</td>
      <td>SEN. MAMORU YAMASAKI<br>(D) CHAIR, SENATE WAYS AND MEANS COMMITTEE</td>
      <td>0.492308</td>
      <td>0.076923</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>1748515</td>
      <td>REP. JOSEPH SOUKI (D)<br><br>Chair, House Finance Committee</td>
      <td>```<br>REP. JOSEPH SOUKI (D)<br>Chair, House Finance Committee<br>```</td>
      <td>0.169811</td>
      <td>0.169811</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>1778145</td>
      <td>SEN. MAMORU YAMASAKI (D)<br><br>Chair, Senate Ways and Means<br><br>Committee</td>
      <td>SEN. MAMORU YAMASAKI<br>(D) CHAIR, SENATE WAYS AND MEANS COMMITTEE</td>
      <td>0.492308</td>
      <td>0.076923</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>1812779</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>1872773</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>1931265</td>
      <td>SEN. ANN KOBAYASHI (R)</td>
      <td>SEN. ANN KOBAYASHI (R)</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>2012145</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>2073407</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>2096029</td>
      <td>MILILANI TRASK</td>
      <td>MILILANI TRASK</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>2156890</td>
      <td>REP. ANDREW LEVIN (D)<br><br>Chair, Water, Land Use<br><br>Dev., & Hawaiian Affairs Com.</td>
      <td>REP. ANDREW LEVIN<br>(D) CHAIR, WATER, LAND USE<br>DEV, & HAWAIIAN AFFAIRS COM.</td>
      <td>0.460526</td>
      <td>0.065789</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>2220254</td>
      <td>REP. ANDREW LEVIN (D)<br><br>Chair, Water, Land Use<br><br>Dev., & Hawaiian Affairs Com.</td>
      <td>REP ANDREW LEVIN<br>(D) CHAIR, WATER, LAND USE<br>DEV, & HAWAIIAN AFFAIRS COM.</td>
      <td>0.473684</td>
      <td>0.078947</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>2274775</td>
      <td>REP. ANDREW LEVIN (D)<br><br>Chair, Water, Land Use<br><br>Dev., & Hawaiian Affairs Com.</td>
      <td>REP ANDREW LEVIN<br>(D) CHAIR, WATER LAND USE<br>DEV, & HAWAIIAN AFFAIRS COM.</td>
      <td>0.486842</td>
      <td>0.092105</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>2300767</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>2353520</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>2369636</td>
      <td>SEN. MARY-JANE McMURDO (D)<br><br>Chair, Senate Human Services<br><br>Committee</td>
      <td>```<br>SEN. MARY-JANE MCMURDO (D)<br>Chair, Senate Human Services Committee<br>```</td>
      <td>0.179104</td>
      <td>0.164179</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>2413647</td>
      <td>REP. DENNIS ARAKAKI (D)<br><br>Vice Chair, House Human Services<br><br>Committee</td>
      <td>REP. DENNIS ARAKAKI (D)<br>VICE CHAIR, HOUSE HUMAN SERVICES COMMITTEE</td>
      <td>0.485294</td>
      <td>0.044118</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>2488021</td>
      <td>REP. DENNIS ARAKAKI (D)<br><br>Vice Chair, House Human Services<br><br>Committee</td>
      <td>REP. DENNIS ARAKAKI (D)<br>VICE CHAIR, HOUSE HUMAN SERVICES COMMITTEE</td>
      <td>0.485294</td>
      <td>0.044118</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>2531532</td>
      <td>SEN. MARY-JANE McMURDO (D)<br><br>Chair, Senate Human Services<br><br>Committee</td>
      <td>```<br>SEN. MARY-JANE MCMURDO (D)<br>Chair, Senate Human Services Committee<br>```</td>
      <td>0.179104</td>
      <td>0.164179</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>2568402</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>2619887</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>2638639</td>
      <td>REP. ROLAND KOTANI (D)</td>
      <td>```<br>REP. ROLAND KOTANI (D)<br>```</td>
      <td>0.363636</td>
      <td>0.363636</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>2675375</td>
      <td>REP. DWIGHT TAKAMINE (D)<br><br>Chair, House Labor Committee</td>
      <td>```<br>REP DWIGHT TAKAMINE (D)<br>Chair, House Labor Committee<br>```</td>
      <td>0.185185</td>
      <td>0.185185</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>2712880</td>
      <td>REP. ROLAND KOTANI (D)</td>
      <td>```<br>REP. ROLAND KOTANI (D)<br>```</td>
      <td>0.363636</td>
      <td>0.363636</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>2749883</td>
      <td>REP. EMILIO ALCON (D)<br><br>House Vice Speaker</td>
      <td>```<br>RER EMILIO ALCON (D)<br>HOUSE VICE SPEAKER<br>```</td>
      <td>0.585366</td>
      <td>0.268293</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>2781648</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>2840507</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>2897030</td>
      <td>SEN. MALAMA SOLOMON (D)</td>
      <td>```<br>SEN. MALAMA SOLOMON (D)<br>```</td>
      <td>0.347826</td>
      <td>0.347826</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>2917017</td>
      <td>SEN. BERTRAND KOBAYASHI (D)</td>
      <td>```<br>SEN. BERTRANDO KOBAYASHI (D)<br>```</td>
      <td>0.333333</td>
      <td>0.333333</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>2940407</td>
      <td>SEN. MALAMA SOLOMON (D)</td>
      <td>SEN. MALAMA SOLOMON (D)<br>ROBERT N. HERNES</td>
      <td>0.739130</td>
      <td>0.739130</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>2996530</td>
      <td>ROGER ULVELING<br><br>Dir., Dept. of Business & Econ. Dev.</td>
      <td>ROGER ULVELING<br>DIR, DEPT. OF BUSINESS & ECON, DEV.</td>
      <td>0.423077</td>
      <td>0.057692</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>3014648</td>
      <td>BENJAMIN BYON</td>
      <td>BENJAMIN BYON</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>3051518</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>3112779</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>3176376</td>
      <td>WILLIAM WALDEN<br><br>Realtor</td>
      <td>WILLIAM WALDEN<br>REALTOR</td>
      <td>0.304348</td>
      <td>0.043478</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>3212513</td>
      <td>DONNA MERCADO KIM (D)<br><br>Honolulu City Councilmember</td>
      <td>DONNA MERCADO KIM (D)<br>HONOLULU CITY COUNCILMEMBER</td>
      <td>0.460000</td>
      <td>0.020000</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>3244778</td>
      <td>GEMINIANO ARRE, JR.<br><br>Acting Honolulu City Finance<br><br>Director</td>
      <td>GEMINIANO ARERE, JR.<br>Acting Honolulu City Finance Director</td>
      <td>0.067797</td>
      <td>0.067797</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>3287387</td>
      <td>GEMINIANO ARRE, JR.<br><br>Acting Honolulu City Finance<br><br>Director</td>
      <td>GEMINIANO ARERE, JR.<br>Acting Honolulu City Finance Director</td>
      <td>0.067797</td>
      <td>0.067797</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>3324258</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>3375876</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>3398031</td>
      <td>E.M. BUSH<br><br>Hawaii Chamber of Commerce</td>
      <td>E.M. BUSH<br>HAWAII CHAMBER OF COMMERCE</td>
      <td>0.567568</td>
      <td>0.027027</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>3417251</td>
      <td>BEN TOYAMA<br><br>Pearl Harbor Union Rep.</td>
      <td>```<br>BEN TOYOMA<br>PEARL HARBOR UNION REP.<br>```</td>
      <td>0.714286</td>
      <td>0.285714</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>3525392</td>
      <td>HO`OIPO DECAMRA (DECAMBRA)<br><br>American Friends Service Com.</td>
      <td>HO'OIPO DECAMRA (DECAMBRA)<br>AMERICAN FRIENDS SERVICE COM.</td>
      <td>0.403509</td>
      <td>0.035088</td>
    </tr>
    <tr>
      <td>cpb-aacip-2f864418e19 (78 rows)</td>
      <td>3588522</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-46e8446d567 (18 rows)</td>
      <td>73907</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE: LO TOM HAWAII PUBLIC TELEVISION</td>
      <td>0.550000</td>
      <td>0.075000</td>
    </tr>
    <tr>
      <td>cpb-aacip-46e8446d567 (18 rows)</td>
      <td>97130</td>
      <td>Rep. Joseph Souki (D)<br><br>House Finance Chairman</td>
      <td>Rep. Joseph Souki (D)<br>House Finance Chairman</td>
      <td>0.022222</td>
      <td>0.022222</td>
    </tr>
    <tr>
      <td>cpb-aacip-46e8446d567 (18 rows)</td>
      <td>132132</td>
      <td>SEN. ANN KOBAYASHI (D)<br><br>Ways & Means Vice Chairman</td>
      <td>SEN. ANN KOBAYASHI (D)<br>WAYS & MEANS VICE CHAIRMAN</td>
      <td>0.360000</td>
      <td>0.020000</td>
    </tr>
    <tr>
      <td>cpb-aacip-46e8446d567 (18 rows)</td>
      <td>252152</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-46e8446d567 (18 rows)</td>
      <td>375008</td>
      <td>Rep. Rod Tam (D)<br><br>House Education Chairman</td>
      <td>Rep. Rod Tam (D)<br>House Education Chairman</td>
      <td>0.023810</td>
      <td>0.023810</td>
    </tr>
    <tr>
      <td>cpb-aacip-46e8446d567 (18 rows)</td>
      <td>404271</td>
      <td>Rep. David Stegmaier (D)</td>
      <td>Rep. David Stegmaier (D)</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-46e8446d567 (18 rows)</td>
      <td>437638</td>
      <td>Rep. Ed Bybee (D)</td>
      <td>Rep. Ed Bybee (D)</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-46e8446d567 (18 rows)</td>
      <td>453654</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-46e8446d567 (18 rows)</td>
      <td>464264</td>
      <td>Rep. Whitney Anderson (R)</td>
      <td>Rep. Whitney Anderson (R)</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-46e8446d567 (18 rows)</td>
      <td>491525</td>
      <td>Rep. Henry Peters (D0</td>
      <td>Rep. Henry Peters (D)</td>
      <td>0.047619</td>
      <td>0.047619</td>
    </tr>
    <tr>
      <td>cpb-aacip-46e8446d567 (18 rows)</td>
      <td>507274</td>
      <td>Rep. Sam Lee (D)</td>
      <td>Rep. Sam Lee (D)</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-46e8446d567 (18 rows)</td>
      <td>537404</td>
      <td>Rep. David Hagino (D)</td>
      <td>Rep. David Hagino (D)</td>
      <td>0.000000</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-46e8446d567 (18 rows)</td>
      <td>578512</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-46e8446d567 (18 rows)</td>
      <td>680514</td>
      <td>SEN. GERALD HAGINO (D)<br><br>Senate Majority Leader</td>
      <td>SEN. GERALD HAGINO (D)<br>SENATE MAJORITY LEADER</td>
      <td>0.391304</td>
      <td>0.021739</td>
    </tr>
    <tr>
      <td>cpb-aacip-46e8446d567 (18 rows)</td>
      <td>723657</td>
      <td>REP. TOM OKAMURA (D)<br><br>House Majority Leader</td>
      <td>REP. TOM OKAMURA<br>(D) HOUSE MAJORITY LEADER</td>
      <td>0.441860</td>
      <td>0.069767</td>
    </tr>
    <tr>
      <td>cpb-aacip-46e8446d567 (18 rows)</td>
      <td>836503</td>
      <td>REP. TOM OKAMURA (D)<br><br>House Majority Leader</td>
      <td>```<br>REP TOM OKAMURA (D)<br>HOUSE MAJORITY LEADER<br>```</td>
      <td>0.604651</td>
      <td>0.232558</td>
    </tr>
    <tr>
      <td>cpb-aacip-46e8446d567 (18 rows)</td>
      <td>866133</td>
      <td>SEN. GERALD HAGINO (D)<br><br>Senate Majority Leader</td>
      <td>SEN. GERALD HAGINO (D)<br>SENATE MAJORITY LEADER</td>
      <td>0.391304</td>
      <td>0.021739</td>
    </tr>
    <tr>
      <td>cpb-aacip-46e8446d567 (18 rows)</td>
      <td>884151</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-5e99ee61039 (18 rows)</td>
      <td>67401</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-5e99ee61039 (18 rows)</td>
      <td>88755</td>
      <td>REP. MAZIE HIRONO (D)</td>
      <td>```<br>REP MAZIE HIRONO (D)<br>```</td>
      <td>0.428571</td>
      <td>0.428571</td>
    </tr>
    <tr>
      <td>cpb-aacip-5e99ee61039 (18 rows)</td>
      <td>99399</td>
      <td>REP. VIRGINIA ISBELL (D)</td>
      <td>```<br>REP VIRGINIA ISBELL (D)<br>```</td>
      <td>0.375000</td>
      <td>0.375000</td>
    </tr>
    <tr>
      <td>cpb-aacip-5e99ee61039 (18 rows)</td>
      <td>123023</td>
      <td>REP. MAZIE HIRONO (D)</td>
      <td>```<br>REP MAZIE HIRONO (D)<br>```</td>
      <td>0.428571</td>
      <td>0.428571</td>
    </tr>
    <tr>
      <td>cpb-aacip-5e99ee61039 (18 rows)</td>
      <td>157758</td>
      <td>REP. ANNELLE AMARAL (D)</td>
      <td>```<br>REP ANNELLE AMARAL (D)<br>```</td>
      <td>0.391304</td>
      <td>0.391304</td>
    </tr>
    <tr>
      <td>cpb-aacip-5e99ee61039 (18 rows)</td>
      <td>193527</td>
      <td>REP. BARBARA MARUMOTO (R)</td>
      <td>```<br>REP BARBARA MARUMOOTO (R)<br>```</td>
      <td>0.400000</td>
      <td>0.400000</td>
    </tr>
    <tr>
      <td>cpb-aacip-5e99ee61039 (18 rows)</td>
      <td>239506</td>
      <td>REP. CLARICE HASHIMOTO (D)</td>
      <td>```<br>REP CLARICE HASHIMOTO (D)<br>```</td>
      <td>0.346154</td>
      <td>0.346154</td>
    </tr>
    <tr>
      <td>cpb-aacip-5e99ee61039 (18 rows)</td>
      <td>265265</td>
      <td>REP. ROSALYN BAKER (D)</td>
      <td>```<br>REP ROSALYN BAKER (D)<br>```</td>
      <td>0.409091</td>
      <td>0.409091</td>
    </tr>
    <tr>
      <td>cpb-aacip-5e99ee61039 (18 rows)</td>
      <td>299399</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-5e99ee61039 (18 rows)</td>
      <td>618385</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-5e99ee61039 (18 rows)</td>
      <td>628629</td>
      <td>SEN. RON MENOR (D)<br><br>Senate Judiciary, Chairman</td>
      <td>SEN. RON MENOR (D)<br>SENATE JUDICIARY, CHAIRMAN</td>
      <td>0.456522</td>
      <td>0.021739</td>
    </tr>
    <tr>
      <td>cpb-aacip-5e99ee61039 (18 rows)</td>
      <td>663530</td>
      <td>MAJOR DAVID BENSON<br><br>Honolulu Police Dept.</td>
      <td>MAJOR DAVID BENSON<br>HONOLU POLICE DEPT.</td>
      <td>0.390244</td>
      <td>0.073171</td>
    </tr>
    <tr>
      <td>cpb-aacip-5e99ee61039 (18 rows)</td>
      <td>687154</td>
      <td>EARL MATSUOKA<br><br>Chairman, State Offender Project</td>
      <td>EARL MATSUOKA<br>Chairman, Status Offender Project</td>
      <td>0.063830</td>
      <td>0.063830</td>
    </tr>
    <tr>
      <td>cpb-aacip-5e99ee61039 (18 rows)</td>
      <td>727895</td>
      <td>BARBARA YAMASHITA<br><br>Project Director<br><br>Status Offender Project</td>
      <td>BARBARA YAMASHITA<br>Project Director<br>Status Offender Project</td>
      <td>0.033333</td>
      <td>0.033333</td>
    </tr>
    <tr>
      <td>cpb-aacip-5e99ee61039 (18 rows)</td>
      <td>774641</td>
      <td>SERGEANT DAVID DEL ROSARIO<br><br>Honolulu Police Dept.</td>
      <td>SERGEANT DAVID DEL ROSARIO<br>HONOLULU POLICE DEPT.</td>
      <td>0.326531</td>
      <td>0.020408</td>
    </tr>
    <tr>
      <td>cpb-aacip-5e99ee61039 (18 rows)</td>
      <td>789890</td>
      <td>KEITH KANESHIRO<br><br>Honolulu City Prosecutor</td>
      <td>KEITH KANESHIRO<br>HONOLULU CITY PROSECUTOR</td>
      <td>0.487805</td>
      <td>0.024390</td>
    </tr>
    <tr>
      <td>cpb-aacip-5e99ee61039 (18 rows)</td>
      <td>805906</td>
      <td>SEN. RON MENOR (D)<br><br>Senate Judiciary, Chairman</td>
      <td>SEN. RON MENOR (D)<br>SENATE JUDICIARY, CHAIRMAN</td>
      <td>0.456522</td>
      <td>0.021739</td>
    </tr>
    <tr>
      <td>cpb-aacip-5e99ee61039 (18 rows)</td>
      <td>843877</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-c361a8d7683 (5 rows)</td>
      <td>367401</td>
      <td>REP. DWIGHT TAKAMINE (D)<br><br>No. Hilo Hamakua</td>
      <td>```<br>REP DWIGHT TAKAMINE (D)<br>No. Hilo Hamakua<br>```</td>
      <td>0.238095</td>
      <td>0.238095</td>
    </tr>
    <tr>
      <td>cpb-aacip-c361a8d7683 (5 rows)</td>
      <td>416884</td>
      <td>SEN. MIKE McCARTNEY (D)</td>
      <td>SEN. MIKE MCARTNEY (D)</td>
      <td>0.043478</td>
      <td>0.043478</td>
    </tr>
    <tr>
      <td>cpb-aacip-c361a8d7683 (5 rows)</td>
      <td>457157</td>
      <td>REP. FRED HEMMINGS (R)<br><br>House Minority Floor Leader</td>
      <td>```<br>REP FRED HEMINGS (R)<br>House Minority Floor Leader<br>```</td>
      <td>0.215686</td>
      <td>0.215686</td>
    </tr>
    <tr>
      <td>cpb-aacip-c361a8d7683 (5 rows)</td>
      <td>502269</td>
      <td>REP. ROD TAM (D)<br><br>House Education Chairman</td>
      <td>```<br>REP ROD TAM (D)<br>HOUSE EDUCATION CHAIRMAN<br>```</td>
      <td>0.690476</td>
      <td>0.238095</td>
    </tr>
    <tr>
      <td>cpb-aacip-c361a8d7683 (5 rows)</td>
      <td>583150</td>
      <td>LYNETTE LO TOM<br><br>Hawaii Public Television</td>
      <td>LYNETTE LO TOM<br>HAWAII PUBLIC TELEVISION</td>
      <td>0.500000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-0322813n (7 rows)</td>
      <td>270270</td>
      <td>Bobby Bunda<br><br>Senate President</td>
      <td>BOBBY BUNDA<br>SENATE PRESIDENT</td>
      <td>0.758621</td>
      <td>0.034483</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-0322813n (7 rows)</td>
      <td>710878</td>
      <td>David Carey<br><br>President<br><br>Business Roundtable</td>
      <td>DAVID CAREY<br>PRESIDENT<br>BUSINESS ROUNDTABLE</td>
      <td>0.790698</td>
      <td>0.046512</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-0322813n (7 rows)</td>
      <td>1067501</td>
      <td>Myron Thompson<br><br>President<br><br>Hawaiian Homestead Technology, Inc.</td>
      <td>MYRON THOMPSON<br>PRESIDENT<br>HAWAIIAN HOMESTEAD TECHNOLOGY, INC.</td>
      <td>0.758065</td>
      <td>0.032258</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-0322813n (7 rows)</td>
      <td>1253654</td>
      <td>Kaleo Auwae<br><br>Site Manager<br><br>Hawaiian Homestead Technology</td>
      <td>Kaleo Auwae<br>Site Manager<br>Hawaiian Homestead Technology</td>
      <td>0.035714</td>
      <td>0.035714</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-0322813n (7 rows)</td>
      <td>1369636</td>
      <td>Bryce Aisaka<br><br>Iolani School</td>
      <td>Bryce Aisaka<br>Iolani School</td>
      <td>0.037037</td>
      <td>0.037037</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-0322813n (7 rows)</td>
      <td>1384384</td>
      <td>Egen Atkinson<br><br>Iolani School</td>
      <td>EGEN ATKINSON<br>JOLANI SCHOOL</td>
      <td>0.785714</td>
      <td>0.071429</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-0322813n (7 rows)</td>
      <td>1400901</td>
      <td>Dean Ushijima<br><br>Iolani School</td>
      <td>Dean Ushijima<br>Iolani School</td>
      <td>0.035714</td>
      <td>0.035714</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-05fbg826 (5 rows)</td>
      <td>301001</td>
      <td>Jay Chavez<br><br>Captain<br><br>Pride of America</td>
      <td>```<br>JAY CHAVEZ<br>Captain<br>Pride of America<br>```</td>
      <td>0.459459</td>
      <td>0.270270</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-05fbg826 (5 rows)</td>
      <td>376643</td>
      <td>Robert Kritzman<br><br>Executive Vice President<br><br>NCL Hawaii</td>
      <td>ROBERT KRITZMAN<br>EXECUTIVE VICE PRESIDENT<br>NCL HAWAII</td>
      <td>0.716981</td>
      <td>0.037736</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-05fbg826 (5 rows)</td>
      <td>651151</td>
      <td>John Heckathorn<br><br>Writer And Critic</td>
      <td>JOHN HECKATHORN<br>WRITER AND CRITIC</td>
      <td>0.735294</td>
      <td>0.029412</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-05fbg826 (5 rows)</td>
      <td>904505</td>
      <td>Ed Ferguson<br><br>Director<br><br>National Association of Countries</td>
      <td>ED FERGUSON<br>DIRECTOR<br>NATIONAL ASSOCIATION OF COUNTIES</td>
      <td>0.785714</td>
      <td>0.053571</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-05fbg826 (5 rows)</td>
      <td>1198265</td>
      <td>Barbara Gum<br><br>Barnes & Noble</td>
      <td>Barbara Gum<br>Barnes & Noble</td>
      <td>0.037037</td>
      <td>0.037037</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-05s7h4rk (4 rows)</td>
      <td>317885</td>
      <td>Brian Barbata<br><br>Gas Retailer</td>
      <td>BRIAN BARBATA<br>GAS RETAILER</td>
      <td>0.740741</td>
      <td>0.037037</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-05s7h4rk (4 rows)</td>
      <td>753520</td>
      <td>Mike Fassiotto<br><br>Chaminade University</td>
      <td>Mike Fassiotto<br>Chaminade University</td>
      <td>0.027778</td>
      <td>0.027778</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-05s7h4rk (4 rows)</td>
      <td>890157</td>
      <td>Jim Tollefson<br><br>President<br><br>Chamber of Commerce of Hawaii</td>
      <td>JIM TOLLEFSON<br>PRESIDENT<br>CHAMBER OF COMMERCE OF HAWAII</td>
      <td>0.763636</td>
      <td>0.036364</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-05s7h4rk (4 rows)</td>
      <td>1292626</td>
      <td>Jane Sawyer<br><br>SBA Honolulu</td>
      <td>Jane Sawyer<br>SBA Honolulu</td>
      <td>0.040000</td>
      <td>0.040000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-07tmpgw5 (3 rows)</td>
      <td>247014</td>
      <td>Jim Tollefson<br><br>CHAMBER OF COMMERCE OF HAWAII</td>
      <td>JIM TOLLEFSON<br>CHAMBER OF COMMERCE OF HAWAII</td>
      <td>0.250000</td>
      <td>0.022727</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-07tmpgw5 (3 rows)</td>
      <td>632032</td>
      <td>Joe Toy<br><br>CEO<br><br>HOSPITALITY ADVISORS</td>
      <td>JOE TOY<br>CEO<br>HOSPITALITY ADVISORS</td>
      <td>0.176471</td>
      <td>0.058824</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-07tmpgw5 (3 rows)</td>
      <td>1475375</td>
      <td>McKibbin Mist<br><br>GENTRY HOMES</td>
      <td>McKibbin Mist<br>Gentry Homes</td>
      <td>0.370370</td>
      <td>0.037037</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-09j3tzbz (7 rows)</td>
      <td>99900</td>
      <td>Howard Dicus<br><br>PBN Friday</td>
      <td>Howard Dicus<br>PNB FRIDAY</td>
      <td>0.333333</td>
      <td>0.125000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-09j3tzbz (7 rows)</td>
      <td>281515</td>
      <td>Howard Dicus<br><br>PBN Friday</td>
      <td>Howard Dicus<br>PNB FRIDAY</td>
      <td>0.333333</td>
      <td>0.125000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-09j3tzbz (7 rows)</td>
      <td>326260</td>
      <td>GEORGE APPLEGATE<br><br>Big Island Visitors Bureau</td>
      <td>GEORGE APPLÉGATE<br>BIG ISLAND VISITORS BUREAU</td>
      <td>0.477273</td>
      <td>0.045455</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-09j3tzbz (7 rows)</td>
      <td>613647</td>
      <td>NONIE TOLEDO<br><br>GM, Sprint Hawaii</td>
      <td>NONIE TOLEDO<br>GM, SPRINT HAWAII</td>
      <td>0.354839</td>
      <td>0.032258</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-09j3tzbz (7 rows)</td>
      <td>907407</td>
      <td>WALTER DODS<br><br>Chairman, Bancwest Corp.</td>
      <td>Walter Dods<br>Chairman, Bancwest Corp.</td>
      <td>0.243243</td>
      <td>0.027027</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-09j3tzbz (7 rows)</td>
      <td>1181148</td>
      <td>Howard Dicus<br><br>PBN Friday</td>
      <td>HOWARD DICUS<br>PNB FRIDAY</td>
      <td>0.708333</td>
      <td>0.125000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-09j3tzbz (7 rows)</td>
      <td>1196129</td>
      <td>CHERYLLE MORROW<br><br>Hawaii Women's Business Center</td>
      <td>Cheryle Morrow<br>Hawaii Women's Business Center</td>
      <td>0.276596</td>
      <td>0.042553</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-106wwr7x (1 rows)</td>
      <td>186386</td>
      <td>Ryan Lum<br><br>North Shore Cattle Co.</td>
      <td>Ryan Lum<br>North Shore Cattle Co.</td>
      <td>0.031250</td>
      <td>0.031250</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-117m0dnv (3 rows)</td>
      <td>233500</td>
      <td>Eric Gill<br><br>Secretary-Treasurer<br><br>Local 5 of the Unite-Here union</td>
      <td>```<br>ERIC GILL<br>Secretary-Treasurer<br>Local 5 of the Unite-Here Union<br>```</td>
      <td>0.269841</td>
      <td>0.158730</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-117m0dnv (3 rows)</td>
      <td>501768</td>
      <td>Andy Poepoe<br><br>Honolulu District Manager, SBA</td>
      <td>ANDY POEPO<br>HONOLULU DISTRICT MANAGER, SBA</td>
      <td>0.674419</td>
      <td>0.046512</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-117m0dnv (3 rows)</td>
      <td>1250517</td>
      <td>George Kahumoku Jr.<br><br>Musician</td>
      <td>George Kahumoku Jr.<br>Musician</td>
      <td>0.034483</td>
      <td>0.034483</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-13mw6nw6 (3 rows)</td>
      <td>98632</td>
      <td>Howard Dicus<br><br>PBN Friday</td>
      <td>Howard Dicus<br>PNB FRIDAY</td>
      <td>0.333333</td>
      <td>0.125000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-13mw6nw6 (3 rows)</td>
      <td>620020</td>
      <td>Abe Weinstein<br><br>Hawaii Int'l Jazz Festival</td>
      <td>ABE WEINSTEIN<br>HAWAII INT'L JAZZ FESTIVAL</td>
      <td>0.707317</td>
      <td>0.024390</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-13mw6nw6 (3 rows)</td>
      <td>1109276</td>
      <td>Tom Gulick<br><br>Honolulu Symphony</td>
      <td>```<br>TOM GULICK<br>HONOLULU SYMPHONY<br>```</td>
      <td>1.034483</td>
      <td>0.310345</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-15bcc3x8 (4 rows)</td>
      <td>245145</td>
      <td>Ted Liu<br><br>Director<br><br>DBEDT</td>
      <td>TED LIU<br>DIRECTOR<br>DBET</td>
      <td>0.583333</td>
      <td>0.125000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-15bcc3x8 (4 rows)</td>
      <td>640507</td>
      <td>Mark Sasaki<br><br>Big City Diner</td>
      <td>MARK SASAKI<br>BIG CITY DINER</td>
      <td>0.666667</td>
      <td>0.037037</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-15bcc3x8 (4 rows)</td>
      <td>985886</td>
      <td>Badr Idbeis<br><br>Hawaii Medical Center</td>
      <td>BADR IDBEIS<br>HAWAII MEDICAL CENTER</td>
      <td>0.735294</td>
      <td>0.029412</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-15bcc3x8 (4 rows)</td>
      <td>1348649</td>
      <td>Eran Kennedy<br><br>BIA Hawaii</td>
      <td>ERAN KENNEDY<br>BIA HAWAII</td>
      <td>0.625000</td>
      <td>0.041667</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-17crjg75 (4 rows)</td>
      <td>299266</td>
      <td>Gary Siebert<br><br>Hilton Hawaii</td>
      <td>Gary Siebert<br>Hilton Hawai</td>
      <td>0.074074</td>
      <td>0.074074</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-17crjg75 (4 rows)</td>
      <td>579279</td>
      <td>Barbara Stanton<br><br>Executive Director<br><br>AARP Hawaii</td>
      <td>Barbara Stanton<br>Executive Director<br>AARP Hawaii</td>
      <td>0.041667</td>
      <td>0.041667</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-17crjg75 (4 rows)</td>
      <td>902903</td>
      <td>Eric Tom<br><br>CEO<br><br>BBITV</td>
      <td>```<br>ERIC TOM<br>CEO BBTV<br>```</td>
      <td>0.850000</td>
      <td>0.600000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-17crjg75 (4 rows)</td>
      <td>1265532</td>
      <td>Karen Nakamura<br><br>CEO<br><br>Building Industry Association</td>
      <td>KAREN NAKAMURA<br>CEO<br>BUILDING INDUSTRY ASSOCIATION</td>
      <td>0.740000</td>
      <td>0.040000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-182jm7v7 (4 rows)</td>
      <td>231031</td>
      <td>Robbie Alm<br><br>VP, Hawaiian Electric</td>
      <td>ROBBIE ALM<br>VP, HAWAIIAN ELECTRIC</td>
      <td>0.666667</td>
      <td>0.030303</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-182jm7v7 (4 rows)</td>
      <td>625893</td>
      <td>Puakea Nogelmeier<br><br>Hawaiian Translator</td>
      <td>PUAKEA NOGELMEIER<br>HAWAIIAN TRANSLATOR</td>
      <td>0.815789</td>
      <td>0.026316</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-182jm7v7 (4 rows)</td>
      <td>1140641</td>
      <td>Walt Wrzesniewski<br><br>U.S. Coast Guard</td>
      <td>Walt Wrzesniewski<br>U.S. Coast Guard</td>
      <td>0.028571</td>
      <td>0.028571</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-182jm7v7 (4 rows)</td>
      <td>1319520</td>
      <td>Maili Davenport Lum<br><br>Nutcracker Sweet Festival 2006</td>
      <td>Mali Davenport Lum<br>Nutcracker Sweet Festival 2006</td>
      <td>0.039216</td>
      <td>0.039216</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-20sqvcsn (8 rows)</td>
      <td>137504</td>
      <td>RICHARD BORRECA<br><br>Honolulu Star-Bulletin</td>
      <td>RICHARD BORRECA<br>HONOLU STAR-BULLETIN</td>
      <td>0.461538</td>
      <td>0.076923</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-20sqvcsn (8 rows)</td>
      <td>155022</td>
      <td>GREGG TAKAYAMA<br><br>KHON TV-2</td>
      <td>GREGG TAKAYAMA<br>KHON TV2.</td>
      <td>0.120000</td>
      <td>0.120000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-20sqvcsn (8 rows)</td>
      <td>266133</td>
      <td>RICHARD BORRECA<br><br>Honolulu Star-Bulletin</td>
      <td>RICHARD BORRECA<br>HONOLU STAR-BULLETIN</td>
      <td>0.461538</td>
      <td>0.076923</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-20sqvcsn (8 rows)</td>
      <td>402135</td>
      <td>GREGG TAKAYAMA<br><br>KHON TV-2</td>
      <td>GREGG TAKAYAMA<br>KHON TV2</td>
      <td>0.080000</td>
      <td>0.080000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-20sqvcsn (8 rows)</td>
      <td>696530</td>
      <td>RICHARD BORRECA<br><br>Honolulu Star-Bulletin</td>
      <td>RICHARD BORRECA<br>HONOLU STAR-BULLETIN</td>
      <td>0.461538</td>
      <td>0.076923</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-20sqvcsn (8 rows)</td>
      <td>763130</td>
      <td>GREGG TAKAYAMA<br><br>KHON TV-2</td>
      <td>GREGG TAKAYAMA<br>KHONTV2</td>
      <td>0.120000</td>
      <td>0.120000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-20sqvcsn (8 rows)</td>
      <td>1283517</td>
      <td>RICHARD BORRECA<br><br>Honolulu Star-Bulletin</td>
      <td>RICHARD BORRECA<br>HONOLU STAR-BULLETIN</td>
      <td>0.461538</td>
      <td>0.076923</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-20sqvcsn (8 rows)</td>
      <td>1310511</td>
      <td>GREGG TAKAYAMA<br><br>KHON TV-2</td>
      <td>GREGG TAKAYAMA<br>KHON TV2</td>
      <td>0.080000</td>
      <td>0.080000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-21tdz2bj (2 rows)</td>
      <td>547281</td>
      <td>Angela Britten<br><br>Mutual Publishing</td>
      <td>ANGELA BRITTEN<br>MUTUAL PUBLISHING</td>
      <td>0.787879</td>
      <td>0.030303</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-21tdz2bj (2 rows)</td>
      <td>1271405</td>
      <td>Shelley Wilson<br><br>Wilson Home Care</td>
      <td>Shelley Wilson<br>Wilson Home Care</td>
      <td>0.031250</td>
      <td>0.031250</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-2259zz64 (4 rows)</td>
      <td>237137</td>
      <td>Steve Johnson<br><br>Kazi Foods</td>
      <td>STEVE JOHNSON<br>KAZI FOODS</td>
      <td>0.720000</td>
      <td>0.040000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-2259zz64 (4 rows)</td>
      <td>574007</td>
      <td>Virginia Easton Smith<br><br>UH Agricultural Extension Agent</td>
      <td>VIRGINIA EASTON SMITH<br>UH AGRICULTURAL EXTENSION AGENT</td>
      <td>0.740741</td>
      <td>0.018519</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-2259zz64 (4 rows)</td>
      <td>881014</td>
      <td>Mark Gilbert<br><br>VP<br><br>Commercial Data Systems</td>
      <td>MARK GILBERT<br>VP<br>COMMERCIAL DATA SYSTEMS</td>
      <td>0.707317</td>
      <td>0.048780</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-2259zz64 (4 rows)</td>
      <td>1217150</td>
      <td>Jane Sawyer<br><br>SBA of Honolulu</td>
      <td>JANE SAWYER<br>SBA OF HONOLULU</td>
      <td>0.642857</td>
      <td>0.035714</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-22h70v35 (4 rows)</td>
      <td>107774</td>
      <td>Howard Dicus<br><br>EVERYBODY'S BUSINESS</td>
      <td>Howard Dicus<br>Everybody's Business</td>
      <td>0.500000</td>
      <td>0.029412</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-22h70v35 (4 rows)</td>
      <td>242142</td>
      <td>Steve Teruya<br><br>PRESIDENT<br><br>FINANCE FACTORS</td>
      <td>STEVE TERUYA<br>PRESIDENT<br>FINANCE FACTORS</td>
      <td>0.275000</td>
      <td>0.050000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-22h70v35 (4 rows)</td>
      <td>770771</td>
      <td>Rep. Bob Herkes<br><br>HAWAII HOSPITALITY</td>
      <td>Rep. Bob Herkes<br>Hawaii Hospitality</td>
      <td>0.457143</td>
      <td>0.028571</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-22h70v35 (4 rows)</td>
      <td>1324024</td>
      <td>George Mavrothalassitis</td>
      <td>GEORGE MAVROTHALASSITIS</td>
      <td>0.869565</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-23612mxk (5 rows)</td>
      <td>99266</td>
      <td>Howard Dicus<br><br>PBN Friday</td>
      <td>Howard Dicus<br>PNB FRIDAY</td>
      <td>0.333333</td>
      <td>0.125000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-23612mxk (5 rows)</td>
      <td>262896</td>
      <td>Jim Barahal<br><br>President<br><br>Honolulu Marathon</td>
      <td>JIM BARAHAL<br>PRESIDENT HONOLULU MARATHON</td>
      <td>0.804878</td>
      <td>0.073171</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-23612mxk (5 rows)</td>
      <td>628529</td>
      <td>Chuck Sted<br><br>President<br><br>Hawaii Pacific Health</td>
      <td>```<br>CHUCK STED<br>PRESIDENT HAWAII PACIFIC HEALTH<br>```</td>
      <td>0.954545</td>
      <td>0.250000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-23612mxk (5 rows)</td>
      <td>887888</td>
      <td>Lyn Flanigan<br><br>Hawaii State Bar Association</td>
      <td>LYN FLANIGAN<br>HAWAII STATE BAR ASSOCIATION</td>
      <td>0.738095</td>
      <td>0.023810</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-23612mxk (5 rows)</td>
      <td>1082516</td>
      <td>Lynn Wood<br><br>Small Business Regulatory Review Board</td>
      <td>Lynn Wood<br>Small Business Regulatory Review Board</td>
      <td>0.020408</td>
      <td>0.020408</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-24wh7333 (3 rows)</td>
      <td>235903</td>
      <td>Harvey Shapiro<br><br>Honolulu Board of Realtors</td>
      <td>HARVEY SHAPIRO<br>HONOLULU BOARD OF REALTORS</td>
      <td>0.761905</td>
      <td>0.023810</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-24wh7333 (3 rows)</td>
      <td>620153</td>
      <td>Mike Ivens<br><br>MGI Aviation Services</td>
      <td>Mike Ivens<br>MGI Aviation Services</td>
      <td>0.030303</td>
      <td>0.030303</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-24wh7333 (3 rows)</td>
      <td>1291391</td>
      <td>Diane Wicks<br><br>Plantation Home Decor</td>
      <td>Diane Wicks<br>Plantation Home Decor</td>
      <td>0.029412</td>
      <td>0.029412</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-257d801s (12 rows)</td>
      <td>185018</td>
      <td>BOB HOGUE (R)<br><br>State Senate Dist. 24 Candidate<br><br>Kaneohe-Enchanted Lake</td>
      <td>```<br>BOB HOGUE (R)<br>State Senate Dist. 24 Candidate<br>KANEOHE-ENCHANTED LAKE<br>```</td>
      <td>0.385714</td>
      <td>0.142857</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-257d801s (12 rows)</td>
      <td>226527</td>
      <td>SOLOMON NALUA`I (D)<br><br>State Senate Dist. 24 Candidate<br><br>Kaneohe-Enchanted Lake</td>
      <td>SOLOMON NALUA'I (D)<br>State Senate Dist. 24 Candidate<br>KANOHE-ENCHANTED LAKE</td>
      <td>0.263158</td>
      <td>0.052632</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-257d801s (12 rows)</td>
      <td>429129</td>
      <td>BOB HOGUE (R)<br><br>State Senate Dist. 24 Candidate<br><br>Kaneohe-Enchanted Lake</td>
      <td>```<br>BOB HOGUE (R)<br>State Senate Dist. 24 Candidate<br>KANEOHE-ENCHANTED LAKE<br>```</td>
      <td>0.385714</td>
      <td>0.142857</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-257d801s (12 rows)</td>
      <td>440774</td>
      <td>SOLOMON NALUA`I (D)<br><br>State Senate Dist. 24 Candidate<br><br>Kaneohe-Enchanted Lake</td>
      <td>SOLOMON NALUA'I<br>(D)<br>State Senate Dist. 24<br>Candidate<br>KANEOHE-ENCHANTED LAKE</td>
      <td>0.289474</td>
      <td>0.065789</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-257d801s (12 rows)</td>
      <td>707407</td>
      <td>SOLOMON NALUA`I (D)<br><br>State Senate Dist. 24 Candidate<br><br>Kaneohe-Enchanted Lake</td>
      <td>SOLOMON NALUA'I (D)<br>State Senate Dist. 24 Candidate<br>KANEOHE-ENCHANTED LAKE</td>
      <td>0.263158</td>
      <td>0.039474</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-257d801s (12 rows)</td>
      <td>763764</td>
      <td>BOB HOGUE (R)<br><br>State Senate Dist. 24 Candidate<br><br>Kaneohe-Enchanted Lake</td>
      <td>Bob Hogue (R)<br>State Senate Dist. 24 Candidate<br>Kanakone-Enchanted Lake</td>
      <td>0.157143</td>
      <td>0.071429</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-257d801s (12 rows)</td>
      <td>964898</td>
      <td>WILLIAM STONEBRAKER (R)<br><br>State Rep. Dist. 15 Candidate<br><br>Kalama Valley, Hawaii Kai, Portlock</td>
      <td>```<br>WILLIAM STONEBRAKER (R)<br>State Rep., Dist. 15 Candidate<br>Kalanina Valley, Hawaii Kai, Porlock<br>```</td>
      <td>0.164835</td>
      <td>0.164835</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-257d801s (12 rows)</td>
      <td>1027761</td>
      <td>GREG KNUDSEN (D)<br><br>State Rep. Dist. 15 Candidate<br><br>Kalama Valley, Hawaii Kai, Portlock</td>
      <td>GREG KNUDSEN (D)<br>State Rep. Dist. 15 Candidate<br>Kalama Valley, Hawaii Kai, Portlock</td>
      <td>0.023810</td>
      <td>0.023810</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-257d801s (12 rows)</td>
      <td>1276510</td>
      <td>WILLIAM STONEBRAKER (R)<br><br>State Rep. Dist. 15 Candidate<br><br>Kalama Valley, Hawaii Kai, Portlock</td>
      <td>```<br>WILLIAM STONEBRAKER (R)<br>State Rep., Dist. 15 Candidate<br>Kalama Valley, Hawaii Kai, Porthlock<br>```</td>
      <td>0.131868</td>
      <td>0.131868</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-257d801s (12 rows)</td>
      <td>1293260</td>
      <td>GREG KNUDSEN (D)<br><br>State Rep. Dist. 15 Candidate<br><br>Kalama Valley, Hawaii Kai, Portlock</td>
      <td>```<br>GREG KNUDSEN (D)<br>State Rep. Dist. 15 Candidate<br>Kalama Valley, Hawaii Kai, Portlock<br>```</td>
      <td>0.119048</td>
      <td>0.119048</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-257d801s (12 rows)</td>
      <td>1529396</td>
      <td>WILLIAM STONEBRAKER (R)<br><br>State Rep. Dist. 15 Candidate<br><br>Kalama Valley, Hawaii Kai, Portlock</td>
      <td>```<br>WILLIAM STONEBRAKER (R)<br>State Rep. Dist. 15 Candidate<br>Kalama Valley, Hawaii Kai, Portlock<br>```</td>
      <td>0.109890</td>
      <td>0.109890</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-257d801s (12 rows)</td>
      <td>1568902</td>
      <td>GREG KNUDSEN (D)<br><br>State Rep. Dist. 15 Candidate<br><br>Kalama Valley, Hawaii Kai, Portlock</td>
      <td>```<br>GREG KNUDSEN (D)<br>State Rep. Dist. 15 Candidate<br>Kalama Valley, Hawaii Kai, Portlock<br>```</td>
      <td>0.119048</td>
      <td>0.119048</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-257d802h (12 rows)</td>
      <td>189256</td>
      <td>MARK MOSES (R)<br><br>State Rep. Dist. 42 Candidate<br><br>Kunia-Makakilo-Ewo-Village Park-Kapolei-Kunia</td>
      <td>MARK MOSES (R)<br>State Rep., Dist. 42 Candidate<br>Kunia-Makakilo-Ewa-Village Park-Kapolei-Kunia</td>
      <td>0.043478</td>
      <td>0.043478</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-257d802h (12 rows)</td>
      <td>243510</td>
      <td>MAEDA TIMSON (D)<br><br>State Rep. Dist. 42 Candidate<br><br>Kunia-Makakilo-Ewo-Village Park-Kapolei-Kunia</td>
      <td>MAEDA TIMSON (D)<br>State Rep. Dist. 42 Candidate<br>Kunia-Makakilo-Ewa-Village Park-Kapolei-Kunia<br><br>Please note that this transcription is based on the visible content of the chyron graphic in the image provided.</td>
      <td>1.244681</td>
      <td>1.244681</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-257d802h (12 rows)</td>
      <td>453253</td>
      <td>MAEDA TIMSON (D)<br><br>State Rep. Dist. 42 Candidate<br><br>Kunia-Makakilo-Ewo-Village Park-Kapolei-Kunia</td>
      <td>MAEDA TIMSON (DJ)<br>State Rep. Dist. 42 Candidate<br>Kunia-Makakilo-Ewa-Village Park-Kapolei-Kunia</td>
      <td>0.042553</td>
      <td>0.042553</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-257d802h (12 rows)</td>
      <td>533634</td>
      <td>MARK MOSES (R)<br><br>State Rep. Dist. 42 Candidate<br><br>Kunia-Makakilo-Ewo-Village Park-Kapolei-Kunia</td>
      <td>MARK MOSES (R)<br>State Rep. Dist. 42 Candidate<br>Kunia-Makakilo-Ewa-Village Park-Kapolei-Kunia</td>
      <td>0.032609</td>
      <td>0.032609</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-257d802h (12 rows)</td>
      <td>695028</td>
      <td>MARK MOSES (R)<br><br>State Rep. Dist. 42 Candidate<br><br>Kunia-Makakilo-Ewo-Village Park-Kapolei-Kunia</td>
      <td>MARK MOSES (R)<br>State Rep. Dist. 42 Candidate<br>Kunia-Makakilo-Ewa-Village Park-Kapolei-Kunia<br><br>Please note that this transcription is based on the visible content of the chyron graphic in the image provided.</td>
      <td>1.271739</td>
      <td>1.271739</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-257d802h (12 rows)</td>
      <td>708008</td>
      <td>MAEDA TIMSON (D)<br><br>State Rep. Dist. 42 Candidate<br><br>Kunia-Makakilo-Ewo-Village Park-Kapolei-Kunia</td>
      <td>MAEDA TIMSON (D)<br>State Rep. Dist. 42 Candidate<br>Kunia-Makakilo-Ewa-Village Park-Kapolei-Kunia<br><br>Please note that this transcription is based on the visible content of the chyron graphic in the image provided.</td>
      <td>1.244681</td>
      <td>1.244681</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-257d802h (12 rows)</td>
      <td>979513</td>
      <td>CHARLES KONG DJOU (R)<br><br>State Rep. Dist. 47 Candidate<br><br>Kahalu`u-Kane`ohe</td>
      <td>```<br>Charles Kong Djou (R)<br>State Rep. Dist. 47 Candidate<br>Kahalu-Kaneohe<br>```</td>
      <td>0.352113</td>
      <td>0.183099</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-257d802h (12 rows)</td>
      <td>1010511</td>
      <td>IRIS IKEDA CATALANI (D)<br><br>State Rep. Dist. 47 Candidate<br><br>Kahalu`u-Kane`ohe</td>
      <td>IRIS IKEDA CATALANI (D)<br>State Rep. Dist. 47 Candidate<br>Kahalu'u-Kane'ohe</td>
      <td>0.054795</td>
      <td>0.054795</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-257d802h (12 rows)</td>
      <td>1186653</td>
      <td>IRIS IKEDA CATALANI (D)<br><br>State Rep. Dist. 47 Candidate<br><br>Kahalu`u-Kane`ohe</td>
      <td>IRIS IKEDA CATALANI (D)<br>State Rep. Dist. 47 Candidate<br>Kahalu'u-Kane'ohe</td>
      <td>0.054795</td>
      <td>0.054795</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-257d802h (12 rows)</td>
      <td>1269503</td>
      <td>CHARLES KONG DJOU (R)<br><br>State Rep. Dist. 47 Candidate<br><br>Kahalu`u-Kane`ohe</td>
      <td>```<br>Charles Kong Djou (R)<br>State Rep. Dist. 47 Candidate<br>Kahalu-Kaneohe<br>```</td>
      <td>0.352113</td>
      <td>0.183099</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-257d802h (12 rows)</td>
      <td>1592125</td>
      <td>IRIS IKEDA CATALANI (D)<br><br>State Rep. Dist. 47 Candidate<br><br>Kahalu`u-Kane`ohe</td>
      <td>IRIS IKEDA CATALANI (D)<br>State Rep. Dist. 47 Candidate<br>Kahalu'u-Kane'ohe</td>
      <td>0.054795</td>
      <td>0.054795</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-257d802h (12 rows)</td>
      <td>1641141</td>
      <td>CHARLES KONG DJOU (R)<br><br>State Rep. Dist. 47 Candidate<br><br>Kahalu`u-Kane`ohe</td>
      <td>```<br>Charles Kong Djou (R)<br>State Rep. Dist. 47 Candidate<br>Kahaluu-Kaneohe<br>```</td>
      <td>0.338028</td>
      <td>0.169014</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-27mpg72s (13 rows)</td>
      <td>99766</td>
      <td>DAN BOYLAN<br><br>Newsmakers</td>
      <td>DAN BOYLAN<br>NEWSMAKERS</td>
      <td>0.454545</td>
      <td>0.045455</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-27mpg72s (13 rows)</td>
      <td>177778</td>
      <td>SAM AIONA (R)<br><br>State Rep. Dist. 24 Candidate<br><br>Makiki-Tantalus</td>
      <td>SAMAIONA (R)<br>State Rep. Dist. 24 Candidate<br>Makiki-Tantalus</td>
      <td>0.049180</td>
      <td>0.049180</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-27mpg72s (13 rows)</td>
      <td>233033</td>
      <td>BRIAN SCHATZ (D)<br><br>State Rep. Dist. 24 Candidate<br><br>Makiki-Tantalus</td>
      <td>BRIAN SCHATZ (D)<br>State Rep, Dist. 24<br>Candidate<br>Makiki-Tantalus</td>
      <td>0.062500</td>
      <td>0.062500</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-27mpg72s (13 rows)</td>
      <td>440641</td>
      <td>SAM AIONA (R)<br><br>State Rep. Dist. 24 Candidate<br><br>Makiki-Tantalus</td>
      <td>```<br>SAMAIONA (R)<br>State Rep. Dist. 24 Candidate<br>Makiki-Tantulus<br>```</td>
      <td>0.196721</td>
      <td>0.196721</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-27mpg72s (13 rows)</td>
      <td>498532</td>
      <td>BRIAN SCHATZ (D)<br><br>State Rep. Dist. 24 Candidate<br><br>Makiki-Tantalus</td>
      <td>BRIAN SCHATZ (D)<br>State Rep. Dist. 24<br>Candidate<br>Makiki-Tantalus</td>
      <td>0.046875</td>
      <td>0.046875</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-27mpg72s (13 rows)</td>
      <td>701001</td>
      <td>SAM AIONA (R)<br><br>State Rep. Dist. 24 Candidate<br><br>Makiki-Tantalus</td>
      <td>SAM AIONA (R)<br>State Rep. Dist. 24 Candidate<br>Makiki-Tantalus</td>
      <td>0.032787</td>
      <td>0.032787</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-27mpg72s (13 rows)</td>
      <td>791391</td>
      <td>BRIAN SCHATZ (D)<br><br>State Rep. Dist. 24 Candidate<br><br>Makiki-Tantalus</td>
      <td>BRIAN SCHATZ (D)<br>State Rep., Dist. 24<br>Candidate<br>Makiki-Tantalus</td>
      <td>0.062500</td>
      <td>0.062500</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-27mpg72s (13 rows)</td>
      <td>1008876</td>
      <td>BRIAN KANNO (D)<br><br>State Senate Dist. 20 Candidate<br><br>Ewa Beach-Makakilo-Kapolei</td>
      <td>BRIAN KANNO (DJ)<br>State Senate Dist. 20 Candidate<br>Ewa Beach-Makakilo-Kapolei</td>
      <td>0.039474</td>
      <td>0.039474</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-27mpg72s (13 rows)</td>
      <td>1081281</td>
      <td>HENRY MAKINI (R)<br><br>State Senate Dist. 20 Candidate<br><br>Ewa Beach-Makakilo-Kapolei</td>
      <td>HENRY MAKINI (R)<br>State Senate Dist. 20 Candidate<br>Ewa Beach-Makakilo-Kapolei</td>
      <td>0.025974</td>
      <td>0.025974</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-27mpg72s (13 rows)</td>
      <td>1229129</td>
      <td>HENRY MAKINI (R)<br><br>State Senate Dist. 20 Candidate<br><br>Ewa Beach-Makakilo-Kapolei</td>
      <td>HENRY MAKINI (R)<br>State Senate Dist. 20 Candidate<br>Ewa Beach-Makakilo-Kapolei</td>
      <td>0.025974</td>
      <td>0.025974</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-27mpg72s (13 rows)</td>
      <td>1286253</td>
      <td>BRIAN KANNO (D)<br><br>State Senate Dist. 20 Candidate<br><br>Ewa Beach-Makakilo-Kapolei</td>
      <td>BRIAN KANNO (D)<br>State Senate Dist. 20<br>Candidate<br>Ewa Beach-Makakilo-Kapolei</td>
      <td>0.039474</td>
      <td>0.039474</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-27mpg72s (13 rows)</td>
      <td>1418752</td>
      <td>HENRY MAKINI (R)<br><br>State Senate Dist. 20 Candidate<br><br>Ewa Beach-Makakilo-Kapolei</td>
      <td>HENRY MAKINI (R)<br>State Senate Dist. 20<br>Ewa Beach-Makakilo-Napolei</td>
      <td>0.168831</td>
      <td>0.168831</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-27mpg72s (13 rows)</td>
      <td>1525392</td>
      <td>BRIAN KANNO (D)<br><br>State Senate Dist. 20 Candidate<br><br>Ewa Beach-Makakilo-Kapolei</td>
      <td>BRIAN KANNO (D)<br>State Senate Dist. 20 Candidate<br>Ewa Beach-Makakilo-Kapolei</td>
      <td>0.026316</td>
      <td>0.026316</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-27zkh3tm (5 rows)</td>
      <td>96763</td>
      <td>DAN BOYLAN<br><br>Newsmakers</td>
      <td>DAN BOYLAN<br>NEWSMAKERS</td>
      <td>0.454545</td>
      <td>0.045455</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-27zkh3tm (5 rows)</td>
      <td>149016</td>
      <td>WHITNEY ANDERSON (R)<br><br>State Senate Candidate<br><br>District 25 Kailua, Waimanalo</td>
      <td>WHITNEY ANDERSON (R)<br>State Senate Candidate<br>District 25 Kailua, Waimanalo</td>
      <td>0.026667</td>
      <td>0.026667</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-27zkh3tm (5 rows)</td>
      <td>312779</td>
      <td>FRED HEMMINGS (R)<br><br>State Senate Candidate<br><br>District 25 Kailua, Waimanalo</td>
      <td>FRED HEMMINGS (R)<br>State Senate Candidate<br>District 25 Kailua, Waimanalo</td>
      <td>0.027778</td>
      <td>0.027778</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-27zkh3tm (5 rows)</td>
      <td>933767</td>
      <td>ALEX SONSON (D)<br><br>State Rep. Candidate<br><br>District 36 Pearl City, Waipahu</td>
      <td>ALEX SONSON (D)<br>State Rep.<br>Candidate<br>District 36<br>Pearl City, Waipahu</td>
      <td>0.057143</td>
      <td>0.057143</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-27zkh3tm (5 rows)</td>
      <td>985652</td>
      <td>ROY TAKUMI (D)<br><br>State Rep. Candidate<br><br>District 36 Pearl City, Waipahu</td>
      <td>ROY TAKUMI (D)<br>State Rep. Candidate<br>District 36 Pearl City, Waipahu</td>
      <td>0.028986</td>
      <td>0.028986</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-30bvqbsq (37 rows)</td>
      <td>200501</td>
      <td>DENISE MATSUMOTO<br><br>Honolulu-Board of Education<br><br>Candidate</td>
      <td>DENISE MATSUMOTO<br>HONOLULU-BOARD OF EDUCATION<br>CANDIDATES</td>
      <td>0.571429</td>
      <td>0.053571</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-30bvqbsq (37 rows)</td>
      <td>303270</td>
      <td>MALCOLM KIRKPATRICK<br><br>Honolulu-Board of Education<br><br>Candidate</td>
      <td>MALCOLM KIRKPATRICK<br>HONOLULU-BOARD OF EDUCATION<br>CANDIDATE</td>
      <td>0.525424</td>
      <td>0.033898</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-30bvqbsq (37 rows)</td>
      <td>443143</td>
      <td>DENISE MATSUMOTO<br><br>Honolulu-Board of Education<br><br>Candidate</td>
      <td>DENISE MATSUMOTO<br>HONOLULU-BOARD OF EDUCATION<br>CANDIDATE</td>
      <td>0.553571</td>
      <td>0.035714</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-30bvqbsq (37 rows)</td>
      <td>526126</td>
      <td>MALCOLM KIRKPATRICK<br><br>Honolulu-Board of Education<br><br>Candidate</td>
      <td>MALCOLM KIRKPATRICK<br>HONOLULU-BOARD OF EDUCATION<br>CANDIDATE</td>
      <td>0.525424</td>
      <td>0.033898</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-30bvqbsq (37 rows)</td>
      <td>655022</td>
      <td>DENISE MATSUMOTO<br><br>Honolulu-Board of Education<br><br>Candidate</td>
      <td>DENISE MATSUMOTO<br>HONOLULU-BOARD OF EDUCATION<br>CANDIDATE</td>
      <td>0.553571</td>
      <td>0.035714</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-30bvqbsq (37 rows)</td>
      <td>799900</td>
      <td>MALCOLM KIRKPATRICK<br><br>Honolulu-Board of Education<br><br>Candidate</td>
      <td>MALCOLM KIRKPATRICK<br>HONOLULU-BOARD OF EDUCATION<br>CANDIDATE</td>
      <td>0.525424</td>
      <td>0.033898</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-30bvqbsq (37 rows)</td>
      <td>877644</td>
      <td>PAUL G. LeMAHIEU Ph.D<br><br>Superintendent of Education</td>
      <td>PAUL G. LEMAHIEU PH.D.<br>SUPERINTENDENT OF EDUCATION</td>
      <td>0.520000</td>
      <td>0.020000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-30bvqbsq (37 rows)</td>
      <td>1085252</td>
      <td>JACQUELINE HEUPEL<br><br>At-Large-Board of Education<br><br>Candidate</td>
      <td>JACQUELINE HEUPEL<br>AL-LARGE-BOARD OF EDUCATION<br>CANDIDATE</td>
      <td>0.508772</td>
      <td>0.052632</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-30bvqbsq (37 rows)</td>
      <td>1128896</td>
      <td>DONNA IKEDA<br><br>At-Large-Board of Education<br><br>Candidate</td>
      <td>DONNA IKEDE<br>AL-LARGE-BOARD OF EDUCATION CANDIDATE</td>
      <td>0.607843</td>
      <td>0.098039</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-30bvqbsq (37 rows)</td>
      <td>1207908</td>
      <td>GARRETT TOGUCHI<br><br>At-Large-Board of Education<br><br>Candidate</td>
      <td>GARRETT TOGUCHI<br>AL-LARGE-BOARD OF EDUCATION<br>CANDIDATE</td>
      <td>0.527273</td>
      <td>0.054545</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-30bvqbsq (37 rows)</td>
      <td>1254388</td>
      <td>CAROL GABBARD<br><br>At-Large-Board of Education<br><br>Candidate</td>
      <td>CAROL GABBARD<br>At-Large Board of Education Candidate</td>
      <td>0.075472</td>
      <td>0.075472</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-30bvqbsq (37 rows)</td>
      <td>1296530</td>
      <td>RANDALL YEE<br><br>At-Large-Board of Education<br><br>Candidate</td>
      <td>RANDALL YEE<br>AL-LARGE-BOARD OF EDUCATION<br>CANDIDATE</td>
      <td>0.568627</td>
      <td>0.058824</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-30bvqbsq (37 rows)</td>
      <td>1373006</td>
      <td>JACQUELINE HEUPEL<br><br>At-Large-Board of Education<br><br>Candidate</td>
      <td>JACQUELINE HEUPEL<br>AL-LARGE-BOARD OF EDUCATION<br>CANDIDATE</td>
      <td>0.508772</td>
      <td>0.052632</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-30bvqbsq (37 rows)</td>
      <td>1470404</td>
      <td>GARRETT TOGUCHI<br><br>At-Large-Board of Education<br><br>Candidate</td>
      <td>GARRETT TOGUCHI<br>AL-LARGES-BOARD OF EDUCATION<br>CANDIDATE</td>
      <td>0.545455</td>
      <td>0.072727</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-30bvqbsq (37 rows)</td>
      <td>1531765</td>
      <td>CAROL GABBARD<br><br>At-Large-Board of Education<br><br>Candidate</td>
      <td>CAROL GABBARD<br>AT-LARGE-BOARD OF EDUCATION<br>CANDIDATE</td>
      <td>0.547170</td>
      <td>0.037736</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-30bvqbsq (37 rows)</td>
      <td>1587654</td>
      <td>DONNA IKEDA<br><br>At-Large-Board of Education<br><br>Candidate</td>
      <td>DONNA IKEDE<br>AL-LARGE-BOARD OF EDUCATION CANDIDATE</td>
      <td>0.607843</td>
      <td>0.098039</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-30bvqbsq (37 rows)</td>
      <td>1722523</td>
      <td>GARRETT TOGUCHI<br><br>At-Large-Board of Education<br><br>Candidate</td>
      <td>GARRETT TOGUCHI<br>AL-LARGE-BOARD OF EDUCATION<br>CANDIDATE</td>
      <td>0.527273</td>
      <td>0.054545</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-30bvqbsq (37 rows)</td>
      <td>1753253</td>
      <td>RANDALL YEE<br><br>At-Large-Board of Education<br><br>Candidate</td>
      <td>RANDALL YEE<br>AL-LARGE-BOARD OF EDUCATION<br>CANDIDATE</td>
      <td>0.568627</td>
      <td>0.058824</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-30bvqbsq (37 rows)</td>
      <td>1814381</td>
      <td>JACQUELINE HEUPEL<br><br>At-Large-Board of Education<br><br>Candidate</td>
      <td>JACQUELINE HEUPEL<br>AL-LARGE-BOARD OF EDUCATION<br>CANDIDATE</td>
      <td>0.508772</td>
      <td>0.052632</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-30bvqbsq (37 rows)</td>
      <td>1864264</td>
      <td>GARRETT TOGUCHI<br><br>At-Large-Board of Education<br><br>Candidate</td>
      <td>GARRETT TOGUCHI<br>AL-LARGE-BOARD OF EDUCATION<br>CANDIDATE</td>
      <td>0.527273</td>
      <td>0.054545</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-30bvqbsq (37 rows)</td>
      <td>2030764</td>
      <td>RANDALL YEE<br><br>At-Large-Board of Education<br><br>Candidate</td>
      <td>RANDALL YEE<br>AL-LARGE-BOARD OF EDUCATION<br>CANDIDATE</td>
      <td>0.568627</td>
      <td>0.058824</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-30bvqbsq (37 rows)</td>
      <td>2107274</td>
      <td>JACQUELINE HEUPEL<br><br>At-Large-Board of Education<br><br>Candidate</td>
      <td>JACQUELINE HEUPEL<br>AL-LARGE-BOARD OF EDUCATION<br>CANDIDATE</td>
      <td>0.508772</td>
      <td>0.052632</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-30bvqbsq (37 rows)</td>
      <td>2204771</td>
      <td>RANDALL YEE<br><br>At-Large-Board of Education<br><br>Candidate</td>
      <td>RANDALL YEE<br>AL-LARGE-BOARD OF EDUCATION<br>CANDIDATE</td>
      <td>0.568627</td>
      <td>0.058824</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-30bvqbsq (37 rows)</td>
      <td>2256390</td>
      <td>DONNA IKEDA<br><br>At-Large-Board of Education<br><br>Candidate</td>
      <td>DONNA IKEDE<br>AL-LARGES-BOARD OF EDUCATION CANDIDATE</td>
      <td>0.627451</td>
      <td>0.117647</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-30bvqbsq (37 rows)</td>
      <td>2336770</td>
      <td>GARRETT TOGUCHI<br><br>At-Large-Board of Education<br><br>Candidate</td>
      <td>GARRETT TOGUECHI<br>AL-LARGE-BOARD OF EDUCATION<br>CANDIDATE</td>
      <td>0.545455</td>
      <td>0.072727</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-30bvqbsq (37 rows)</td>
      <td>2435002</td>
      <td>CAROL GABBARD<br><br>At-Large-Board of Education<br><br>Candidate</td>
      <td>CAROL GABBARD<br>AT-LARGE-BOARD OF EDUCATION<br>CANDIDATE</td>
      <td>0.547170</td>
      <td>0.037736</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-30bvqbsq (37 rows)</td>
      <td>2464398</td>
      <td>GARRETT TOGUCHI<br><br>At-Large-Board of Education<br><br>Candidate</td>
      <td>GARRETT TOGUEHI<br>AL-LARGES-BOARD OF EDUCATION<br>CANDIDATE</td>
      <td>0.563636</td>
      <td>0.090909</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-30bvqbsq (37 rows)</td>
      <td>2580514</td>
      <td>GARRETT TOGUCHI<br><br>At-Large-Board of Education<br><br>Candidate</td>
      <td>GARRETT TOGUCHI<br>AL-LARGE-BOARD OF EDUCATION<br>CANDIDATE</td>
      <td>0.527273</td>
      <td>0.054545</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-30bvqbsq (37 rows)</td>
      <td>2636136</td>
      <td>CAROL GABBARD<br><br>At-Large-Board of Education<br><br>Candidate</td>
      <td>CAROL GABBARD<br>AT-LARGE-BOARD OF EDUCATION<br>CANDIDATE</td>
      <td>0.547170</td>
      <td>0.037736</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-30bvqbsq (37 rows)</td>
      <td>2678779</td>
      <td>DONNA IKEDA<br><br>At-Large-Board of Education<br><br>Candidate</td>
      <td>DONNA IKEDE<br>AL-LARGE-BOARD OF EDUCATION<br>CANDIDATE</td>
      <td>0.588235</td>
      <td>0.078431</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-30bvqbsq (37 rows)</td>
      <td>2724258</td>
      <td>JACQUELINE HEUPEL<br><br>At-Large-Board of Education<br><br>Candidate</td>
      <td>JACQUELINE HEUPEL<br>AL-LARGE-BOARD OF EDUCATION<br>CANDIDATE</td>
      <td>0.508772</td>
      <td>0.052632</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-30bvqbsq (37 rows)</td>
      <td>2829129</td>
      <td>CAROL GABBARD<br><br>At-Large-Board of Education<br><br>Candidate</td>
      <td>CAROL GABBARD<br>AT-LARGE-BOARD OF EDUCATION<br>CANDIDATE</td>
      <td>0.547170</td>
      <td>0.037736</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-30bvqbsq (37 rows)</td>
      <td>2875275</td>
      <td>DONNA IKEDA<br><br>At-Large-Board of Education<br><br>Candidate</td>
      <td>DONNA IKEDE<br>AL-LARGE-BOARD OF EDUCATION CANDIDATE</td>
      <td>0.607843</td>
      <td>0.098039</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-30bvqbsq (37 rows)</td>
      <td>2910377</td>
      <td>RANDALL YEE<br><br>At-Large-Board of Education<br><br>Candidate</td>
      <td>RANDALL YEE<br>AT-LARGE-BOARD OF EDUCATION<br>CANDIDATE</td>
      <td>0.568627</td>
      <td>0.039216</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-30bvqbsq (37 rows)</td>
      <td>3007774</td>
      <td>GARRETT TOGUCHI<br><br>At-Large-Board of Education<br><br>Candidate</td>
      <td>GARRETT TOGUCHI<br>AL-LARGE-BOARD OF EDUCATION<br>CANDIDATE</td>
      <td>0.527273</td>
      <td>0.054545</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-30bvqbsq (37 rows)</td>
      <td>3087754</td>
      <td>PAUL G. LeMAHIEU Ph.D<br><br>Superintendent of Education</td>
      <td>PAUL G. LEMAHIEU PH.D.<br>SUPERINTENDENT OF EDUCATION</td>
      <td>0.520000</td>
      <td>0.020000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-30bvqbsq (37 rows)</td>
      <td>3361628</td>
      <td>MARILYN HARRIS<br><br>Leeward Oahu Board of Education<br><br>Candidate</td>
      <td>MARILYN HARRIS<br>LEEWARD OAHU BOARD OF EDUCATION<br>CANDIDATE</td>
      <td>0.568966</td>
      <td>0.034483</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns4q0 (2 rows)</td>
      <td>97898</td>
      <td>Howard Dicus<br><br>PBN Friday</td>
      <td>Howard Dicus<br>PNB FRIDAY</td>
      <td>0.333333</td>
      <td>0.125000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-311ns4q0 (2 rows)</td>
      <td>1238138</td>
      <td>Vaune Kino<br><br>Aloha Airlines</td>
      <td>VAUNE KINO<br>ALOHA AIRLINES</td>
      <td>0.730769</td>
      <td>0.038462</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-31cjt1d2 (3 rows)</td>
      <td>248382</td>
      <td>Eddie Flores<br><br>CEO<br><br>L&L Hawaiian Barbecue</td>
      <td>EDDIE FLORES<br>CEO<br>L&L HAWAIIAN BARBECUE</td>
      <td>0.625000</td>
      <td>0.050000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-31cjt1d2 (3 rows)</td>
      <td>675142</td>
      <td>Gordon Bruce<br><br>I.T. Director<br><br>City & County of Honolulu</td>
      <td>GORDON BRUCE<br>I.T. DIRECTOR<br>CITY & COUNTY OF HONOLULU</td>
      <td>0.648148</td>
      <td>0.037037</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-31cjt1d2 (3 rows)</td>
      <td>976777</td>
      <td>Carl-Wilhelm Vogel<br><br>Cancer Research Institute of Hawaii</td>
      <td>Carl-Wilhelm Vogel<br>Cancer Research Institute of Hawaii</td>
      <td>0.018182</td>
      <td>0.018182</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-3331zgtf (4 rows)</td>
      <td>91758</td>
      <td>Howard Dicus<br><br>PBN Friday</td>
      <td>Howard Dicus<br>PNB FRIDAY</td>
      <td>0.333333</td>
      <td>0.125000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-3331zgtf (4 rows)</td>
      <td>237137</td>
      <td>Frank Mento<br><br>Kewalo Ocean Activities</td>
      <td>FRANK MENTO<br>KEWALO OCEAN ACTIVITIES</td>
      <td>0.750000</td>
      <td>0.027778</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-3331zgtf (4 rows)</td>
      <td>263764</td>
      <td>Daniel Dinell<br><br>Hawaii Community Development Authority</td>
      <td>DANIEL DINELL<br>HAWAII COMMUNITY DEVELOPMENT AUTHORITY</td>
      <td>0.792453</td>
      <td>0.018868</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-3331zgtf (4 rows)</td>
      <td>1052886</td>
      <td>Roy Sakuma<br><br>Ukulele Festival Founder</td>
      <td>ROY SAKUMA<br>UKULELE FESTIVAL FOUNDER</td>
      <td>0.750000</td>
      <td>0.027778</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-354f4tzn (4 rows)</td>
      <td>104505</td>
      <td>Howard Dicus<br><br>EVERYBODY'S BUSINESS</td>
      <td>Howard Dicus<br>Everybody's Business</td>
      <td>0.500000</td>
      <td>0.029412</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-354f4tzn (4 rows)</td>
      <td>268135</td>
      <td>David Lassner<br><br>I.T. CHIEF<br><br>UNIVERSITY OF HAWAII</td>
      <td>DAVID LASSNER<br>L.T. CHIEF<br>UNIVERSITY OF HAWAII</td>
      <td>0.276596</td>
      <td>0.063830</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-354f4tzn (4 rows)</td>
      <td>739273</td>
      <td>Henry Montgomery<br><br>CEO<br><br>MONTPAC OUTSOURCING</td>
      <td>HENRY MONTGOMERY<br>CEO<br>MONTPAC OUTSOURCING</td>
      <td>0.357143</td>
      <td>0.047619</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-354f4tzn (4 rows)</td>
      <td>1266033</td>
      <td>Jack Tsui<br><br>CLARENCE T.C. CHING FOUNDATION</td>
      <td>JACK TSUI<br>CLARENCE T.C. CHING FOUNDATION</td>
      <td>0.170732</td>
      <td>0.024390</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-36tx99dz (3 rows)</td>
      <td>295529</td>
      <td>Dan Davidson<br><br>AFFORDABLE HOUSING TASK FORCE HEAD</td>
      <td>Dan Davidson<br>AFFORDABLE HOUSING TASK FORCE HEAD</td>
      <td>0.020833</td>
      <td>0.020833</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-36tx99dz (3 rows)</td>
      <td>808008</td>
      <td>Leonard Loventhal<br><br>LOAN MANAGER<br><br>CENTRAL PACIFIC HOME LOANS</td>
      <td>LEONARD LOVENTHAL<br>LOAN MANAGER<br>CENTRAL PACIFIC HOME LOANS</td>
      <td>0.271186</td>
      <td>0.033898</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-36tx99dz (3 rows)</td>
      <td>1300000</td>
      <td>Debbie Parmley<br><br>WAIKOLOA LAND COMPANY</td>
      <td>DEBORAH PARMLEY<br>WAIKOLOA LAND COMPANY</td>
      <td>0.351351</td>
      <td>0.135135</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-38w9gnfz (5 rows)</td>
      <td>110511</td>
      <td>Howard Dicus<br><br>EVERYBODY'S BUSINESS</td>
      <td>Howard Dicus<br>Everybody's Business</td>
      <td>0.500000</td>
      <td>0.029412</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-38w9gnfz (5 rows)</td>
      <td>250250</td>
      <td>Peter Rosegg<br><br>HAWAIIAN ELECTRIC</td>
      <td>Peter Rosegg<br>HAWAIIAN ELECTRIC</td>
      <td>0.032258</td>
      <td>0.032258</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-38w9gnfz (5 rows)</td>
      <td>622155</td>
      <td>Pat Onishi<br><br>AMERICAN INSTITUTE OF ARCHITECTS<br><br>HONOLULU CHAPTER</td>
      <td>PAT ONISHI<br>AMERICAN INSTITUTE OF ARCHITECTS<br>HONOLULU CHAPTER</td>
      <td>0.145161</td>
      <td>0.032258</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-38w9gnfz (5 rows)</td>
      <td>958258</td>
      <td>Stuart W. H. Ching<br><br>`IOLANI PALACE</td>
      <td>Stuart W. H. Ching<br>'Iolani Palace</td>
      <td>0.352941</td>
      <td>0.058824</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-38w9gnfz (5 rows)</td>
      <td>1264765</td>
      <td>Robbie Kane<br><br>HAWAII TOURISM AUTHORITY</td>
      <td>ROBBIE KANE<br>HAWAII TOURISM AUTHORITY</td>
      <td>0.243243</td>
      <td>0.027027</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-407wm6z0 (4 rows)</td>
      <td>452019</td>
      <td>Bruce Smith<br><br>CEO<br><br>Tesoro Corp.</td>
      <td>BRUCE SMITH<br>CEO TESORO CORP.</td>
      <td>0.633333</td>
      <td>0.100000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-407wm6z0 (4 rows)</td>
      <td>675142</td>
      <td>Ed Kubo<br><br>U.S. Attorney</td>
      <td>Ed Kubo<br>U.S. Attorney</td>
      <td>0.045455</td>
      <td>0.045455</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-407wm6z0 (4 rows)</td>
      <td>800901</td>
      <td>Debbie Goodwin<br><br>Keck Observatory</td>
      <td>Debbie Goodwin<br>Keck Observatory</td>
      <td>0.031250</td>
      <td>0.031250</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-407wm6z0 (4 rows)</td>
      <td>1138772</td>
      <td>Andrew Rossiter<br><br>Director<br><br>Waikiki Aquarium</td>
      <td>ANDREW ROSSITER<br>DIRECTOR<br>WAIKI AQUARIUM</td>
      <td>0.790698</td>
      <td>0.093023</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-4298sk4k (5 rows)</td>
      <td>105138</td>
      <td>Howard Dicus<br><br>EVERYBODY'S BUSINESS</td>
      <td>Howard Dicus<br>Everybody's Business</td>
      <td>0.500000</td>
      <td>0.029412</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-4298sk4k (5 rows)</td>
      <td>259893</td>
      <td>Irene Bowie<br><br>MAUI TOMORROW FOUNDATION</td>
      <td>Irene Bowie<br>Maui Tomorrow Foundation</td>
      <td>0.540541</td>
      <td>0.027027</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-4298sk4k (5 rows)</td>
      <td>827127</td>
      <td>Mark Yamane<br><br>HAWAII PACIFIC FEDERAL CREDIT UNION</td>
      <td>MARK YAMANE<br>HAWAII PACIFIC FEDERAL CREDIT UNION</td>
      <td>0.187500</td>
      <td>0.020833</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-4298sk4k (5 rows)</td>
      <td>1103637</td>
      <td>David Hudson<br><br>SENIOR V.P., AMERICAN SAVINGS BANK</td>
      <td>```<br>DAVID HUDSON<br>SENIOR VP, AMERICAN SAVINGS BANK<br>```</td>
      <td>0.416667</td>
      <td>0.229167</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-4298sk4k (5 rows)</td>
      <td>1446280</td>
      <td>Maile Loo<br><br>HULA PRESERVATION SOCIETY</td>
      <td>MALE LOO<br>HULA PRESERVATION SOCIETY</td>
      <td>0.194444</td>
      <td>0.055556</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-47rn8tt8 (1 rows)</td>
      <td>241775</td>
      <td>Steve Van Ribbink<br><br>CFO, HMSA</td>
      <td>Steve Van Ribbink<br>CFO, HMSA</td>
      <td>0.035714</td>
      <td>0.035714</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-50tqjvnn (3 rows)</td>
      <td>272639</td>
      <td>Calvin Say<br><br>Speaker of the House</td>
      <td>Calvin Say<br>Speaker of the House</td>
      <td>0.031250</td>
      <td>0.031250</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-50tqjvnn (3 rows)</td>
      <td>865532</td>
      <td>Joe Davis<br><br>General Manager<br><br>Hawaii Convention Center</td>
      <td>JOE DAVIS<br>GENERAL MANAGER<br>HAWAII CONVENTION CENTER</td>
      <td>0.750000</td>
      <td>0.038462</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-50tqjvnn (3 rows)</td>
      <td>1147381</td>
      <td>Martin Yan<br><br>Tv Chef And Author</td>
      <td>MARTIN YAN<br>TV CHEF AND AUTHOR</td>
      <td>0.633333</td>
      <td>0.033333</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-50tqjvpc (3 rows)</td>
      <td>284885</td>
      <td>Bill Chee<br><br>CEO<br><br>Prudential Locations</td>
      <td>BILL CHEE<br>CEO<br>PRUDENTIAL LOCATIONS</td>
      <td>0.694444</td>
      <td>0.055556</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-50tqjvpc (3 rows)</td>
      <td>1024157</td>
      <td>Gunner Hartner<br><br>Honda Windward</td>
      <td>GUNNER HARTNER<br>HONDA WINDWARD</td>
      <td>0.766667</td>
      <td>0.033333</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-50tqjvpc (3 rows)</td>
      <td>1336270</td>
      <td>Jasmine Tso<br><br>Ala Moana Center</td>
      <td>JASMINE TSO<br>ALA MOANA CENTER</td>
      <td>0.689655</td>
      <td>0.034483</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-51hhmnck (3 rows)</td>
      <td>250150</td>
      <td>Bruce Smith<br><br>CEO<br><br>Tesoro Corp.</td>
      <td>BRUCE SMITH<br>CEO TESORO CORP.</td>
      <td>0.633333</td>
      <td>0.100000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-51hhmnck (3 rows)</td>
      <td>622389</td>
      <td>Darren Kimura<br><br>Energy Industries</td>
      <td>DARREN KIMURA<br>ENERGY INDUSTRIES</td>
      <td>0.781250</td>
      <td>0.031250</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-51hhmnck (3 rows)</td>
      <td>966133</td>
      <td>Paul Koehler<br><br>Hawaii Crop Improvement Association</td>
      <td>PAUL KOEHLER<br>HAWAII CROP IMPROVEMENT ASSOCIATION</td>
      <td>0.775510</td>
      <td>0.020408</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-51vdnj5t (5 rows)</td>
      <td>99766</td>
      <td>Howard Dicus<br><br>PBN Friday</td>
      <td>Howard Dicus<br>PNB FRIDAY</td>
      <td>0.333333</td>
      <td>0.125000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-51vdnj5t (5 rows)</td>
      <td>286753</td>
      <td>Connie Lau<br><br>CEO<br><br>American Savings Bank</td>
      <td>CONNIE LAU<br>CEO<br>AMERICAN SAVINGS BANK</td>
      <td>0.657895</td>
      <td>0.052632</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-51vdnj5t (5 rows)</td>
      <td>644878</td>
      <td>Sterling Paulos<br><br>Hotel Director<br><br>NCL Hawaii</td>
      <td>STERLING PAULOS<br>HOTEL DIRECTOR<br>NCL HAWAII</td>
      <td>0.697674</td>
      <td>0.046512</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-51vdnj5t (5 rows)</td>
      <td>954521</td>
      <td>Susan Todani<br><br>Director of Investments<br><br>Kamehameha Schools</td>
      <td>Susan Todani<br>Director of Investments<br>Kamehameha Schools</td>
      <td>0.035088</td>
      <td>0.035088</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-51vdnj5t (5 rows)</td>
      <td>1032032</td>
      <td>Rosalind Schurgin<br><br>Executive Vice President<br><br>Festival Companies</td>
      <td>Rosalind Schurgin<br>Executive Vice President<br>Festival Companies</td>
      <td>0.031746</td>
      <td>0.031746</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5370s3m0 (2 rows)</td>
      <td>487020</td>
      <td>Vicki Harris<br><br>Executive Director<br><br>Vanpool Hawaii</td>
      <td>VICKI HARRIS<br>EXECUTIVE DIRECTOR<br>VANPOOL HAWAII</td>
      <td>0.770833</td>
      <td>0.041667</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-5370s3m0 (2 rows)</td>
      <td>1145279</td>
      <td>Heidi Wild<br><br>Spokeswoman<br><br>Hawaii's Woodshow</td>
      <td>HEIDI WILD<br>SPOKESWOMAN HAWAII'S WOODSHOW</td>
      <td>0.785714</td>
      <td>0.071429</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-53wstwhr (3 rows)</td>
      <td>102903</td>
      <td>Howard Dicus<br><br>EVERYBODY'S BUSINESS</td>
      <td>Howard Dicus<br>Everybody's Business</td>
      <td>0.500000</td>
      <td>0.029412</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-53wstwhr (3 rows)</td>
      <td>855656</td>
      <td>Michael Drace<br><br>YOUNG LAUNDRY & DRYCLEANING</td>
      <td>MICHAEL DRACE<br>YOUNG LAUNDRY & DRYCLEANING</td>
      <td>0.261905</td>
      <td>0.023810</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-53wstwhr (3 rows)</td>
      <td>1203403</td>
      <td>Mary Flood<br><br>VICE PRESIDENT OF SALES<br><br>SCHULER HOMES</td>
      <td>MARY FLOOD<br>VICE PRESIDENT OF SALES<br>SCHULER HOMES</td>
      <td>0.180000</td>
      <td>0.040000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-54kkwnxg (3 rows)</td>
      <td>612145</td>
      <td>Janice Mizuno<br><br>OWNER<br><br>ANIMATION MAGIC</td>
      <td>JANICE MIZUNO<br>OWNER<br>ANIMATION MAGIC</td>
      <td>0.324324</td>
      <td>0.054054</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-54kkwnxg (3 rows)</td>
      <td>946880</td>
      <td>Lavina Wong<br><br>DIRECTOR OF SPECIAL EVENTS<br><br>MACY'S</td>
      <td>LAVINA WONG<br>DIRECTOR OF SPECIAL EVENTS<br>MACY'S</td>
      <td>0.212766</td>
      <td>0.042553</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-54kkwnxg (3 rows)</td>
      <td>1322022</td>
      <td>Rick Schmit<br><br>STORE MANAGER<br><br>NA HOKU</td>
      <td>RICK SCHMIT<br>STORE MANAGER<br>NA HOKU</td>
      <td>0.285714</td>
      <td>0.057143</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-54xgxjx2 (6 rows)</td>
      <td>94027</td>
      <td>Howard Dicus<br><br>PBN Friday</td>
      <td>Howard Dicus<br>PNB FRIDAY</td>
      <td>0.333333</td>
      <td>0.125000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-54xgxjx2 (6 rows)</td>
      <td>240908</td>
      <td>Wendy Goodenow<br><br>HNL Travel</td>
      <td>WENDY GOODENOW<br>HNL TRAVEL</td>
      <td>0.653846</td>
      <td>0.038462</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-54xgxjx2 (6 rows)</td>
      <td>599266</td>
      <td>Jeff Berger<br><br>Kapalua Bay Resort</td>
      <td>JEFF BERGER<br>KAPALUA BAY RESORT</td>
      <td>0.709677</td>
      <td>0.032258</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-54xgxjx2 (6 rows)</td>
      <td>896396</td>
      <td>Rex Kim<br><br>Korean Chamber of Commerce</td>
      <td>REX KIM<br>KOREAN CHAMBER OF COMMERCE</td>
      <td>0.714286</td>
      <td>0.028571</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-54xgxjx2 (6 rows)</td>
      <td>1258158</td>
      <td>Aaron Lau<br><br>Pacific Handcrafters Guild</td>
      <td>Aaron Lau<br>Pacific Handcrafters Guild</td>
      <td>0.027027</td>
      <td>0.027027</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-54xgxjx2 (6 rows)</td>
      <td>1450017</td>
      <td>Jennifer Eisenhart<br><br>Pacific Handcrafters Guild</td>
      <td>JENNIFER EISENHART<br>Pacific Handcrafters Guild</td>
      <td>0.347826</td>
      <td>0.021739</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-55z617mg (4 rows)</td>
      <td>102402</td>
      <td>Howard Dicus<br><br>EVERYBODY'S BUSINESS</td>
      <td>Howard Dicus<br>Everybody's Business</td>
      <td>0.500000</td>
      <td>0.029412</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-55z617mg (4 rows)</td>
      <td>237271</td>
      <td>Harvey Shapiro<br><br>ECONOMIST<br><br>HONOLULU BOARD OF REALTORS</td>
      <td>HARVEY SHAPIRO<br>ECONOMIST<br>HONOLULU BOARD OF REALTORS</td>
      <td>0.245283</td>
      <td>0.037736</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-55z617mg (4 rows)</td>
      <td>594027</td>
      <td>Michael Kramer<br><br>NATURAL INVESTMENT SERVICES, LLC</td>
      <td>MICHAEL KRAMER<br>NATURAL INVESTMENT SERVICES, LLC</td>
      <td>0.250000</td>
      <td>0.020833</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-55z617mg (4 rows)</td>
      <td>1222756</td>
      <td>Ed Pei<br><br>PRESIDENT<br><br>CHINESE CHAMBER OF COMMERCE</td>
      <td>Ed Pei<br>PRESIDENT<br>CHINESE CHAMBER OF COMMERCE</td>
      <td>0.043478</td>
      <td>0.043478</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-59c5b58c (6 rows)</td>
      <td>222890</td>
      <td>Peter Young<br><br>Chairman, Dept. of Land & Natural Resources</td>
      <td>Peter Young<br>Chairman, Department of Land & Natural Resources</td>
      <td>0.125000</td>
      <td>0.125000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-59c5b58c (6 rows)</td>
      <td>242142</td>
      <td>Judith Fogarty<br><br>NOAA Fisheries Enforcement</td>
      <td>Judith Fogarty<br>NOAA Fisheries Enforcement</td>
      <td>0.023810</td>
      <td>0.023810</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-59c5b58c (6 rows)</td>
      <td>503003</td>
      <td>Bill Chee<br><br>CEO, Prudential Properties</td>
      <td>BILL CHEE<br>CEO, PRUDENTIAL PROPERTIES</td>
      <td>0.675676</td>
      <td>0.027027</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-59c5b58c (6 rows)</td>
      <td>1062396</td>
      <td>Heidi Wild<br><br>Hawaii Forest Industry Ass'n</td>
      <td>HEIDI WILD<br>HAWAII FOREST INDUSTRY ASS'N</td>
      <td>0.700000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-59c5b58c (6 rows)</td>
      <td>1230130</td>
      <td>Myles Unabia<br><br>Consultant, Altres Staffing</td>
      <td>Myles Unabia<br>Consultant, Altres Staffing</td>
      <td>0.024390</td>
      <td>0.024390</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-59c5b58c (6 rows)</td>
      <td>1255255</td>
      <td>Michelle Kennedy<br><br>Customer Communications, TheBus</td>
      <td>MICHELLE KENNEDY<br>Customer Communications, TheBus</td>
      <td>0.285714</td>
      <td>0.020408</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-60qrfqn9 (3 rows)</td>
      <td>243277</td>
      <td>Jonathan Ornstein<br><br>CEO, Mesa Air</td>
      <td>JONATHAN ORNSTEIN<br>CEO, MESA AIR</td>
      <td>0.625000</td>
      <td>0.031250</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-60qrfqn9 (3 rows)</td>
      <td>632900</td>
      <td>Kay Mukaigawa<br><br>Oahu Realtor</td>
      <td>KAY MUKAIGAWA<br>OAHU REALTOR</td>
      <td>0.740741</td>
      <td>0.037037</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-60qrfqn9 (3 rows)</td>
      <td>1109276</td>
      <td>Tony Guerrero<br><br>President, Friend of Hawaii</td>
      <td>TONY GUERRERO<br>PRESIDENT, FRIENDS OF HAWAII</td>
      <td>0.761905</td>
      <td>0.047619</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-6341nznq (9 rows)</td>
      <td>104771</td>
      <td>DAN BOYLAN<br><br>Newsmakers</td>
      <td>DAN BOYLAN<br>NEWSMAKERS</td>
      <td>0.454545</td>
      <td>0.045455</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-6341nznq (9 rows)</td>
      <td>160027</td>
      <td>KELLY ZANE (D)<br><br>State Rep. Dist. 15 Candidate<br><br>Kalama Valley, Hawaii Kai, Portlock</td>
      <td>KELLYZANE (D)<br>State Rep., Dist. 15 Candidate<br>KALAMA VALLEY, HAWAII KAI, PORTLOCK</td>
      <td>0.341463</td>
      <td>0.048780</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-6341nznq (9 rows)</td>
      <td>215649</td>
      <td>GREG KNUDSEN (D)<br><br>State Rep. Dist. 15 Candidate<br><br>Kalama Valley, Hawaii Kai, Portlock</td>
      <td>GREG KNUDSEN (D)<br>State Rep. Dist. 15 Candidate<br>Kalama Valley, Hawaii Kai, Ponlock</td>
      <td>0.047619</td>
      <td>0.047619</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-6341nznq (9 rows)</td>
      <td>308275</td>
      <td>ROY BENHAM (D)<br><br>State Rep. Dist. 15 Candidate<br><br>Kalama Valley, Hawaii Kai, Portlock</td>
      <td>ROY BENHAM (D)<br>State Rep., Dist. 15 Candidate<br>Kalama Valley, Hawaii Kai, Portlock</td>
      <td>0.036585</td>
      <td>0.036585</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-6341nznq (9 rows)</td>
      <td>817885</td>
      <td>MARK TERRY (R)<br><br>State Rep. Dist. 15 Candidate<br><br>Kalama Valley, Hawaii Kai, Portlock</td>
      <td>MARK TERRY (R)<br>State Rep. DIST. 15 CANDIDATE<br>KALAMA VALLEY, HAWAII KAI, PORTLOCK</td>
      <td>0.451220</td>
      <td>0.024390</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-6341nznq (9 rows)</td>
      <td>865532</td>
      <td>KERRIE (Lane) WOODALL (R)<br><br>State Rep. Dist. 15 Candidate<br><br>Kalama Valley, Hawaii Kai, Portlock</td>
      <td>KERRIE (LANE) WOODALL (R)<br>State Rep. DIST. 15 CANDIDATE<br>KALAMA VALLEY, HAWAII KAI, PORTLOCK</td>
      <td>0.430108</td>
      <td>0.021505</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-6341nznq (9 rows)</td>
      <td>914281</td>
      <td>WILLIAM STONEBRAKER (R)<br><br>State Rep. Dist. 15 Candidate<br><br>Kalama Valley, Hawaii Kai, Portlock</td>
      <td>WILLIAM STONEBRAKER (R)<br>State Rep. DIST. 15 CANDIDATE<br>KALAMA VALLEY, HAWAII KAI, PORTLOCK</td>
      <td>0.406593</td>
      <td>0.021978</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-6341nznq (9 rows)</td>
      <td>1000901</td>
      <td>MIKE MARQUES (R)<br><br>State Rep. Dist. 15 Candidate<br><br>Kalama Valley, Hawaii Kai, Portlock</td>
      <td>MIKE MARQUES (R)<br>State Rep., Dist. 15 Candidate<br>Kalama Valley, Hawaii Kai, Ponlock</td>
      <td>0.059524</td>
      <td>0.059524</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-6341nznq (9 rows)</td>
      <td>1062529</td>
      <td>ADRIENNE KING (R)<br><br>State Rep. Dist. 15 Candidate<br><br>Kalama Valley, Hawaii Kai, Portlock</td>
      <td>ADRIENNE KING (R)<br>State Rep. DIST. 15 CANDIDATE<br>KALAMA VALLEY, HAWAII KAI, PORTLOCK</td>
      <td>0.435294</td>
      <td>0.023529</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-6341nzq5 (2 rows)</td>
      <td>693527</td>
      <td>Nola Nahulu<br><br>Artistic Director<br><br>Hawaii Youth Opera Chorus</td>
      <td>NOLA NAHULU<br>Artistic Director<br>HAWAII YOUTH OPERA CHORUS</td>
      <td>0.491228</td>
      <td>0.035088</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-6341nzq5 (2 rows)</td>
      <td>733033</td>
      <td>Selena Ching<br><br>Executive Director<br><br>Hawaii Youth Symphony</td>
      <td>Selena Ching<br>Executive Director<br>Hawaii Youth Symphony</td>
      <td>0.036364</td>
      <td>0.036364</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-644qrn7r (2 rows)</td>
      <td>353153</td>
      <td>Judith Kalbrener<br><br>President<br><br>Honolulu Board of Realtors</td>
      <td>Judith Kalberer<br>President<br>Honolulu Board of Realtors</td>
      <td>0.072727</td>
      <td>0.072727</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-644qrn7r (2 rows)</td>
      <td>621655</td>
      <td>Brian Black<br><br>Pasha Hawaii</td>
      <td>```<br>BRIAN BLACK<br>PASHA HAWAI<br>```</td>
      <td>1.000000</td>
      <td>0.360000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-676t1p11 (1 rows)</td>
      <td>590023</td>
      <td>Mona Abadir<br><br>Hawaii State Foundation<br><br>on Culture and the Arts</td>
      <td>MONA ABADIR<br>HAWAII STATE FOUNDATION<br>ON CULTURE AND THE ARTS</td>
      <td>0.737705</td>
      <td>0.032787</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-676t1p2r (4 rows)</td>
      <td>233634</td>
      <td>David Carey<br><br>CEO<br><br>Outrigger</td>
      <td>DAVID CAREY<br>CEO<br>OUTRIGGER</td>
      <td>0.666667</td>
      <td>0.074074</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-676t1p2r (4 rows)</td>
      <td>571138</td>
      <td>Harvey Shapiro<br><br>Economist</td>
      <td>HARVEY SHAPIRO<br>ECONOMIST</td>
      <td>0.800000</td>
      <td>0.040000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-676t1p2r (4 rows)</td>
      <td>905506</td>
      <td>Patrick Oki, CPA, CFE<br><br>Partner, Grant Thornton, Honolulu Office</td>
      <td>PATRICK OKI, CPA, CFE<br>PARTNER, GRANT THORNTON, HONOLULU OFFICE</td>
      <td>0.603175</td>
      <td>0.015873</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-676t1p2r (4 rows)</td>
      <td>1231765</td>
      <td>Marsha Bemko<br><br>Producer<br><br>Antiques Road Show</td>
      <td>MARSHA BEMKO<br>PRODUCER<br>ANTIQUES ROAD SHOW</td>
      <td>0.738095</td>
      <td>0.047619</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-67jq2jv9 (3 rows)</td>
      <td>283750</td>
      <td>Ricky Cassiday<br><br>Home Price Researcher</td>
      <td>Ricky Cassidy<br>Home Price Researcher</td>
      <td>0.054054</td>
      <td>0.054054</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-67jq2jv9 (3 rows)</td>
      <td>964531</td>
      <td>Chris van Bergeijk<br><br>VP Programs<br><br>Hawaii Community Foundation</td>
      <td>Chris van Bergeijk<br>VP Programs<br>Hawaii Community Foundation</td>
      <td>0.033333</td>
      <td>0.033333</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-67jq2jv9 (3 rows)</td>
      <td>1289656</td>
      <td>Melanie Okazaki<br><br>Marketing Manager<br><br>McDonald's</td>
      <td>MELANIE OKAZAKI<br>MARKETING MANAGER<br>MCDONALD'S</td>
      <td>0.760870</td>
      <td>0.043478</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-67wm3fvw (5 rows)</td>
      <td>102002</td>
      <td>Howard Dicus<br><br>PBN Friday</td>
      <td>HOWARD DICUS<br>PNB FRIDAY</td>
      <td>0.708333</td>
      <td>0.125000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-67wm3fvw (5 rows)</td>
      <td>274007</td>
      <td>Ted Liu<br><br>Director<br><br>DBEDT</td>
      <td>TED LIU<br>DIRECTOR<br>DBET</td>
      <td>0.583333</td>
      <td>0.125000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-67wm3fvw (5 rows)</td>
      <td>697631</td>
      <td>Chuck Sted<br><br>Kapiolani Medical Center</td>
      <td>```<br>CHUCK STED<br>KAPOLANI MEDICAL CENTER<br>```</td>
      <td>0.972222</td>
      <td>0.277778</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-67wm3fvw (5 rows)</td>
      <td>1014281</td>
      <td>Cheryl Ka`uhane Lupenui<br><br>CEO<br><br>YWCA of OAHU</td>
      <td>CHERYL KA'UHANE LUPENUI<br>CEO YWCA OF OAHU</td>
      <td>0.547619</td>
      <td>0.095238</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-67wm3fvw (5 rows)</td>
      <td>1355522</td>
      <td>Genette Freeman<br><br>Executive Director<br><br>Hawaii Performing Arts Festival</td>
      <td>Genette Freeman<br>Executive Director<br>Hawaii Performing Arts Festival</td>
      <td>0.029412</td>
      <td>0.029412</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-68kd57gn (1 rows)</td>
      <td>260894</td>
      <td>Nancy Lewis<br><br>EAST-WEST CENTER</td>
      <td>Nancy Lewis<br>East-West Center</td>
      <td>0.413793</td>
      <td>0.034483</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-69m37x2m (3 rows)</td>
      <td>334134</td>
      <td>Michael Kosmin<br><br>Centex Destinations</td>
      <td>MICHAEL KOSMIN<br>Centex Destinations</td>
      <td>0.342857</td>
      <td>0.028571</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-69m37x2m (3 rows)</td>
      <td>1191758</td>
      <td>Dave Plaskett<br><br>Hawaii Coffee Company</td>
      <td>DAVE PLASKETT<br>HAWAII COFFEE COMPANY</td>
      <td>0.750000</td>
      <td>0.027778</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-69m37x2m (3 rows)</td>
      <td>1273006</td>
      <td>Allen Kaufman<br><br>President<br><br>Seasoned Citizens</td>
      <td>ALLEN KAUFMAN<br>PRESIDENT<br>SEASONED CITIZENS</td>
      <td>0.790698</td>
      <td>0.046512</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-720cg560 (2 rows)</td>
      <td>273006</td>
      <td>Marcus Oshiro<br><br>House Majority Leader<br><br>Hawaii Legislature</td>
      <td>Marcus Oshiro<br>House Majority Leader<br>Hawaii Legislature</td>
      <td>0.035714</td>
      <td>0.035714</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-720cg560 (2 rows)</td>
      <td>1271138</td>
      <td>Kristine Castagnaro<br><br>Executive Director<br><br>Hawaii Council on Economic Education</td>
      <td>KRISTINE CASTAGNARO<br>EXECUTIVE DIRECTOR<br>HAWAII COUNCIL ON ECONOMIC EDUCATION</td>
      <td>0.792208</td>
      <td>0.025974</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-720cg58f (1 rows)</td>
      <td>638639</td>
      <td>Michael Kliks<br><br>President<br><br>Hawaii Beekeepers Association</td>
      <td>MICHAEL KLIKS<br>PRESIDENT<br>HAWAII BEEKEEPERS ASSOCIATION</td>
      <td>0.800000</td>
      <td>0.036364</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-72p5hxtv (4 rows)</td>
      <td>252386</td>
      <td>John Garibaldi<br><br>CEO<br><br>Hawaii Superferry</td>
      <td>JOHN GARIBALDI<br>CEO HAWAII SUPERFERRY</td>
      <td>0.736842</td>
      <td>0.078947</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-72p5hxtv (4 rows)</td>
      <td>676009</td>
      <td>Edgy Lee<br><br>PacificNetwork.tv</td>
      <td>Edgy Lee<br>PacificNetwork.tv</td>
      <td>0.037037</td>
      <td>0.037037</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-72p5hxtv (4 rows)</td>
      <td>1024024</td>
      <td>John Pezzuto<br><br>Dean<br><br>UH Hilo Pharmacy School</td>
      <td>JOHN PEZZUTO<br>DEAN<br>UH HILO PHARMACY SCHOOL</td>
      <td>0.674419</td>
      <td>0.046512</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-72p5hxtv (4 rows)</td>
      <td>1373507</td>
      <td>Sharon Zambo-Fan<br><br>Pacific Basin Expo</td>
      <td>Sharon Zambo-Fan<br>Pacific Basin Expo</td>
      <td>0.027778</td>
      <td>0.027778</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-73pvmmc5 (3 rows)</td>
      <td>96763</td>
      <td>Howard Dicus<br><br>PBN Friday</td>
      <td>Howard Dicus<br>PNB FRIDAY</td>
      <td>0.333333</td>
      <td>0.125000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-73pvmmc5 (3 rows)</td>
      <td>350017</td>
      <td>Jim Wright<br><br>CEO, Century 21, All Islands</td>
      <td>JIM WRIGHT<br>CEO, CENTURY 21, ALL ISLANDS</td>
      <td>0.550000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-73pvmmc5 (3 rows)</td>
      <td>1368001</td>
      <td>Hoala Greevy<br><br>PauSpam</td>
      <td>HOALA GREEVY<br>PAUSPAM</td>
      <td>0.714286</td>
      <td>0.047619</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-74cnpd4t (4 rows)</td>
      <td>100400</td>
      <td>Howard Dicus<br><br>PBN Friday</td>
      <td>Howard Dicus<br>PNB FRIDAY</td>
      <td>0.333333</td>
      <td>0.125000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-74cnpd4t (4 rows)</td>
      <td>281515</td>
      <td>Peter Schall<br><br>Senior Vice President<br><br>Hilton Hotels Corp.</td>
      <td>Peter Schall<br>Senior Vice President<br>Hilton Hotels Corp.</td>
      <td>0.035714</td>
      <td>0.035714</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-74cnpd4t (4 rows)</td>
      <td>565632</td>
      <td>Karen Tiller<br><br>Executive Director<br><br>Hawaii Opera Theatre</td>
      <td>Karen Tiller<br>Executive Director<br>Hawaii Opera Theatre</td>
      <td>0.037037</td>
      <td>0.037037</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-74cnpd4t (4 rows)</td>
      <td>1559526</td>
      <td>Justin Van Etten<br><br>Iolani School</td>
      <td>JUSTIN VAN ETTEN<br>IOLANI SCHOOL</td>
      <td>0.709677</td>
      <td>0.032258</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-75r7szj2 (2 rows)</td>
      <td>556390</td>
      <td>Lisa Gibson<br><br>President<br><br>Hawaii Life Sciences Council</td>
      <td>Lisa Gibson<br>President<br>Hawaii Life Sciences Council</td>
      <td>0.038462</td>
      <td>0.038462</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-75r7szj2 (2 rows)</td>
      <td>1154655</td>
      <td>Steve Holmberg<br><br>President<br><br>Aloha Music International</td>
      <td>STEVE HOLMBERG<br>PRESIDENT<br>ALOHA MUSIC INTERNATIONAL</td>
      <td>0.788462</td>
      <td>0.038462</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-7634tvj6 (6 rows)</td>
      <td>284017</td>
      <td>John Cummings<br><br>Oahu Civil Defense</td>
      <td>JOHN CUMMINGS<br>OAHU CIVIL DEFENSE</td>
      <td>0.727273</td>
      <td>0.030303</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-7634tvj6 (6 rows)</td>
      <td>307407</td>
      <td>Courtney Brown<br><br>Government Efficiency Teams</td>
      <td>COURTNEY BROWN<br>GOVERNMENT EFFICIENCY TEAMS</td>
      <td>0.790698</td>
      <td>0.023256</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-7634tvj6 (6 rows)</td>
      <td>966633</td>
      <td>Barry Weinman<br><br>Benefactor</td>
      <td>BARRY WEINMAN<br>BENEFACTOR</td>
      <td>0.800000</td>
      <td>0.040000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-7634tvj6 (6 rows)</td>
      <td>1000767</td>
      <td>Virginia Weinman<br><br>Benefactor</td>
      <td>VIRGINIA WEINMAN<br>BENEFACTOR</td>
      <td>0.821429</td>
      <td>0.035714</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-7634tvj6 (6 rows)</td>
      <td>1028128</td>
      <td>Joshua Hvidding<br><br>Student</td>
      <td>JOSHUA HVDDING<br>STUDENT</td>
      <td>0.791667</td>
      <td>0.083333</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-7634tvj6 (6 rows)</td>
      <td>1355255</td>
      <td>Amy Hammond<br><br>Made In Hawaii Festival</td>
      <td>AMY HAMMOND<br>MADE IN HAWAII FESTIVAL</td>
      <td>0.694444</td>
      <td>0.027778</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-76rxwn5t (4 rows)</td>
      <td>220254</td>
      <td>Bill Tobin<br><br>Tiki's Grill & Bar</td>
      <td>Bill Tobin<br>Tiki's Grill & Bar</td>
      <td>0.033333</td>
      <td>0.033333</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-76rxwn5t (4 rows)</td>
      <td>650150</td>
      <td>Susan Todani<br><br>Director of Investments<br><br>Kamehameha Schools</td>
      <td>Susan Todani<br>Director of Investments<br>Kamehameha Schools</td>
      <td>0.035088</td>
      <td>0.035088</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-76rxwn5t (4 rows)</td>
      <td>728028</td>
      <td>Rosalind Schurgin<br><br>Executive Vice President<br><br>Festival Companies</td>
      <td>Rosalind Schurgin<br>Executive Vice President<br>Festival Companies</td>
      <td>0.031746</td>
      <td>0.031746</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-76rxwn5t (4 rows)</td>
      <td>831131</td>
      <td>Scott Williams<br><br>General Manager<br><br>Lex Brodie's</td>
      <td>SCOTT WILLIAMS<br>GENERAL MANAGER<br>LEX BRODIE'S</td>
      <td>0.733333</td>
      <td>0.044444</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-784j16nb (3 rows)</td>
      <td>99132</td>
      <td>Howard Dicus<br><br>PBN Friday</td>
      <td>Howard Dicus<br>PNB FRIDAY</td>
      <td>0.333333</td>
      <td>0.125000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-784j16nb (3 rows)</td>
      <td>632633</td>
      <td>Rick Page<br><br>Director<br><br>Eastern Region of the Military Defense Commissary System</td>
      <td>Rick Page<br>Director<br>Eastern Region of the Military Defense Commissary System</td>
      <td>0.025974</td>
      <td>0.025974</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-784j16nb (3 rows)</td>
      <td>1300400</td>
      <td>Don Robbs<br><br>Easter Seals Hawaii</td>
      <td>DON ROBBS<br>EASTER SEALS HAWAII</td>
      <td>0.700000</td>
      <td>0.033333</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-784j16p2 (2 rows)</td>
      <td>236136</td>
      <td>Mike Ruley<br><br>CEO<br><br>Hawaiian Telcom</td>
      <td>MIKE RULEY<br>CEO HAWAIIAN TELECOM</td>
      <td>0.718750</td>
      <td>0.125000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-784j16p2 (2 rows)</td>
      <td>887020</td>
      <td>Michael Kliks<br><br>Beekeeper</td>
      <td>MICHAEL KLIKS<br>BEEKEEPER</td>
      <td>0.791667</td>
      <td>0.041667</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-79h44s0t (6 rows)</td>
      <td>260894</td>
      <td>Carl Linden<br><br>Diagnostic Laboratory Services</td>
      <td>CARL LINDEN<br>Diagnostic Laboratory Services</td>
      <td>0.209302</td>
      <td>0.023256</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-79h44s0t (6 rows)</td>
      <td>631899</td>
      <td>Mark Batchelor<br><br>Director of Sales & Marketing, Aloha Satellites<br><br>www.alohasatellites.com</td>
      <td>MARK BATCHELOR<br>DIRECTOR OF SALES & MARKETING, ALOHA SATELLITES<br>www.alohasatellites.com</td>
      <td>0.534091</td>
      <td>0.022727</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-79h44s0t (6 rows)</td>
      <td>648015</td>
      <td>Joshua Beil<br><br>President & CEO, Skywave Broadband<br><br>www.skywavebroadband.net</td>
      <td>JOSHUA BEIL<br>PRESIDENT & CEO, SKYWAVE BROADBAND<br>www.skywavebroadband.net</td>
      <td>0.438356</td>
      <td>0.027397</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-79h44s0t (6 rows)</td>
      <td>1261895</td>
      <td>Denise M. Hayashi<br><br>Director of Community Relations<br><br>NCL America</td>
      <td>DENISE M. HAYASHI<br>DIRECTOR OF COMMUNITY RELATIONS<br>NCL AMERICA</td>
      <td>0.698413</td>
      <td>0.031746</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-79h44s0t (6 rows)</td>
      <td>1316650</td>
      <td>Lynne Waters<br><br>Principal, Lynne Waters Communications</td>
      <td>Lynne Waters<br>Principal, Lynne Waters Communications</td>
      <td>0.019231</td>
      <td>0.019231</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-79h44s0t (6 rows)</td>
      <td>1601134</td>
      <td>Howard Dicus<br><br>PBN Friday</td>
      <td>Howard Dicus<br>PNB FRIDAY</td>
      <td>0.333333</td>
      <td>0.125000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-80vq8bj1 (1 rows)</td>
      <td>1356523</td>
      <td>Gene Awakuni<br><br>Chancellor<br><br>UH West Oahu</td>
      <td>Gene Awakuni<br>Chancellor<br>UH West Oahu</td>
      <td>0.052632</td>
      <td>0.052632</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-81jhb4c4 (3 rows)</td>
      <td>254388</td>
      <td>Clint Arnoldus<br><br>PRESIDENT & CEO<br><br>CENTRAL PACIFIC BANK</td>
      <td>Clint Arnoldus<br>President & CEO<br>Central Pacific Bank</td>
      <td>0.471698</td>
      <td>0.037736</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-81jhb4c4 (3 rows)</td>
      <td>811144</td>
      <td>Michael Drace<br><br>YOUNG LAUNDRY & DRYCLEANING</td>
      <td>MICHAEL DRACE<br>YOUNG LAUNDRY & DRYCLEANING</td>
      <td>0.261905</td>
      <td>0.023810</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-81jhb4c4 (3 rows)</td>
      <td>1150250</td>
      <td>Andres Delfs<br><br>PRINCIPAL CONDUCTOR<br><br>HONOLULU SYMPHONY</td>
      <td>Andres Delfs<br>Principal Conductor<br>Honolulu Symphony</td>
      <td>0.615385</td>
      <td>0.038462</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-83kwhghq (4 rows)</td>
      <td>281782</td>
      <td>Glenn Hong<br><br>CEO<br><br>Young Brothers</td>
      <td>GLENN HONG<br>CEO<br>YOUNG BROTHERS</td>
      <td>0.645161</td>
      <td>0.064516</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-83kwhghq (4 rows)</td>
      <td>558258</td>
      <td>Neil Anthony Sims<br><br>President<br><br>Kona Blue</td>
      <td>NEIL ANTHONY SIMS<br>PRESIDENT<br>KONA BLUE</td>
      <td>0.717949</td>
      <td>0.051282</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-83kwhghq (4 rows)</td>
      <td>852252</td>
      <td>Chris Scanlan<br><br>Investor<br><br>Trinity Restaurant Partners</td>
      <td>Chris Scanlan<br>Investor<br>Trinity Restaurant Partners</td>
      <td>0.038462</td>
      <td>0.038462</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-83kwhghq (4 rows)</td>
      <td>1242276</td>
      <td>Cinzia Stepp<br><br>Artisan<br><br>Pacific Handcrafters' Guild</td>
      <td>CINZIA STEPP<br>Artisan<br>Pacific Handcrafters' Guild</td>
      <td>0.220000</td>
      <td>0.040000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-83xsjc9z (4 rows)</td>
      <td>255255</td>
      <td>Debbie Goodwin<br><br>Keck Observatory</td>
      <td>Debbie Goodwin<br>Keck Observatory</td>
      <td>0.031250</td>
      <td>0.031250</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-83xsjc9z (4 rows)</td>
      <td>499032</td>
      <td>Peter Shaindlin<br><br>Halekulani Corporation</td>
      <td>Peter Shaindlin<br>Halekulani Corporation</td>
      <td>0.025641</td>
      <td>0.025641</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-83xsjc9z (4 rows)</td>
      <td>768001</td>
      <td>Mike Wright<br><br>A&B Properties</td>
      <td>Mike Wright<br>AB&B Properties</td>
      <td>0.074074</td>
      <td>0.074074</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-83xsjc9z (4 rows)</td>
      <td>1030397</td>
      <td>Dustin Shindo<br><br>CEO<br><br>Hoku Scientific</td>
      <td>DUSTIN SHINDO<br>CEO HOKU SCIENTIFIC</td>
      <td>0.714286</td>
      <td>0.085714</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-83xsjcbp (1 rows)</td>
      <td>869503</td>
      <td>Alexis Keene<br><br>Camera</td>
      <td>Alexis Keene<br>Camera</td>
      <td>0.050000</td>
      <td>0.050000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-848pk819 (18 rows)</td>
      <td>242643</td>
      <td>FRED HOLSCHUH (D)<br><br>Mayoral Candidate<br><br>County of Hawaii</td>
      <td>FRED HOLSCHUH (D)<br>MAYOR CANDIDATE<br>COUNTY OF HAWAII</td>
      <td>0.518519</td>
      <td>0.074074</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-848pk819 (18 rows)</td>
      <td>360394</td>
      <td>KEIKO BONK (G)<br><br>Mayoral Candidate<br><br>County of Hawaii</td>
      <td>KEIKO BONK (G)<br>MAYORAL CANDIDATE<br>COUNTY OF HAWAII</td>
      <td>0.549020</td>
      <td>0.039216</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-848pk819 (18 rows)</td>
      <td>562029</td>
      <td>HARRY KIM (R)<br><br>Mayoral Candidate<br><br>County of Hawaii</td>
      <td>HARRY KIM (R)<br>MAYORAL CANDIDATE<br>COUNTY OF HAWAII</td>
      <td>0.560000</td>
      <td>0.040000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-848pk819 (18 rows)</td>
      <td>749016</td>
      <td>KEIKO BONK (G)<br><br>Mayoral Candidate<br><br>County of Hawaii</td>
      <td>KEIKO BONK (G)<br>MAYORAL CANDIDATE<br>COUNTY OF HAWAII</td>
      <td>0.549020</td>
      <td>0.039216</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-848pk819 (18 rows)</td>
      <td>828529</td>
      <td>FRED HOLSCHUH (D)<br><br>Mayoral Candidate<br><br>County of Hawaii</td>
      <td>FRED HOLSCHUH (D)<br>MAYORAL CANDIDATE<br>COUNTY OF HAWAII</td>
      <td>0.518519</td>
      <td>0.037037</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-848pk819 (18 rows)</td>
      <td>969136</td>
      <td>HARRY KIM (R)<br><br>Mayoral Candidate<br><br>County of Hawaii</td>
      <td>HARRY KIM (R)<br>MAYOR CANDIDATE<br>COUNTY OF HAWAII</td>
      <td>0.560000</td>
      <td>0.080000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-848pk819 (18 rows)</td>
      <td>1303504</td>
      <td>HARRY KIM (R)<br><br>Mayoral Candidate<br><br>County of Hawaii</td>
      <td>HARRY KIM (R)<br>MAYORAL CANDIDATE<br>COUNTY OF HAWAII</td>
      <td>0.560000</td>
      <td>0.040000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-848pk819 (18 rows)</td>
      <td>1374908</td>
      <td>KEIKO BONK (G)<br><br>Mayoral Candidate<br><br>County of Hawaii</td>
      <td>KEIKO BONK (G)<br>MAYORAL CANDIDATE<br>COUNTY OF HAWAII</td>
      <td>0.549020</td>
      <td>0.039216</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-848pk819 (18 rows)</td>
      <td>1493527</td>
      <td>FRED HOLSCHUH (D)<br><br>Mayoral Candidate<br><br>County of Hawaii</td>
      <td>FRED HOLSCHUH (D)<br>MAYORAL CANDIDATE<br>COUNTY OF HAWAII</td>
      <td>0.518519</td>
      <td>0.037037</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-848pk819 (18 rows)</td>
      <td>1610143</td>
      <td>HARRY KIM (R)<br><br>Mayoral Candidate<br><br>County of Hawaii</td>
      <td>HARRY KIM (R)<br>MAYORAL CANDIDATE<br>COUNTY OF HAWAII</td>
      <td>0.560000</td>
      <td>0.040000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-848pk819 (18 rows)</td>
      <td>1894027</td>
      <td>FRED HOLSCHUH (D)<br><br>Mayoral Candidate<br><br>County of Hawaii</td>
      <td>FRED HOLSCHUH (D)<br>MAYOR CANDIDATE<br>COUNTY OF HAWAII</td>
      <td>0.518519</td>
      <td>0.074074</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-848pk819 (18 rows)</td>
      <td>1987754</td>
      <td>KEIKO BONK (G)<br><br>Mayoral Candidate<br><br>County of Hawaii</td>
      <td>KEIKO BONK (G)<br>MAYORAL CANDIDATE<br>COUNTY OF HAWAII</td>
      <td>0.549020</td>
      <td>0.039216</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-848pk819 (18 rows)</td>
      <td>2490390</td>
      <td>FRED HOLSCHUH (D)<br><br>Mayoral Candidate<br><br>County of Hawaii</td>
      <td>FRED HOLSCHUH (D)<br>MAYOR CANDIDATE<br>COUNTY OF HAWAII</td>
      <td>0.518519</td>
      <td>0.074074</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-848pk819 (18 rows)</td>
      <td>2623757</td>
      <td>HARRY KIM (R)<br><br>Mayoral Candidate<br><br>County of Hawaii</td>
      <td>HARRY KIM (R)<br>MAYORAL CANDIDATE<br>COUNTY OF HAWAII</td>
      <td>0.560000</td>
      <td>0.040000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-848pk819 (18 rows)</td>
      <td>2738906</td>
      <td>KEIKO BONK (G)<br><br>Mayoral Candidate<br><br>County of Hawaii</td>
      <td>KEIKO BONK (G)<br>MAYORAL CANDIDATE<br>COUNTY OF HAWAII</td>
      <td>0.549020</td>
      <td>0.039216</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-848pk819 (18 rows)</td>
      <td>2938772</td>
      <td>KEIKO BONK (G)<br><br>Mayoral Candidate<br><br>County of Hawaii</td>
      <td>KEIKO BONK (G)<br>MAYORAL CANDIDATE<br>COUNTY OF HAWAII</td>
      <td>0.549020</td>
      <td>0.039216</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-848pk819 (18 rows)</td>
      <td>3034635</td>
      <td>HARRY KIM (R)<br><br>Mayoral Candidate<br><br>County of Hawaii</td>
      <td>HARRY KIM (R)<br>MAYORAL CANDIDATE<br>COUNTY OF HAWAII</td>
      <td>0.560000</td>
      <td>0.040000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-848pk819 (18 rows)</td>
      <td>3089022</td>
      <td>FRED HOLSCHUH (D)<br><br>Mayoral Candidate<br><br>County of Hawaii</td>
      <td>```<br>FRED HOLSCHUH(D)<br>MAYORAL CANDIDATE<br>COUNTY OF HAWAII<br>```</td>
      <td>0.685185</td>
      <td>0.203704</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-848pk821 (4 rows)</td>
      <td>96396</td>
      <td>Howard Dicus<br><br>PBN Friday</td>
      <td>Howard Dicus<br>PNB FRIDAY</td>
      <td>0.333333</td>
      <td>0.125000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-848pk821 (4 rows)</td>
      <td>619386</td>
      <td>Jenny Strand<br><br>Visitor</td>
      <td>```<br>Jenny Strand Visitor<br>```</td>
      <td>0.476190</td>
      <td>0.476190</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-848pk821 (4 rows)</td>
      <td>975509</td>
      <td>Matt Catingub</td>
      <td>MATT CATINGUB</td>
      <td>0.769231</td>
      <td>0.000000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-848pk821 (4 rows)</td>
      <td>1342376</td>
      <td>Nancy Wong<br><br>Postal Service Hawaii</td>
      <td>Nancy Wong<br>Postal Service Hawaii</td>
      <td>0.030303</td>
      <td>0.030303</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-84zgn1v5 (3 rows)</td>
      <td>582149</td>
      <td>Greg O'Donnell<br><br>CEO<br><br>Damien School</td>
      <td>GREG O'DONNELL<br>CEO DAMIEN SCHOOL</td>
      <td>0.647059</td>
      <td>0.088235</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-84zgn1v5 (3 rows)</td>
      <td>966266</td>
      <td>Marsha Bemko<br><br>Producer<br><br>Antiques Road Show</td>
      <td>MARSHA BEMKO<br>PRODUCER<br>ANTIQUES ROAD SHOW</td>
      <td>0.738095</td>
      <td>0.047619</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-84zgn1v5 (3 rows)</td>
      <td>1335903</td>
      <td>John Aeto<br><br>Radio Executive</td>
      <td>JOHN AETO<br>RADIO EXECUTIVE</td>
      <td>0.730769</td>
      <td>0.038462</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-86b2rm9c (4 rows)</td>
      <td>247881</td>
      <td>Nate Smith<br><br>CEO<br><br>Oceanic Cablevision</td>
      <td>Nate Smith<br>CEO<br>Oceanic Cablevision</td>
      <td>0.055556</td>
      <td>0.055556</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-86b2rm9c (4 rows)</td>
      <td>616149</td>
      <td>Mark Hudson<br><br>USDA Honolulu</td>
      <td>MARK HUDSON<br>USDA HONOLULU</td>
      <td>0.615385</td>
      <td>0.038462</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-86b2rm9c (4 rows)</td>
      <td>1330130</td>
      <td>John Black<br><br>Hawaii Architect</td>
      <td>JOHN BLACK<br>HAWAII ARCHITECT</td>
      <td>0.750000</td>
      <td>0.035714</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-86b2rm9c (4 rows)</td>
      <td>1376777</td>
      <td>Amy Blagriff<br><br>American Institute Of Architects</td>
      <td>AMY BLAGRIFF<br>AMERICAN INSTITUTE OF ARCHITECTS</td>
      <td>0.760870</td>
      <td>0.021739</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-88cfxzgp (2 rows)</td>
      <td>331031</td>
      <td>Paul Brewbaker<br><br>Chief Economist<br><br>Bank of Hawaii</td>
      <td>Paul Brewbaker<br>Chief Economist<br>Bank of Hawaii</td>
      <td>0.042553</td>
      <td>0.042553</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-88cfxzgp (2 rows)</td>
      <td>1152753</td>
      <td>Beth Busch<br><br>Executive Director<br><br>Jobquest</td>
      <td>Beth Busch<br>Executive Director<br>JOBQUEST</td>
      <td>0.225000</td>
      <td>0.050000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-89r22hxx (3 rows)</td>
      <td>243877</td>
      <td>Rex Johnson<br><br>CEO<br><br>Hawaii Tourism Authority</td>
      <td>REX JOHNSON<br>CEO<br>HAWAII TOURISM AUTHORITY</td>
      <td>0.690476</td>
      <td>0.047619</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-89r22hxx (3 rows)</td>
      <td>645512</td>
      <td>Jim Ueno<br><br>Aloha Street</td>
      <td>JIM UENO<br>ALOHA STREET</td>
      <td>0.681818</td>
      <td>0.045455</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-89r22hxx (3 rows)</td>
      <td>1016650</td>
      <td>Brent Kunimoto<br><br>Diamond Bakery</td>
      <td>Brent Kunimoto<br>Diamond Bakery</td>
      <td>0.033333</td>
      <td>0.033333</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-913n63bg (2 rows)</td>
      <td>281281</td>
      <td>Sam Shomaker<br><br>Interim Dean<br><br>John A. Burns School of Medicine</td>
      <td>SAM SHOMAKER<br>INTERIM DEAN<br>JOHN A. BURNS SCHOOL OF MEDICINE</td>
      <td>0.683333</td>
      <td>0.033333</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-913n63bg (2 rows)</td>
      <td>559126</td>
      <td>Steve Little<br><br>Director<br><br>Honolulu Academy of Arts</td>
      <td>STEVE LITTLE<br>DIRECTOR<br>HONOLULU ACADEMY OF ARTS</td>
      <td>0.750000</td>
      <td>0.041667</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-92t4bjr9 (11 rows)</td>
      <td>98632</td>
      <td>DAN BOYLAN<br><br>Newsmakers</td>
      <td>DAN BOYLAN<br>NEWSMAKERS</td>
      <td>0.454545</td>
      <td>0.045455</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-92t4bjr9 (11 rows)</td>
      <td>177644</td>
      <td>RANDALL KUSAKA (D)<br><br>State Rep. Dist. 33 Candidate<br><br>Red Hill, Halawa Heights, Pearlridge, Aiea</td>
      <td>RANDALL KUSAKA<br>(D)<br>State Rep.<br>Dist. 33 Candidate<br>Red Hill, Halawa Heights, Pearlridge, Aiea</td>
      <td>0.043011</td>
      <td>0.043011</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-92t4bjr9 (11 rows)</td>
      <td>196129</td>
      <td>BLAKE OSHIRO (D)<br><br>State Rep. Dist. 33 Candidate<br><br>Red Hill, Halawa Heights, Pearlridge, Aiea</td>
      <td>```<br>BLAKE OSHIRO (D)<br>State Rep. DIST. 33 CANDIDATE<br>Red Hill, Halawa Heights, Pearlridge, Aiea<br>```</td>
      <td>0.230769</td>
      <td>0.109890</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-92t4bjr9 (11 rows)</td>
      <td>452886</td>
      <td>RANDALL KUSAKA (D)<br><br>State Rep. Dist. 33 Candidate<br><br>Red Hill, Halawa Heights, Pearlridge, Aiea</td>
      <td>RANDALL KUSAKA (D)<br>State Rep., Dist. 33 Candidate<br>Red Hill, Halawa Heights, Pearlridge, Aica</td>
      <td>0.043011</td>
      <td>0.043011</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-92t4bjr9 (11 rows)</td>
      <td>509510</td>
      <td>BLAKE OSHIRO (D)<br><br>State Rep. Dist. 33 Candidate<br><br>Red Hill, Halawa Heights, Pearlridge, Aiea</td>
      <td>Blake Oshiro (D)<br>State Rep.<br>Dist. 33 Candidate<br>Red Hill, Halawa Heights, Pearlridge, Aiea</td>
      <td>0.131868</td>
      <td>0.032967</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-92t4bjr9 (11 rows)</td>
      <td>774408</td>
      <td>RANDALL KUSAKA (D)<br><br>State Rep. Dist. 33 Candidate<br><br>Red Hill, Halawa Heights, Pearlridge, Aiea</td>
      <td>RANDALL KUSAKA (D)<br>State Rep. Dist. 33 Candidate<br>Red Hill, Halawa Heights, Pearlridge, Aica</td>
      <td>0.032258</td>
      <td>0.032258</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-92t4bjr9 (11 rows)</td>
      <td>961762</td>
      <td>EVE ANDERSON (R)<br><br>State Rep. Dist. 51 Candidate<br><br>Waimanalo, Keola Hills, Lanikai, Kailua, Enchanted Lake</td>
      <td>EVE ANDERSON (R)<br>State Rep. DIST. 51 CANDIDATE<br>WAIMANALO, KEOLU HILLS, LANIKAI, ENCANCED LAKE</td>
      <td>0.509615</td>
      <td>0.125000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-92t4bjr9 (11 rows)</td>
      <td>1028262</td>
      <td>JOE GOMES (R)<br><br>State Rep. Dist. 51 Candidate<br><br>Waimanalo, Keola Hills, Lanikai, Kailua, Enchanted Lake</td>
      <td>JOE GOMES (R)<br>State Rep., Dist. 51 Candidate<br>Waimanalo, Kekolu Hills, Lanikai, Enchanted Lake</td>
      <td>0.128713</td>
      <td>0.128713</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-92t4bjr9 (11 rows)</td>
      <td>1215015</td>
      <td>EVE ANDERSON (R)<br><br>State Rep. Dist. 51 Candidate<br><br>Waimanalo, Keola Hills, Lanikai, Kailua, Enchanted Lake</td>
      <td>EVE ANDERSON (R)<br>State Rep. DIST. 51 CANDIDATE<br>WAIMANALO, KEOLU HILLS, LANIKAI, ENCANCED LAKE</td>
      <td>0.509615</td>
      <td>0.125000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-92t4bjr9 (11 rows)</td>
      <td>1548782</td>
      <td>JOE GOMES (R)<br><br>State Rep. Dist. 51 Candidate<br><br>Waimanalo, Keola Hills, Lanikai, Kailua, Enchanted Lake</td>
      <td>JOE GOMES (R)<br>STATE REP., DIST. 51 CANDIDATE<br>WAIMANALO, KEOLU HILLS, LANIKAI, ENCANCED LAKE</td>
      <td>0.594059</td>
      <td>0.138614</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-92t4bjr9 (11 rows)</td>
      <td>1633634</td>
      <td>EVE ANDERSON (R)<br><br>State Rep. Dist. 51 Candidate<br><br>Waimanalo, Keola Hills, Lanikai, Kailua, Enchanted Lake</td>
      <td>EVE ANDERSON (R)<br>State Rep. DIST. 51 CANDIDATE<br>WAIMANALO, KEOLU HILLS, LANIKAI, KAULA, ENCHANTED LAKE</td>
      <td>0.490385</td>
      <td>0.048077</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-92t4bjs1 (5 rows)</td>
      <td>206640</td>
      <td>Glenn Hong<br><br>President<br><br>Young Brothers</td>
      <td>GLENN HONG<br>PRESIDENT<br>YOUNG BROTHERS</td>
      <td>0.756757</td>
      <td>0.054054</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-92t4bjs1 (5 rows)</td>
      <td>476643</td>
      <td>Russell Kokubun<br><br>State Senator</td>
      <td>RUSSELL KOKUBUN<br>STATE SENATOR</td>
      <td>0.766667</td>
      <td>0.033333</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-92t4bjs1 (5 rows)</td>
      <td>811512</td>
      <td>Toru Hamayasu<br><br>Honolulu Dept. of Transportation Services</td>
      <td>TORU HAMAYASU<br>HONOLULU DEPT. OF TRANSPORTATION SERVICES</td>
      <td>0.767857</td>
      <td>0.017857</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-92t4bjs1 (5 rows)</td>
      <td>851151</td>
      <td>Mark Schiebe<br><br>Parson Brinkerhoff</td>
      <td>MARK SCHIEBE<br>PARSON BRINKERHOFF</td>
      <td>0.781250</td>
      <td>0.031250</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-92t4bjs1 (5 rows)</td>
      <td>1204404</td>
      <td>Maile Meyer<br><br>Entrepreneur</td>
      <td>MAILE MEYER<br>ENTREPRENEUR</td>
      <td>0.800000</td>
      <td>0.040000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-945qg46k (3 rows)</td>
      <td>275642</td>
      <td>Thom Nulty<br><br>Aloha Airlines</td>
      <td>Thom Nulty<br>Aloha Airlines</td>
      <td>0.038462</td>
      <td>0.038462</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-945qg46k (3 rows)</td>
      <td>570137</td>
      <td>Emy Yamauchi-Wong<br><br>Altres Staffing</td>
      <td>```<br>Emy Yamauchi-Wong<br>Altres Staffing<br>```</td>
      <td>0.264706</td>
      <td>0.264706</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-945qg46k (3 rows)</td>
      <td>1169503</td>
      <td>Jerry Linville<br><br>Hawaii Marketing Alliance</td>
      <td>JERRY LINVILLE<br>HAWAII MARKETING ALLIANCE</td>
      <td>0.780488</td>
      <td>0.024390</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-945qg479 (2 rows)</td>
      <td>861628</td>
      <td>Peter Vincent<br><br>President<br><br>AIA Hawaii</td>
      <td>```<br>PETER VINCENT<br>PRESIDENT<br>AIA HAWAII<br>```</td>
      <td>0.916667</td>
      <td>0.277778</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-945qg479 (2 rows)</td>
      <td>1061128</td>
      <td>Blenn Fujimoto<br><br>Vice Chairman<br><br>Central Pacific Bank</td>
      <td>Blenn Fujimoto<br>Vice Chairman<br>Central Pacific Bank</td>
      <td>0.039216</td>
      <td>0.039216</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-945qg481 (4 rows)</td>
      <td>242509</td>
      <td>Bill Boyer<br><br>CEO, Mokulele Air</td>
      <td>BILL BOYER<br>CEO, MOKULELE AIR</td>
      <td>0.586207</td>
      <td>0.034483</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-945qg481 (4 rows)</td>
      <td>689156</td>
      <td>Robin Puanani Danner<br><br>Native Hawaiian Economic Alliance</td>
      <td>Robin Puuanani Danner<br>Native Hawaiian Economic Alliance</td>
      <td>0.036364</td>
      <td>0.036364</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-945qg481 (4 rows)</td>
      <td>995128</td>
      <td>Chuck Steilen<br><br>Dean of the College of Business Administration<br><br>Hawaiian Pacific University</td>
      <td>Chuck Steilen<br>Dean of the College of Business Administration<br>Hawaii Pacific University</td>
      <td>0.044444</td>
      <td>0.044444</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-945qg481 (4 rows)</td>
      <td>1362262</td>
      <td>Yuki Kitagawa<br><br>Former Agriculture Chairman</td>
      <td>YUKI KITAGAWA<br>FORMER AGRICULTURE CHAIRMAN</td>
      <td>0.785714</td>
      <td>0.023810</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-94vhhwww (3 rows)</td>
      <td>279780</td>
      <td>Chad Jensen<br><br>ARDA Hawaii</td>
      <td>```<br>CHAD JENSEN<br>ARDA HAWAII<br>```</td>
      <td>0.916667</td>
      <td>0.375000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-94vhhwww (3 rows)</td>
      <td>1313780</td>
      <td>Barbara Campbell<br><br>VP<br><br>Outrigger</td>
      <td>```<br>BARBARA CAMPBELL<br>VP OUTTRIGGER<br>```</td>
      <td>1.064516</td>
      <td>0.387097</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-94vhhwww (3 rows)</td>
      <td>1327761</td>
      <td>Karen Winpenny<br><br>Event Coordinator</td>
      <td>Karen Wippenny<br>Event Coordinator</td>
      <td>0.060606</td>
      <td>0.060606</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-95j9kphn (4 rows)</td>
      <td>246513</td>
      <td>Roger Kaiwi<br><br>Captain Cook Coffee Co.</td>
      <td>ROGER KAWI<br>Captain Cook Coffee Co.</td>
      <td>0.250000</td>
      <td>0.055556</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-95j9kphn (4 rows)</td>
      <td>348782</td>
      <td>Jim Wayman<br><br>Hawaii Coffee Co.</td>
      <td>JIM WAYMAN<br>HAWAII COFFEE CO.</td>
      <td>0.655172</td>
      <td>0.034483</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-95j9kphn (4 rows)</td>
      <td>764398</td>
      <td>Wayne Parsons<br><br>Hawaii State Bar Association</td>
      <td>WAYNE PARSONS<br>HAWAII STATE BAR ASSOCIATION</td>
      <td>0.744186</td>
      <td>0.023256</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-95j9kphn (4 rows)</td>
      <td>1313380</td>
      <td>Andrew Rossiter<br><br>Director<br><br>Waikiki Aquarium</td>
      <td>ANDREW ROSSITER<br>DIRECTOR<br>WAIKI AQUARIUM</td>
      <td>0.790698</td>
      <td>0.093023</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-95w6mkcb (4 rows)</td>
      <td>99266</td>
      <td>Howard Dicus<br><br>PBN Friday</td>
      <td>Howard Dicus<br>PNB FRIDAY</td>
      <td>0.333333</td>
      <td>0.125000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-95w6mkcb (4 rows)</td>
      <td>245012</td>
      <td>Nick Buchanan<br><br>Waikiki Watermark</td>
      <td>NICK BUCHANAN<br>WAIKI WATERMARK</td>
      <td>0.781250</td>
      <td>0.093750</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-95w6mkcb (4 rows)</td>
      <td>541775</td>
      <td>Pat Bustamente<br><br>CEO, Pacific LightNet</td>
      <td>PAT BUSTAMANTE<br>CEO, PACIFIC LIGHTNET</td>
      <td>0.648649</td>
      <td>0.054054</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-95w6mkcb (4 rows)</td>
      <td>1244645</td>
      <td>Steve Jarchow<br><br>CEO, Regent Entertainment</td>
      <td>Steve Jarchow<br>CEO, Regent Entertainment</td>
      <td>0.025000</td>
      <td>0.025000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-9673nggn (4 rows)</td>
      <td>265399</td>
      <td>Joe Toy<br><br>CEO<br><br>HOSPITALITY ADVISORS</td>
      <td>JOE TOY<br>CEO<br>HOSPITALITY ADVISORS</td>
      <td>0.176471</td>
      <td>0.058824</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-9673nggn (4 rows)</td>
      <td>583650</td>
      <td>Bernard Ho<br><br>INTERIM CEO<br><br>DAMIEN SCHOOL</td>
      <td>BERNARD HO<br>INTERIM CEO<br>DAMIEN SCHOOL</td>
      <td>0.236842</td>
      <td>0.052632</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-9673nggn (4 rows)</td>
      <td>915015</td>
      <td>Kippen de Alba Chu<br><br>IOLANI PALACE</td>
      <td>Kippen de Alba Chu<br>Iolani Palace</td>
      <td>0.333333</td>
      <td>0.030303</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-9673nggn (4 rows)</td>
      <td>1243377</td>
      <td>John Howell<br><br>CEO<br><br>EASTER SEALS HAWAII</td>
      <td>JOHN HOWELL<br>CEO<br>EASTER SEALS HAWAII</td>
      <td>0.270270</td>
      <td>0.054054</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-977sr4x3 (11 rows)</td>
      <td>90390</td>
      <td>DAN BOYLAN<br><br>Newsmakers</td>
      <td>DAN BOYLAN<br>NEWSMAKERS</td>
      <td>0.454545</td>
      <td>0.045455</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-977sr4x3 (11 rows)</td>
      <td>235002</td>
      <td>CHARLOTTE NEKOTA (D)<br><br>State Rep. Dist. 39 Candidate<br><br>Wheeler-Mililiani</td>
      <td>CHARLOTTE NEKOTA (D)<br>State Rep. Dist. 39 Candidate<br>Wheeler-Mililani</td>
      <td>0.042857</td>
      <td>0.042857</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-977sr4x3 (11 rows)</td>
      <td>319253</td>
      <td>GUY ONTAI (R)<br><br>State Rep. Dist. 39 Candidate<br><br>Wheeler-Mililiani</td>
      <td>GUY ONTAI (R)<br>State Rep, Dist. 39 Candidate<br>Wheeler-Mifflani</td>
      <td>0.095238</td>
      <td>0.095238</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-977sr4x3 (11 rows)</td>
      <td>501768</td>
      <td>CHARLOTTE NEKOTA (D)<br><br>State Rep. Dist. 39 Candidate<br><br>Wheeler-Mililiani</td>
      <td>CHARLOTTE NEKOTA (D)<br>State Rep. Dist. 39 Candidate<br>WHEELER-MILLILANI</td>
      <td>0.228571</td>
      <td>0.057143</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-977sr4x3 (11 rows)</td>
      <td>637004</td>
      <td>GUY ONTAI (R)<br><br>State Rep. Dist. 39 Candidate<br><br>Wheeler-Mililiani</td>
      <td>GUY ONTAI (R)<br>State Rep., Dist. 39 Candidate<br>Wheeler-Mifflani</td>
      <td>0.095238</td>
      <td>0.095238</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-977sr4x3 (11 rows)</td>
      <td>993393</td>
      <td>JOE GOMES (R)<br><br>State Rep. Dist. 51 Candidate<br><br>Lanikai-Keolu Hills-Waimanalo</td>
      <td>JOE GOMES (R)<br>State Rep., Dist. 51<br>Candidate<br>Lanikai-Keolu Hills-Waimanalo</td>
      <td>0.053333</td>
      <td>0.053333</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-977sr4x3 (11 rows)</td>
      <td>1039907</td>
      <td>KENNY GOODENOW (D)<br><br>State Rep. Dist. 51 Candidate<br><br>Lanikai-Keolu Hills-Waimanalo</td>
      <td>KENNY GOODENROW (D)<br>State Rep. Dist. 51 Candidate<br>Lanikai-Keoluhills-Waimanalo</td>
      <td>0.062500</td>
      <td>0.050000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-977sr4x3 (11 rows)</td>
      <td>1168635</td>
      <td>JOE GOMES (R)<br><br>State Rep. Dist. 51 Candidate<br><br>Lanikai-Keolu Hills-Waimanalo</td>
      <td>JOE GOMES (R)<br>State Rep. Dist. 51 Candidate<br>Lanikai-Keolu Hills-Waimanalo</td>
      <td>0.026667</td>
      <td>0.026667</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-977sr4x3 (11 rows)</td>
      <td>1230397</td>
      <td>KENNY GOODENOW (D)<br><br>State Rep. Dist. 51 Candidate<br><br>Lanikai-Keolu Hills-Waimanalo</td>
      <td>KENNY GOODENROW (D)<br>State Rep., Dist. 51 Candidate<br>Lanikai-Keolu Hills-Waimanalo</td>
      <td>0.050000</td>
      <td>0.050000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-977sr4x3 (11 rows)</td>
      <td>1530631</td>
      <td>JOE GOMES (R)<br><br>State Rep. Dist. 51 Candidate<br><br>Lanikai-Keolu Hills-Waimanalo</td>
      <td>JOE GOMES (R)<br>State Rep., Dist. 51 Candidate<br>Lanikai-Keoluhills-Waimanalo</td>
      <td>0.066667</td>
      <td>0.053333</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-977sr4x3 (11 rows)</td>
      <td>1552019</td>
      <td>KENNY GOODENOW (D)<br><br>State Rep. Dist. 51 Candidate<br><br>Lanikai-Keolu Hills-Waimanalo</td>
      <td>KENNY GOODENROW (D)<br>State Rep., Dist. 51 Candidate<br>LANIKAI-KEOLU HILLS-WAIMANALO</td>
      <td>0.325000</td>
      <td>0.050000</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-977sr507 (3 rows)</td>
      <td>278512</td>
      <td>Roger Kaiwi<br><br>Captain Cook Coffee Co.</td>
      <td>ROGER KAWI<br>Captain Cook Coffee Co.</td>
      <td>0.250000</td>
      <td>0.055556</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-977sr507 (3 rows)</td>
      <td>697631</td>
      <td>Cary Tagawa<br><br>Actor</td>
      <td>Cary Tagawa<br>Actor</td>
      <td>0.055556</td>
      <td>0.055556</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-977sr507 (3 rows)</td>
      <td>1217651</td>
      <td>Uilani Mokiao<br><br>Pacific Handcrafters Guild</td>
      <td>Uilani Mokiao<br>Pacific Handcrafters Guild</td>
      <td>0.024390</td>
      <td>0.024390</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-977sr51z (3 rows)</td>
      <td>262896</td>
      <td>Ron Baird<br><br>EXECUTIVE DIRECTOR<br><br>NELHA</td>
      <td>RON BAIRD<br>EXECUTIVE DIRECTOR<br>NELHA</td>
      <td>0.222222</td>
      <td>0.055556</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-977sr51z (3 rows)</td>
      <td>578645</td>
      <td>Amy Hammond<br><br>MADE IN HAWAII FESTIVAL</td>
      <td>AMY HAMMOND<br>MADE IN HAWAII FESTIVAL</td>
      <td>0.250000</td>
      <td>0.027778</td>
    </tr>
    <tr>
      <td>cpb-aacip-225-977sr51z (3 rows)</td>
      <td>1230631</td>
      <td>Ona Marie Belmont<br><br>HAWAIIAN FUDGE SAUCE COMPANY</td>
      <td>Ona Marie Belmont<br>Hawaiian Fudge Sauce Company</td>
      <td>0.468085</td>
      <td>0.021277</td>
    </tr>
  </tbody>
</table>