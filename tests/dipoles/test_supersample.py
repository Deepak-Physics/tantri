from tantri.dipoles.supersample import get_supersample, SuperSample


def test_raw_supersample():
	# let's say we go really really slow
	dt = 1
	max_frequency = 0.0001

	assert get_supersample(max_frequency, dt) == SuperSample(1, 1)
