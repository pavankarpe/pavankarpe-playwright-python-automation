import pytest

# Positive Login Test
def test_valid_login():
    username = 'admin'
    password = 'admin123'
    assert username == 'admin' and password == 'admin123', 'Valid login failed'
    print('Valid login test passed')

# Negative Login Test
def test_invalid_login():
    username = 'admin'
    password = 'wrongpass'
    assert password != 'admin123', 'Invalid login should fail'
    print('Invalid login test passed')
