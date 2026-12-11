"""Named sample presets. Values are examples for the write-up."""

PRESETS = {
    'Map Markers': 'Phasmophobia entry called Map Markers.',
    'Cursed Object': 'Preset Cursed Object on the Phasmophobia page.',
    'Ghost List': 'Ghost List for Phasmophobia.',
}


def names():
    return list(PRESETS)


def get(name):
    return PRESETS[name]
# 8698-fdf1
