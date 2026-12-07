# Verification and limits

From the edition root, run the following with Python 3.11 or later. The full check runs offline using the standard library.

```sh
python3 -B code/reproduce.py
```

The command verifies the frozen key, both holdout witness digests and the independent review witness digest. It checks the side sequence against the inventory, rebuilds each sign alignment, compares the coverage and correction-support tables byte for byte, and recomputes the twelve permutation results. It prints the historical spot-check counts and checks each adjudicated reading against the current edition. The German and English continuous readings are editorial work. The program checks that both exist for each letter. It also regenerates the diplomatic cipher-word passages in each German reading from the addressed word ledger and checks every dispatch against the reviewed recount.

To examine one dispatch, run `python3 code/decode.py 1675-06-24 --reading` for the row-by-row decode or use `--words` for the graded German cipher passages. With neither flag the decoder writes the alignment as TSV. A clear passage in braces occupies one alignment position and contributes zero cipher slots. Strict coverage adds only accepted sign and syllable occurrences to the frozen matches on the revised witness. The denominator also includes unmapped signs, visibly uncertain readings and proposed whole words. The two letters entirely in clear have no percentage. [Coverage by dispatch](documents/coverage.tsv)

## Round-5 recount

Each [witness edit](evidence/round-5/witness_changes.tsv) specifies its date, manuscript address and old and new tokens. The [key decisions](evidence/round-5/key_changes.tsv) define the scope of each accepted value. The [slot ledger](evidence/round-5/slot_ledger.tsv) records local exceptions. A sure referent can still have probable wording, as with the three-word title for 40. The [word ledger](evidence/round-5/word_ledger.tsv) preserves the editorial divisions, supplied words and weakest applicable grade. The May 4 division *darzu zu* and the May 11 compound *Kriegschiffen* leave the pooled denominator unchanged. The reproduction counts strict slots from the generated alignments and sure words from the graded readings. It compares the results with the [reviewed recount](evidence/round-5/recount.tsv).

## Two letters reserved before key revision was tested

The initial training letters, 30 March, 21 June and the independently transcribed 22 May letter had already been seen during revision. The two fresh dispatches of 9 March and 13 April were selected in advance and transcribed after the key was frozen. The first-pass witnesses were hashed before decoding. The scoring script reads the preserved April holdout because round 5 changed V? to V at 132R.15.5. Neither contains one of the 19 revised values. These tests measure how well the inherited key transfers to fresh writing. [Protocol](evidence/protocol.md) and [witness digests](evidence/test.sha256)

The statistic is mean German character-trigram log likelihood. Clear passages, unknowns, conjectural words, uncertain signs and side boundaries break the scored spans. Each test uses 1,999 draws with seed 16750309. The controls permute sign assignments, shuffle signs within spans, substitute letters within vowel/consonant classes, or simulate length-matched French text. The French control compares the German-minus-French score. The observed score exceeded every control draw for each letter and for the pooled 247 mapped signs (321 trigrams). The plus-one probability is 0.0005 in each comparison. These tests share observations. [Full numerical results](evidence/scores.json) and [reference corpus sources and licences](code/inputs/SOURCES.md)

## Evidence for revised signs

Of the 19 revised letter and syllable values, 13 occur in 44 positions in the other post-freeze letters. The earlier count of 46 included two miscopied numbers. At 101L.18.1 the scan reads 484 (*na* in *Nachtruck*), and at 126R.6.10 it reads 485 (*ne* in *eynen Krieg*). Other post-freeze support for 434 is two occurrences and for 435 nine. The three development-only values and three unattested row interpolations are identified in the key guide. Run `python3 code/correction_support.py` to print the sign-by-sign count. [Support table](evidence/correction_support.tsv) and [key guide](key/KEY.md)

A separate Gemini review froze a transcription of five further sides before comparing the edition. It obtained 751 mapped slots out of 805 and independently encountered eight revised signs in 13 positions. Its wider collation of seven sides identified 12 transcription errors in 866 slots of the earlier edition (1.39%). This is a historical, targeted sample. The error rate of the corrected edition as a whole has not been measured. A wrong digit can still map to a valid syllable. [Independent blind transcript](evidence/blind_transcriptions.txt), [adjudication against the original edition](evidence/adjudication.tsv) and [current scan decisions](evidence/scan-decisions.tsv)

The earlier independent review of 22 May found that the key produced grammatical German while individual numbers, conjectural words and letterforms still admitted competing readings. The apparatus records the surviving disputes, including the two editorial repairs behind *abzustehen*. [22 May apparatus](documents/1675-05-22/apparatus.md)
