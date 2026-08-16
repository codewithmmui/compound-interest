from calculator import calculate

def test_sample():
    assert str(calculate('1000', '5', '2')) == '1102.5'

if __name__ == '__main__':
    test_sample()
    print('test passed')
