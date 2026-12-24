"""Read the source identified by the historical ledgers, checking both versions."""
from hashlib import sha256

SOURCE = 'Simulationa/Quantum_validation.py'
ARCHIVE = 'docs/python-repair-2026-12-24/Quantum_validation.py.txt'
ORIGINAL_SHA256 = '7e16a18ce74f2b3c34778b6e6d0f34738107092eb653895c789fb00feb26ae3e'
REPAIR_SHA256 = '8f4ca3f29bc22e5cd56266456cfeaf9c0e70ab06a867cb185f4cc24fee5e6e53'


def _checked(root, path, expected):
    file = root / path
    if file.is_symlink() or not file.resolve().is_relative_to(root.resolve()):
        raise ValueError('Redirected source ' + path)
    data = file.read_bytes()
    if sha256(data).hexdigest() != expected:
        raise ValueError('Changed source ' + path)
    return data


def historical_bytes(root, name):
    """The ledger path describes the file at its recorded commit."""
    if name != SOURCE:
        return (root / name).read_bytes()
    compile(_checked(root, SOURCE, REPAIR_SHA256), SOURCE, 'exec')
    return _checked(root, ARCHIVE, ORIGINAL_SHA256)
