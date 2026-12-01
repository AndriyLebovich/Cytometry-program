"""Regressions for real FCS PnN/PnS channel selection (Day 28)."""

import json
from pathlib import Path
import tempfile
import unittest

import flowio
import flowkit
import numpy as np

from backend.fcs_reader import apply_rectangular_gate, read_scatter_data


class ManualChannelTests(unittest.TestCase):
    def test_pns_labels_do_not_change_scatter_or_gate_membership(self):
        # Empty, distinct and repeated PnS labels exercise partial MultiIndex
        # selections, including a mixed Series/DataFrame pair.
        for labels in [None, ['', 'marker', 'other'], ['same', 'same', 'other']]:
            with self.subTest(pns=labels), tempfile.TemporaryDirectory() as directory:
                path = str(Path(directory) / 'channels.fcs')
                events = [[1, 10, 100], [3, 30, 300], [5, 50, 500]]
                with open(path, 'wb') as handle:
                    flowio.create_fcs(handle, np.ravel(events).tolist(),
                                      ['A', 'B', 'C'], opt_channel_names=labels)
                scatter = read_scatter_data(path, 'B', 'A')
                self.assertEqual(sorted(scatter['points'], key=lambda p: p['x']),
                                 [{'x': 10, 'y': 1}, {'x': 30, 'y': 3}, {'x': 50, 'y': 5}])
                gate = apply_rectangular_gate(path, 'B', 'A', 10, 30, 1, 3)
                self.assertEqual(gate['count'], 2)
                self.assertEqual(gate['total'], 3)
                self.assertEqual(gate['percentage'], 2 / 3 * 100)
                self.assertEqual(gate['selected_points'], [{'x': 10, 'y': 1}, {'x': 30, 'y': 3}])
                self.assertEqual(gate['selected_events'],
                                 [dict(zip(['A', 'B', 'C'], row)) for row in events[:2]])
                empty = apply_rectangular_gate(path, 'A', 'B', 100, 200, 100, 200)
                self.assertEqual(empty['count'], 0)
                self.assertEqual(empty['selected_events'], [])
                same_axis = apply_rectangular_gate(path, 'B', 'B', 10, 30, 30, 50)
                self.assertEqual(same_axis['selected_points'], [{'x': 30, 'y': 30}])
                with self.assertRaises((ValueError, KeyError)):
                    read_scatter_data(path, 'missing', 'A')
                json.dumps(gate, allow_nan=False)

    def test_large_labelled_file_gates_complete_data_not_scatter_sample(self):
        with tempfile.TemporaryDirectory() as directory:
            path = str(Path(directory) / 'large.fcs')
            values = np.arange(12001, dtype=float)
            with open(path, 'wb') as handle:
                flowio.create_fcs(handle, np.column_stack([values, values * 2]).ravel().tolist(),
                                  ['A', 'B'], opt_channel_names=['marker A', 'marker B'])
            sample = flowkit.Sample(path)
            scatter = read_scatter_data(path, 'A', 'B')
            self.assertEqual(len(scatter['points']), 10000)
            np.testing.assert_equal(
                [[p['x'], p['y']] for p in scatter['points']],
                sample.get_events(source='raw', subsample=True))
            gate = apply_rectangular_gate(path, 'A', 'B', 0, 12000, 0, 24000)
            self.assertEqual(gate['count'], 12001)
            self.assertEqual(len(gate['selected_events']), 12001)
            self.assertEqual(gate['selected_events'][-1], {'A': 12000, 'B': 24000})


if __name__ == '__main__':
    unittest.main()
