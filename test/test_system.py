import trep

def test_system_init():
    system = trep.System()

    assert system.t == 0.
    assert system.u.size == 0
    assert system.q.size == 0