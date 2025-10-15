from pathlib import Path

import click
import music21 as m21
from music21.chord import Chord
from music21.note import Note, Rest
from music21.stream import Measure, Voice


KEY_DE2EN = {
    'c': 'c',
    'cis': 'c#',
    'des': 'db',
    'd': 'd',
    'dis': 'd#',
    'es': 'eb',
    'e': 'e',
    'f': 'f',
    'fis': 'f#',
    'ges': 'gb',
    'g': 'g',
    'gis': 'g#',
    'as': 'ab',
    'a': 'a',
    'ais': 'a#',
    'b': 'bb',
    'h': 'b',
    'his': 'b#',
    'ces': 'cb',
}

MAJOR = 'M'
MINOR = 'm'
DIM = 'dim'
AUG = 'aug'

MAJOR_SCALE_QUALITY = {
    'I': MAJOR,
    'II': MINOR,
    'III': MINOR,
    'IV': MAJOR,
    'V': MAJOR,
    'VI': MINOR,
    'VII': DIM
}

MINOR_SCALE_QUALITY = {
    'I': MINOR,
    'II': DIM,
    'III': MAJOR,  # not aug
    'IV': MINOR,
    'V': MAJOR,
    'VI': MAJOR,
    'VII': DIM
}


borrowed_degree2pc = {
    'major': {
        'I': 'C',
        'II': 'D',
        'III': 'E',
        'IV': 'F',
        'V': 'G',
        'VI': 'A',
        'VII': 'B'
    },
    'minor': {
        'I': 'A',
        'II': 'B',
        'III': 'C',
        'IV': 'D',
        'V': 'E',
        'VI': 'F',
        'VII': 'G'
    }
}


@click.group()
def cli():
    pass


