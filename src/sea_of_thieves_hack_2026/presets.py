"""Named sample presets. Values are examples for the write-up."""

PRESETS = {
    'Cosmetic List': 'Preset Cosmetic List on the Sea of Thieves page.',
    'Chest Notes': 'Preset Chest Notes on the Sea of Thieves page.',
    'Voyage Tracker': 'Preset Voyage Tracker on the Sea of Thieves page.',
}


def names():
    return list(PRESETS)


def get(name):
    return PRESETS[name]
# page-a74n-310e01
