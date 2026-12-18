"""Regression and fault-injection tests for the standalone paper checker."""
from copy import deepcopy
from math import sqrt, pi, sin, dist
from unittest import TestCase, main
from unittest.mock import patch
import check as c


class Geometry(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = c.check()

    def setUp(self):
        self.record = deepcopy(c.obs)

    def rejects(self, reason):
        with patch.object(c, 'obs', self.record), self.assertRaisesRegex(ValueError, reason):
            c.check()

    def test_analytic_inner_tangent(self):
        t = self.report['V1'][0]
        self.assertAlmostEqual(t['D'], sqrt(2000))
        self.assertAlmostEqual(t['theta'], 33.434948823, places=8)
        self.assertLess(dist(self.record['chiral'][0]['nodes']['A1'][:2],
                             (10/sqrt(5), -20/sqrt(5))), 1e-10)
        self.assertEqual(sum(a.get('rejected', False) for a in self.report['V1']), 2)

    def test_displaced_tangent(self):
        self.record['chiral'][0]['nodes']['A3'][0] += .01
        self.rejects('V1 geometry')

    def test_period_mismatch(self):
        self.record['chiral'][1]['periods'][1][1] += .01
        self.rejects('V1 geometry')

    def test_zero_radius_is_rejected(self):
        del self.record['chiral'][-2]['rejected']
        self.rejects('zero dimension')

    def test_missing_edge(self):
        del self.record['edges']['arc']
        self.rejects('missing curve')

    def test_wrong_endpoint(self):
        self.record['edges']['line'][1][1] += .1
        self.rejects('line')

    def test_wrong_interior(self):
        self.record['edges']['wave1'][20][1] += .1
        self.rejects('wave1 interior')

    def test_bad_arc(self):
        self.record['edges']['arc'][2][1] += .05
        self.rejects('arc radius')

    def test_interval(self):
        a = self.report['V2']['wave1']
        self.assertAlmostEqual(a['wavelength'], sqrt(896)/.75)
        self.assertGreater(a['poly_length'], 30)
        self.assertEqual(self.report['V2_rejected'], [2, 3])

    def test_normalized_length(self):
        path = [(0, 0), (3, 0), (3, 1)]
        self.assertEqual(list(c.fracpath(path, 5)), [(0,0),(1,0),(2,0),(3,0),(3,1)])

    def test_invalid_sampling(self):
        for vertices, n in [([(0,0),(0,0)],5), ([(0,0),(1,1)],1),
                            ([(0,0)],2), ([(0,0),(1,float('nan'))],4)]:
            with self.assertRaises(ValueError):
                list(c.fracpath(vertices, n))

    def test_negative_control(self):
        controls = [a for a in self.report['V3'] if a['pair']=='straight control']
        self.assertEqual([a['n'] for a in controls], [201,401,801])
        for a in controls:
            self.assertLessEqual(a['end'], 1e-6)
            self.assertAlmostEqual(a['peak'], 2)
            self.assertEqual(a['locations'], [.25,.75])
        wave = self.record['seams']['sine']['upper']
        self.assertAlmostEqual(wave[64][1], wave[0][1])
        self.assertAlmostEqual(abs(wave[32][1]-wave[0][1]), 2)

    def test_seam_orientation(self):
        self.record['seams']['sine']['lower'].reverse()
        self.rejects('seam')

    def test_missing_seam(self):
        del self.record['seams']['sine']
        self.rejects('missing seam')

    def test_corrupted_seam(self):
        self.record['seams']['array']['upper'][42][1] += .03
        self.rejects('seam')

    def test_sample_convergence(self):
        errors = [x[1] for x in self.report['V3_resolution']]
        self.assertEqual(len(errors), 6)
        self.assertTrue(all(a>b for a,b in zip(errors,errors[1:])))
        self.assertAlmostEqual(errors[2], .000602135293, places=10)
        # Independent interpolation error at equal axial coordinates.
        for i in range(128):
            left = 2*pi*i/128
            actual = 2*sin(left+pi/128)
            linear = sin(left)+sin(left+2*pi/128)
            self.assertLessEqual(abs(actual-linear), pi**2/128**2)

    def test_missing_hole(self):
        self.record['section']['holes'] = 8
        self.rejects('V4 recorded topology')

    def test_wrong_placement(self):
        self.record['section']['placements'][0][4] = .1
        self.rejects('V4 placement')

    def test_density(self):
        self.assertAlmostEqual(self.report['rho_tonne_mm3'] * 1e12, 4420)


if __name__ == '__main__':
    main()
