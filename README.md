# Little Organ Book (Orgelbüchlein) Dataset

## Introduction
In music information processing research, well-developed data sets play an important role,
and the J.S. Bach four-part chorales dataset [1] available in the Music21 toolkit
is one of the most widely used in research on music generation and music analysis using computers. 
However, these four-part chorales are simple harmonizations of the chorale melodies, 
which alone cannot accommodate the diversity that real music should have.

J.S. Bach's Orgelbüchlein (Little Organ Book) is a collection of 45 pieces for solo organ based on the chorale melodies. 
Despite the same chorale melodies, the rich and varied characters of the pieces are more evident than in the four-part version. 
We have prepared machine-readable MusicXML scores of the Orgelbüchlein pieces (See the next section for details). 
We hope this dataset will contribute to addressing the issue of surface diversity intrinsic to music while using the accumulated research on four-part chorales.

Furthermore, the Orgelbüchlein is rich in expression, 
and its interpretation is beyond the scope of standard textbooks. 
Therefore, we have asked organ specialists to prepare a reference collection of examples of harmonic analyses to assist in considering and evaluating applied research using the computer. 
The harmonic analyses are embedded as lyric texts in the MusicXML scores. 

[1] Cuthbert MS, Ariza C, music21: a toolkit for computer-aided musicology and sym-bolic music data, 
In: Proceedings of the 11th International Society for Music Information Retrieval Conference (2010) 

## Preparing Machine-readable Scores in MusicXML Format
For the use of computational research, we prepared a set of machine-readable scores in MusicXML format.
We first obtained the PDF version of the scores from the International Music Score Library Project (IMSLP) / Petrucci Music Library 
( URL: https://imslp.org/wiki/Das_Orgel-Büchlein,_BWV_599-644_(Bach,_Johann_Sebastian) ) .
In particular, we used the version edited by Pierre Gouin, published by Montréal: Les Éditions Outremontaises 2008 ( Licence: Creative Commons Attribution Non-commercial 3.0 ), hosted by IMSLP.

We then converted the PDF scores to MusicXMLs by the service in MuseScore ( URL: https://musescore.org/ ) powered by the open-source Audiveris ( URL: https://github.com/Audiveris/audiveris ).
We manually corrected errors in the converted data and double-checked the results.
For the convenience of computational processing, we arranged the same voice part (analyzed manually) in the same "Voice" (as much as possible) and avoided cross-staff notation.
In addition, we always corrected notes by "actual" note values, which sometimes differ from the ones in the original score and often omit dots for readability for humans.

## Notes for the Reference Collection of Examples of Harmonic Analyses
This project offers an interpretation of J.S. Bach's Organ Pieces (Orgelbüchlein, BWV 599 - BWV 644) from the viewpoint of functional harmony theory. 
It aims to serve as a guide for modern listeners, accustomed to tonal music, to understand the chords and keys underlying the pieces and to recognize tonality. 
The objective is to contribute to the study of computational recognition of tonality and harmonic analysis.
However, it is important to note that this project does not view the Orgelbüchlein as entirely interpretable in terms of tonal music, 
as many pieces in the collection were composed in church modes. 
In addition, quite a few people may think that analyzing Bach's music within the framework of functional harmony is inadequate, 
as this concept was not established at the time of composition.
Indeed, while some pieces in the Orgelbüchlein are difficult to interpret as tonal music, others can be partially or fully interpreted as such. 
Nonetheless, we believe that our collection of harmonic analyses of the Orgelbüchlein will provide valuable insights into how modern audiences perceive tonality.

The harmonic analyses were conducted by a volunteer group of active organists experienced in improvised music (TOKIF, led by Hiroko Asai). 
It is important to note that these analyses were not carried out by musicologists; 
rather, they reflect the practicalities of how performers perceive tonalities.

When using these analyses, please consider the following:
- Each analysis represents one interpretation and does not claim to be the sole solution. 
Just as multiple interpretations are possible when parsing natural language, 
multiple interpretations of a single piece can also occur.

- It is not essential to distinguish between chords labeled as borrowed chords (e.g., a V-degree chord in the key of IV denoted as V/IV)
and chords in a different key, as they ultimately refer to the same chord. 
In practice, one or two consecutive chords outside of the key are often considered borrowed chords.

- All Roman numerals are capitalized. 
However, the IV and I degrees of major triads occurring in minor keys are marked with a plus sign to the right, 
while the use of chords in the parallel minor key rarely occurring in major keys is marked with a "m" sign.

- When encountering VII-degree chords in a "Sequenz" (e.g., a descending sequence of five degrees), 
we denote them as VII, otherwise they are denoted as V.

- The keys are written in German notation. 
Upper case letters refer to major keys and lower case letters to minor keys. 
Note in particular that B/b refers to B♭ major/minor, while H/h refers to B♮ major/minor.

- The key annotations do not always indicate modulation. 
A strict definition of modulation requires the presence of cadences, but chords in other keys can be used temporarily in a piece. 
Whether or not this should be considered a modulation is beyond the scope of this project; the analysis simply interprets the key and chords accordingly.

- Chords with weak function are represented as bracketed Roman numerals, while chords that are difficult to analyze are marked with parentheses.

- The harmonic analyses are embedded as lyric texts in the MusicXML scores. 
Since lyrics cannot be assigned to rests, symbols may be embedded across multiple parts with priority given to lower parts.

- The range of one chord symbol extends until the next chord symbol appears (regardless of parts or voices).

## Notes for the Harmonic Analysis in .rntxt Format
The .rntxt format files were automatically generated from the [analyses](#notes-for-the-reference-collection-of-examples-of-harmonic-analyses) by [convert_to_rntxt.py](convert_to_rntxt.py).
The quality of chords was set based on the scales of major and minor keys,
so that chords are composed of notes within the scale.
However, due to ambiguity in the II and VII intervals of minor keys,
these were checked and corrected manually after conversion.

### Revision Note (v2r1)

A minor revision was applied to the .rntxt analysis of BWV621 only.
In measures m0–m2, the symbol "NC" is used to indicate modal or non-functional
harmony where functional Roman numeral analysis is not applicable.
This revision affects only the .rntxt file; the MusicXML and PDF files remain unchanged.
The revised file is provided as BWV621_v2r1_analysis.rntxt, while the original
BWV621_v2_analysis.rntxt is retained for reproducibility.

## Data
[MusicXML](little-organ-book-mxl)

[.rntxt](little-organ-book-rntxt) (* converted from [analyses](#notes-for-the-reference-collection-of-examples-of-harmonic-analyses), See [Notes](#notes-for-the-harmonic-analysis-in-rntxt-format).)

[PDF](little-organ-book-pdf) (* converted from MusicXML)

## Funding
This dataset was created with support from JSPS KAKENHI Grant Number 16H01744.

## Copyright / Licence
© Les Éditions Outremontaises 2008 (Source of original PDF)

© H. Asai, Y. Gao, S. Shimosaka, S. Tojo, Y. Uehara 2022 (Adaptation: conversion to MusicXML, editing and annotation)

Licence: Creative Commons Attribution Non-commercial 3.0