@cli.command()
@click.option('-i', '--input_dir')
@click.option('-o', '--output_dir')
def to_rntxt(input_dir, output_dir):
    input_dir = Path(input_dir)
    output_dir = Path(output_dir)

    if not output_dir.is_dir():
        output_dir.mkdir()

    for mxl in sorted(list(input_dir.glob('*.musicxml'))):
        print(mxl)
        score = m21.converter.parse(mxl)
        raw_ann = {}
        timesig_measures = {}
        # gather raw analysis
        for pi, part in enumerate(score.parts):
            for m in part.getElementsByClass(Measure):
                if m.measureNumber not in timesig_measures:
                    timesig_measures[m.measureNumber] = m.getContextByClass('TimeSignature')
                else:
                    assert m.getContextByClass('TimeSignature') == timesig_measures[m.measureNumber]
                m_iter = [v for v in m.getElementsByClass(Voice)]
                if bool(m.elements):
                    m_iter += [m]
                for vi, v in enumerate(m_iter):
                    for n in [vn for vn in v.elements if isinstance(vn, Note) or isinstance(vn, Rest) or isinstance(vn, Chord)]:
                        if n.lyric is not None and bool(n.lyric):
                            if m.offset + n.offset in raw_ann:
                                assert raw_ann[m.offset + n.offset]['label'] == n.lyric
                                # print('Duplicated(overwrite): {} => {}, {}'.format(
                                #     raw_ann[m.offset + n.offset], m.offset, n.lyric))
                            raw_ann[m.offset + n.offset] = {
                                'time': m.offset + n.offset, 'm_number': m.number, 'm_paddingLeft': m.paddingLeft,
                                'm_offset': m.offset, 'n_offset': n.offset, 'beat': n.beat,
                                'label': n.lyric
                            }

        # sort
        raw_ann = sorted(raw_ann.items(), key=lambda x: x[0])

        # generate rntxt
        timesig = [v for v in list(set(timesig_measures.values())) if v is not None]
        assert len(timesig) == 1
        timesig = timesig[0]

        if timesig.denominator in [2, 4]:
            beat_paddingLeft = raw_ann[0][1]['m_paddingLeft'] * (timesig.denominator / 4.0)
            max_beat = timesig.numerator + 1.0
            offset_per_beat = 4.0 / timesig.denominator
        elif '{}/{}'.format(timesig.numerator, timesig.denominator) in ['3/8']:
            beat_paddingLeft = raw_ann[0][1]['m_paddingLeft'] / 0.5
            max_beat = timesig.numerator + 1.0
            offset_per_beat = 0.5
        elif '{}/{}'.format(timesig.numerator, timesig.denominator) in ['6/8', '12/8']:
            beat_paddingLeft = raw_ann[0][1]['m_paddingLeft'] / 1.5
            max_beat = timesig.numerator / 3.0 + 1.0
            offset_per_beat = 1.5
        else:
            raise NotImplementedError

        if (raw_ann[0][1]['beat'] - 1.0) < beat_paddingLeft:
            first_beat_offset = beat_paddingLeft
        else:
            first_beat_offset = 0.0

        output_file = output_dir / Path('{}_analysis.rntxt'.format(str(mxl.stem)[:-len('_score')]))
        w = output_file.open('w')
        w.write('Composer: Bach, Johann Sebastian\n')
        w.write('Title: {}\n'.format(mxl.name.split('_')[0]))
        w.write('Analyst: Little Organ Book Dataset. Please refer https://github.com/yui-u/little-organ-analyses\n')
        w.write('Note: version 2.0\n')
        w.write('\n')
        w.write('Time Signature: {}/{}'.format(timesig.numerator, timesig.denominator))

        key_name_raw = None
        cur_m_number = -1
        pre_offset, pre_measure, pre_beat = None, None, None
        # pre_rn = None
        for i, (offset, ann_v) in enumerate(raw_ann):
            labels = ann_v['label']
            assert labels.count('|') <= 1
            rns = []
            for label in labels.split('|'):
                label = label.replace('(', '').replace(')', '')

                if not bool(label):
                    # the case ()
                    continue

                assert label.count(':') <= 1
                if ':' in label:
                    key_name_raw = label.split(':')[0]
                    if key_name_raw[0].islower():
                        # minor
                        key_name_processed = KEY_DE2EN[key_name_raw.lower()]
                    else:
                        # major
                        key_name_processed = KEY_DE2EN[key_name_raw.lower()].capitalize()
                else:
                    key_name_processed = None

                assert key_name_raw is not None
                rn = label.split(':')[-1]

                if '/' in rn:
                    rn = rn.split('/')
                    assert 2 == len(rn)
                    rn, borrowed_key = rn[0], rn[1]
                    if key_name_raw[0].islower():
                        # minor
                        if MINOR == MINOR_SCALE_QUALITY[borrowed_key.upper()]:
                            borrowed_key = borrowed_key.lower()
                        elif DIM == MINOR_SCALE_QUALITY[borrowed_key.upper()]:
                            borrowed_key = borrowed_key.lower()
                        else:
                            assert MAJOR == MINOR_SCALE_QUALITY[borrowed_key.upper()]  # not dim
                            borrowed_key = borrowed_key.upper()
                    else:
                        # major
                        if MINOR == MAJOR_SCALE_QUALITY[borrowed_key.upper()]:
                            borrowed_key = borrowed_key.lower()
                        else:
                            assert MAJOR == MAJOR_SCALE_QUALITY[borrowed_key.upper()]  # not dim
                            borrowed_key = borrowed_key.upper()
                else:
                    borrowed_key = None

                if 'm' in rn:
                    rn = rn.replace('m', '').lower()
                elif '+' in rn:
                    rn = rn.replace('+', '').upper()
                else:
                    if key_name_raw[0].islower():
                        # minor
                        if MINOR == MINOR_SCALE_QUALITY[rn.upper()]:
                            rn = rn.lower()
                        elif DIM == MINOR_SCALE_QUALITY[rn.upper()]:
                            rn = rn.lower() + 'o'
                        else:
                            assert MAJOR == MINOR_SCALE_QUALITY[rn.upper()]
                            rn = rn.upper()
                    else:
                        # major
                        if MINOR == MAJOR_SCALE_QUALITY[rn.upper()]:
                            rn = rn.lower()
                        elif DIM == MAJOR_SCALE_QUALITY[rn.upper()]:
                            rn = rn.lower() + 'o'
                        else:
                            assert MAJOR == MAJOR_SCALE_QUALITY[rn.upper()]
                            rn = rn.upper()

                borrowed_key_label = '/{}'.format(borrowed_key) if borrowed_key is not None else ''
                if key_name_processed is not None:
                    rn = '{}: '.format(key_name_processed) + rn + borrowed_key_label
                else:
                    rn = rn + borrowed_key_label
                rns.append(rn)

            if cur_m_number != ann_v['m_number']:
                assert cur_m_number < ann_v['m_number']
                w.write('\nm{}'.format(ann_v['m_number']))
                cur_m_number = ann_v['m_number']

            beat = ann_v['beat']
            assert 1.0 <= beat
            if 0 == ann_v['m_number']:
                beat += first_beat_offset
            if (pre_offset is not None) and (pre_measure == ann_v['m_number']) and (1e-3 < abs((beat - pre_beat) - ((offset - pre_offset) / offset_per_beat))):
                assert pre_offset < offset
                beat = pre_beat + (offset - pre_offset) / offset_per_beat
                print('Inconsistent beat (m={}, pre-beat={}, cur-beat={}) was modified => new-cur-beat={}'.format(
                    ann_v['m_number'], pre_beat, round(float(ann_v['beat']), 3), beat))

            if not(abs(beat - 1.0) < 1e-7):
                # beat != 1
                w.write(' b{}'.format(round(float(beat), 3)))

            if bool(rns):
                if 1 == len(rns):
                    w.write(' {}'.format(rns[0]))
                else:
                    assert 2 == len(rns), (len(rns), rns)
                    w.write(' {} {}'.format(rns[0], rns[1]))
                # pre_rn = rns[-1]
            else:
                # the case ()
                pass
            pre_offset = offset
            pre_beat = beat
            pre_measure = ann_v['m_number']

        w.close()


if __name__ == '__main__':
    cli()
