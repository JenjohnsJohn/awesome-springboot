def timeout(default, profile=None, cli=None):
    return next(x for x in (cli, profile, default) if x is not None)


if __name__ == "__main__":
    assert timeout(30, 10, 0) == 0
    assert timeout(30, 10) == 10
    assert timeout(30) == 30
    print("All examples passed")
