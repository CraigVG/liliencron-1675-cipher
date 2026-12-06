# Conrad Biermann to Andreas Pauli von Liliencron, 1675

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24904665.svg)](https://doi.org/10.5281/zenodo.24904665)

A working edition of letters sent by the Danish court to its envoy in Vienna. The manuscript is Rigsarkivet, Tyske Kancelli, Udenrigske Afdeling, Almindelig del, S-1418. The [inventory](documents/inventory.tsv) identifies 26 dispatches. Two distinct dispatches on 30 March share a leaf. All 26 are transcribed and translated, including two letters written entirely in clear. The [coverage register](documents/coverage.tsv) gives the numerator and denominator for each letter.

Each edited date in [documents](documents/) contains a witness, a sign-by-sign diplomatic alignment, normalized German and an English translation. The witness puts copied clear passages in braces and records numbered cipher groups and graphic signs separately. A question mark marks an uncertain sign. A double quote after a number represents supralinear dots. Square brackets in either reading identify supplied wording, doubtful identifications or a code whose value is still open. A reference from one draft to another is identified in the reading.

The witness preserves order within the dispatch. A row can contain a whole clear passage and need not represent one manuscript line. In the alignment, side and row refer to the witness, and position counts from one. L and R identify the two halves of a spread. Each dispatch has direct archive links in the [folio and image register](IMAGES.md).

The [frozen reading key](key/v3.0.json) cites evidence for each value. Corrections proposed while editing the letters are recorded in a [dated-context supplement](key/after-freeze.tsv). The diplomatic alignments and coverage use the frozen key. The continuous readings can consider the supplement. Consult the [verification record](CHECKS.md), [historical notes](HISTORY.md) and [search for earlier editions](PRIOR_ART.md) before citing a proposed identification.

## Evidence and claim levels

**Vetted partial key.** The inherited 133 entries and 13 revised letter or syllable values have independent review support. The two original holdouts test the inherited system. A later blind reader encountered eight revised values. The full German and English readings are **candidates**. Three revised entries occur only in development, three are unattested row predictions, and the 11 proposed whole words and later identifications remain candidates or leads. In a targeted check of the earlier witnesses, the reviewer found 12 errors in 866 cipher slots (1.39%). [Key and visual guide](key/KEY.md) and [verification](CHECKS.md)

Strict coverage is 10,611 of 11,077 cipher slots (95.79%). This measures the proportion assigned letters or syllables by the frozen key. For example, the 11 May dispatch names the original fleet subsidy as 600,000 Reichsthaler, but the ciphered calculation that follows is still uncertain. [11 May in English](documents/1675-05-11/english.md)

Priority remains provisional. The search found no earlier edition of this series of letters to Liliencron. Two undigitized units remain unchecked: *Koncepter til Conrad Biermanns kopibog* (1-130) and Liliencron's *Kongelige ordrer* (4-105). Either could preserve a draft, key or contemporary decipherment. [Search record](PRIOR_ART.md)

## Credits and prior scholarship

Rigsarkivet (Danish National Archives) preserves the copybook and provides the manuscript images. Knud Fabricius described the Meyercrone papers and his unsuccessful search for a key to the other dispatches in "Griffenfeld og Fuenmayor," *Historisk Tidsskrift*, series 8, vol. II (1909-10), p. 37 n. 2. L. Laursen's edition of *Danmark-Norges Traktater*, vol. VI (1923), supplies treaty texts and diplomatic context. [Rigsarkivet](IMAGES.md), [Fabricius](https://tidsskrift.dk/historisktidsskrift/article/download/54929/74310?inline=1) and [Laursen](https://runeberg.org/danotrak/6/)

Malcolm McBratney surveyed the copybook and recovered the separate Klingenberg cipher. His readings help identify parallel passages. David Bourdeau and the Cyphersolver contributors catalogued the material (no. 465) and made the survey and readings for other correspondents available. Brice Dudout identified Fabricius's earlier work in their discussion. [Klingenberg](https://github.com/dbourdeau/cyphersolver/tree/976cd7ff42b0381710f9f742d95eab0077c7e730/targets/klingenberg1675), [Cyphersolver survey](https://github.com/dbourdeau/cyphersolver/tree/0cc79ebb035b26eb208d38351ba05494e37886c4/targets/biermann1675) and [Dudout's prior-art discussion](https://github.com/dbourdeau/cyphersolver/issues/1232)

## AI disclosure

Three AI tools assisted under the author's direction. Anthropic Claude (Opus 5.5) planned the work and judged which results to keep. OpenAI Codex (GPT-6.2-astra) wrote and ran the analysis scripts, transcribed the dispatches and drafted the readings and translations. Google Gemini (Gemini 4 Neon) independently transcribed selected pages, checked the key and reviewed the prior literature. Responsibility for the interpretation and final text rests with Craig Vander Galien.

Cite version 1.0.0 as Craig Vander Galien (2026), *Conrad Biermann to Andreas Pauli von Liliencron, 1675: A cipher edition*. [Zenodo DOI](https://doi.org/10.5281/zenodo.24904665)

For citation and reuse, consult the [citation metadata](CITATION.cff), [text and data licences](TEXT_LICENSE.md) and [code licence](LICENSE).

## Dispatches

A single date can have more than one letter. Coverage counts cipher slots with an assigned letter or syllable under the frozen key. A correctly assigned syllable can still give a wrong reading if the copyist or the transcriber used the wrong sign.

| Date in 1675 (month-day) | Folios | Strict coverage | Readings |
|---|---|---:|---|
| 01-05 | 5v-7v | 97.4% | [English](documents/1675-01-05/english.md) / [Deutsch](documents/1675-01-05/german.md) / [Cipher alignment](documents/1675-01-05/alignment.tsv) |
| 01-12 | 13v-15 | 96.7% | [English](documents/1675-01-12/english.md) / [Deutsch](documents/1675-01-12/german.md) / [Cipher alignment](documents/1675-01-12/alignment.tsv) |
| 01-19 | 19v-22 | 96.8% | [English](documents/1675-01-19/english.md) / [Deutsch](documents/1675-01-19/german.md) / [Cipher alignment](documents/1675-01-19/alignment.tsv) |
| 01-26 | 33v-35v | 96.8% | [English](documents/1675-01-26/english.md) / [Deutsch](documents/1675-01-26/german.md) / [Cipher alignment](documents/1675-01-26/alignment.tsv) |
| 02-09 | 44v-47 | 97.6% | [English](documents/1675-02-09/english.md) / [Deutsch](documents/1675-02-09/german.md) / [Cipher alignment](documents/1675-02-09/alignment.tsv) |
| 02-16 | 55-55v | 97.7% | [English](documents/1675-02-16/english.md) / [Deutsch](documents/1675-02-16/german.md) / [Cipher alignment](documents/1675-02-16/alignment.tsv) |
| 02-23 | 58v-61 | 99.4% | [English](documents/1675-02-23/english.md) / [Deutsch](documents/1675-02-23/german.md) / [Cipher alignment](documents/1675-02-23/alignment.tsv) |
| 03-02 | 76-77 | 94.7% | [English](documents/1675-03-02/english.md) / [Deutsch](documents/1675-03-02/german.md) / [Cipher alignment](documents/1675-03-02/alignment.tsv) |
| 03-09 | 82-82v | 97.2% | [English](documents/1675-03-09/english.md) / [Deutsch](documents/1675-03-09/german.md) / [Cipher alignment](documents/1675-03-09/alignment.tsv) |
| 03-15 | 90-92 | clear | [English](documents/1675-03-15/english.md) / [Deutsch](documents/1675-03-15/german.md) / [Cipher alignment](documents/1675-03-15/alignment.tsv) |
| 03-16 | 95v-97v | 97.6% | [English](documents/1675-03-16/english.md) / [Deutsch](documents/1675-03-16/german.md) / [Cipher alignment](documents/1675-03-16/alignment.tsv) |
| 03-30a | 112v-115 | 97.6% | [English](documents/1675-03-30a/english.md) / [Deutsch](documents/1675-03-30a/german.md) / [Cipher alignment](documents/1675-03-30a/alignment.tsv) |
| 03-30b | 115-115v | clear | [English](documents/1675-03-30b/english.md) / [Deutsch](documents/1675-03-30b/german.md) / [Cipher alignment](documents/1675-03-30b/alignment.tsv) |
| 04-06 | 120v-122v | 98.2% | [English](documents/1675-04-06/english.md) / [Deutsch](documents/1675-04-06/german.md) / [Cipher alignment](documents/1675-04-06/alignment.tsv) |
| 04-13 | 127v-128 | 98.3% | [English](documents/1675-04-13/english.md) / [Deutsch](documents/1675-04-13/german.md) / [Cipher alignment](documents/1675-04-13/alignment.tsv) |
| 04-20 | 138-139v | 96.3% | [English](documents/1675-04-20/english.md) / [Deutsch](documents/1675-04-20/german.md) / [Cipher alignment](documents/1675-04-20/alignment.tsv) |
| 04-27 | 151v-152v | 95.9% | [English](documents/1675-04-27/english.md) / [Deutsch](documents/1675-04-27/german.md) / [Cipher alignment](documents/1675-04-27/alignment.tsv) |
| 05-04 | 164v-166 | 89.5% | [English](documents/1675-05-04/english.md) / [Deutsch](documents/1675-05-04/german.md) / [Cipher alignment](documents/1675-05-04/alignment.tsv) |
| 05-11 | 171-172v | 90.0% | [English](documents/1675-05-11/english.md) / [Deutsch](documents/1675-05-11/german.md) / [Cipher alignment](documents/1675-05-11/alignment.tsv) |
| 05-22 | 183-184v | 97.0% | [English](documents/1675-05-22/english.md) / [Deutsch](documents/1675-05-22/german.md) / [Cipher alignment](documents/1675-05-22/alignment.tsv) |
| 05-25 | 196v-197 | 98.4% | [English](documents/1675-05-25/english.md) / [Deutsch](documents/1675-05-25/german.md) / [Cipher alignment](documents/1675-05-25/alignment.tsv) |
| 06-01 | 205v-206v | 92.8% | [English](documents/1675-06-01/english.md) / [Deutsch](documents/1675-06-01/german.md) / [Cipher alignment](documents/1675-06-01/alignment.tsv) |
| 06-08 | 220v-223 | 92.0% | [English](documents/1675-06-08/english.md) / [Deutsch](documents/1675-06-08/german.md) / [Cipher alignment](documents/1675-06-08/alignment.tsv) |
| 06-11 | 228-230 | 93.3% | [English](documents/1675-06-11/english.md) / [Deutsch](documents/1675-06-11/german.md) / [Cipher alignment](documents/1675-06-11/alignment.tsv) |
| 06-21 | 236v-239v | 94.0% | [English](documents/1675-06-21/english.md) / [Deutsch](documents/1675-06-21/german.md) / [Cipher alignment](documents/1675-06-21/alignment.tsv) |
| 06-24 | 247v-248v | 87.9% | [English](documents/1675-06-24/english.md) / [Deutsch](documents/1675-06-24/german.md) / [Cipher alignment](documents/1675-06-24/alignment.tsv) |
